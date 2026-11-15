// Runner PostgreSQL (PGlite = prawdziwy PostgreSQL 18 skompilowany do WASM).
// Wejście: JSON na stdin  {"setup": "...", "query": "SELECT ...", "params": [...]}
// Wyjście: JSON na stdout {"ok": true, "rows": [...], "columns": [...]} albo {"ok": false, "error": "..."}
//
// Dlaczego PGlite, a nie "udawany PostgreSQL" w SQLite: zadania o oknach, typach
// jsonb, generate_series czy RETURNING muszą być sprawdzone w prawdziwym silniku.
import { PGlite } from '@electric-sql/pglite';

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
    const rows = (res.rows || []).slice(0, 50);
    console.log(JSON.stringify({
      ok: true,
      rows,
      columns: (res.fields || []).map((f) => f.name),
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
