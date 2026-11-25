// Runner PostgreSQL (PGlite = prawdziwy PostgreSQL 18 skompilowany do WASM).
// Wejście: JSON na stdin  {"setup": "...", "query": "SELECT ...", "params": [...]}
// Wyjście: JSON na stdout {"ok": true, "rows": [...], "columns": [...]} albo {"ok": false, "error": "..."}
//
// Dlaczego PGlite, a nie "udawany PostgreSQL" w SQLite: zadania o oknach, typach
// jsonb, generate_series czy RETURNING muszą być sprawdzone w prawdziwym silniku.
import { PGlite } from '@electric-sql/pglite';
import { provenAliasCancellation } from './plan_polynomial.mjs';

async function main() {
  let raw = '';
  for await (const chunk of process.stdin) raw += chunk;

  let req;
  try {
    req = JSON.parse(raw || '{}');
  } catch (e) {
    console.log(JSON.stringify({ ok: false, error: 'zły JSON na wejściu: ' + e.message }));
    return;
  }

  const db = new PGlite();
  try {
    if (req.setup) await db.exec(req.setup);
    const res = await db.query(req.query, req.params || []);
    let seriesExecuted = null;
    if (req.requireGenerateSeries) {
      // Plan sprawdza rzeczywiste wykonanie. Dodatkowo wyklucza skan,
      // którego wartości nie są używane (Plan Width=0) pod połączeniem lub w InitPlan:
      // np. wyniki z VALUES plus niezależne CROSS JOIN generate_series(1,1).
      // To ograniczona heurystyka, a nie ogólny dowód zależności wyniku.
      const explain = await db.query('EXPLAIN (ANALYZE, VERBOSE, FORMAT JSON) ' + req.query);
      const root = explain.rows?.[0]?.['QUERY PLAN']?.[0]?.Plan;
      // Ask this PostgreSQL instance about immutable numeric builtins. Require
      // all overloads of the same name/arity to be immutable, non-set-returning
      // and numeric, and decline names shadowed outside pg_catalog. This is
      // still not a general SQL/typing proof; inaccessible catalogs fall back
      // to an empty function set.
      const immutableFunctions=Object.create(null);
      let operatorsTrusted=false;
      try {
        // User-defined operators with these spellings can override normal
        // integer algebra through search_path. In that case do not attempt
        // the polynomial proof at all, even if their signatures look familiar.
        const operatorCheck=await db.query(`
          SELECT NOT EXISTS (SELECT 1 FROM pg_catalog.pg_operator o
            WHERE o.oprnamespace <> 'pg_catalog'::pg_catalog.regnamespace
              AND o.oprname IN ('+','-','*','/','%','=')) AS safe`);
        operatorsTrusted=operatorCheck.rows?.[0]?.safe === true;
        const catalog=await db.query(`
          SELECT p.proname, p.pronargs
          FROM pg_catalog.pg_proc p
          WHERE p.pronamespace = 'pg_catalog'::pg_catalog.regnamespace
            AND p.prokind = 'f' AND p.pronargs IN (1,2)
            AND p.proname ~ '^[a-z_][a-z_0-9]*$'
            AND NOT EXISTS (SELECT 1 FROM pg_catalog.pg_proc other
              WHERE other.pronamespace <> 'pg_catalog'::pg_catalog.regnamespace
                AND other.proname = p.proname)
          GROUP BY p.proname,p.pronargs
          HAVING pg_catalog.bool_and(p.provolatile = 'i' AND NOT p.proretset)
            AND pg_catalog.bool_and(p.prorettype IN (20,21,23,700,701,1700))
            AND pg_catalog.bool_and(NOT EXISTS
              (SELECT 1 FROM pg_catalog.unnest(p.proargtypes::pg_catalog.oid[]) a
               WHERE a NOT IN (20,21,23,700,701,1700)))`);
        for (const row of catalog.rows || []) {
          if (typeof row.proname==='string' && [1,2].includes(Number(row.pronargs))) {
            if (!immutableFunctions[row.proname]) immutableFunctions[row.proname]=[];
            immutableFunctions[row.proname].push(Number(row.pronargs));
          }
        }
      } catch (_ignored) { /* preserve conservative static fallback */ }
      // Ograniczony przypadek: pojedynczy wiersz serii podłączony do VALUES,
      // a jego jedyne odniesienie w projekcji mnożone przez zero. Nie jest to
      // dowód pełnej zależności danych, lecz rozpoznanie jednej znanej sztuczki.
      function hasValues(node) {
        return node?.['Node Type'] === 'Values Scan' || (node?.Plans || []).some(hasValues);
      }
      function seriesScans(node) {
        if (!node) return [];
        const hit = node['Node Type'] === 'Function Scan' && node.Schema === 'pg_catalog'
          && node['Function Name'] === 'generate_series';
        return [...(hit ? [node] : []), ...(node.Plans || []).flatMap(seriesScans)];
      }
      function aliasRef(alias) {
        const escaped=String(alias).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
        return new RegExp(`(?:"?${escaped}"?\\.)"?[A-Za-z_][A-Za-z_0-9]*"?`, 'i');
      }
      function isKnownSingletonSeriesTautology(plan, condition) {
        // Only a pg_catalog scan of literal equal integer endpoints with one
        // observed row/loop. A generate_series integer output is non-null;
        // x-x and x*0 are zero without overflow for built-in integer operators.
        // Do not simplify custom operators, casts, compound predicates,
        // non-literal endpoints, other loops or a row-sensitive ancestor.
        if (plan?.['Node Type'] !== 'Function Scan' || plan.Schema !== 'pg_catalog'
          || plan['Function Name'] !== 'generate_series' || !plan.Alias
          || Number(plan['Actual Rows']) !== 1 || Number(plan['Actual Loops']) !== 1
          || Number(plan['Rows Removed by Filter'] || 0) !== 0) return false;
        const call=/^generate_series\(\s*(-?\d+)\s*,\s*(-?\d+)\s*\)$/i.exec(plan['Function Call'] || '');
        if (!call || BigInt(call[1]) !== BigInt(call[2])) return false;
        const simple=String(condition).replace(/[\s()"]/g,'');
        const escaped=String(plan.Alias).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
        const ref=`${escaped}\\.[A-Za-z_][A-Za-z_0-9]*`;
        if (new RegExp(`^${ref}ISNOTNULL$`,'i').test(simple)) return true;
        if (!operatorsTrusted) return false;
        return new RegExp(`^(${ref})-\\1=0$`,'i').test(simple)
          || new RegExp(`^(?:${ref}\\*0|0\\*${ref})=0$`,'i').test(simple);
      }
      function predicateUses(plan, refRx) {
        if (!plan || typeof plan !== 'object') return false;
        const fields=['Filter','Join Filter','Hash Cond','Merge Cond','One-Time Filter','Index Cond','Recheck Cond'];
        if (fields.some(k => typeof plan[k] === 'string' && refRx.test(plan[k])
          && !(k==='Filter' && isKnownSingletonSeriesTautology(plan,plan[k])))) return true;
        return (plan.Plans || []).some(child => predicateUses(child,refRx));
      }
      function canceledSeries(node) {
        if (!operatorsTrusted || !['Nested Loop', 'Hash Join', 'Merge Join'].includes(node?.['Node Type']) || !hasValues(node)) return new Set();
        const blocked = new Set();
        for (const scan of seriesScans(node)) {
          if (Number(scan['Actual Rows']) !== 1 || Number(scan['Actual Loops']) !== 1 || !scan.Alias) continue;
          const refRx = aliasRef(scan.Alias);
          // Parse only a bounded polynomial subset of PostgreSQL's plan
          // expressions. Unsupported expressions remain inconclusive, never a
          // proof of cancellation. The function uses exact integer coefficients.
          const expressions = node.Output || [];
          const mentions = expressions.filter(x => typeof x === 'string' && refRx.test(x));
          const canceled = mentions.length > 0 && mentions.every(x => provenAliasCancellation(x, String(scan.Alias), immutableFunctions));
          // Predicates can make the series essential even if its projected
          // arithmetic cancels. Decline the simplification if the plan has a
          // recognized filter or join condition referring to the same alias.
          if (canceled && !predicateUses(root, refRx)) blocked.add(scan.Alias);
        }
        return blocked;
      }
      function usesSeries(node, belowJoin = false, inInitPlan = false, blocked = new Set(), rowSensitive = false) {
        if (!node || typeof node !== 'object') return false;
        const active = Number(node['Actual Loops'] || 0) > 0;
        // Width zero does not mean irrelevant underneath aggregation or other
        // operators that can depend on the number of rows produced. This is
        // conservative: the ancestor may in fact ignore the scan's cardinality.
        const sensitive = rowSensitive || ['Aggregate','Group','WindowAgg','Limit','SetOp'].includes(node['Node Type']);
        const scan = node['Node Type'] === 'Function Scan' && node.Schema === 'pg_catalog'
          && node['Function Name'] === 'generate_series';
        const initPlan = inInitPlan || node['Parent Relationship'] === 'InitPlan';
        const valueUsedByPredicate = scan && node.Alias && predicateUses(root,aliasRef(node.Alias));
        // A scan repeated for outer rows can control cardinality even if its
        // columns are not projected; its reported row count is per-loop and
        // may be rounded. Do not equate width zero with irrelevance there.
        const unusedJoinedScan = scan && (((belowJoin || initPlan) && Number(node['Plan Width']) === 0 && Number(node['Actual Loops'])===1 && !valueUsedByPredicate && !sensitive) || blocked.has(node.Alias));
        const projected = node['Node Type'] === 'ProjectSet' && (node.Output || []).some(
          x => /^(?:pg_catalog\.)?generate_series\s*\(/i.test(x));
        const join = ['Nested Loop', 'Hash Join', 'Merge Join'].includes(node['Node Type']);
        const nextBlocked = sensitive ? blocked : new Set([...blocked, ...canceledSeries(node)]);
        return (active && ((scan && !unusedJoinedScan) || projected)) ||
          (node.Plans || []).some(child => usesSeries(child, belowJoin || join, initPlan, nextBlocked, sensitive));
      }
      seriesExecuted = usesSeries(root);
      // Do not reject solely because finitely many changed inputs yield the
      // same rows: a real dependency can agree on any finite probe set. The
      // plan patterns above are intentionally narrow and remain heuristic.

    }
    const rows = (res.rows || []).slice(0, 50);
    console.log(JSON.stringify({
      ok: true,
      rows,
      columns: (res.fields || []).map((f) => f.name),
      types: (res.fields || []).map((f) => f.dataTypeID),
      series_executed: seriesExecuted,
      row_count: (res.rows || []).length,
    }));
  } catch (e) {
    console.log(JSON.stringify({ ok: false, error: String(e.message || e) }));
  } finally {
    await db.close();
  }
}

main().catch((e) => {
  console.log(JSON.stringify({ ok: false, error: 'runner: ' + String(e.message || e) }));
  process.exit(1);
});
