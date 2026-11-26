/* A deliberately small prover for EXPLAIN VERBOSE scalar arithmetic.
 * Returns true only for a parseable integer polynomial containing the given
 * qualified relation alias whose simplified polynomial has no such variable.
 * Unsupported syntax, ambiguous tokens or resource limits return false.
 * This is NOT an SQL parser and does not establish whole-query independence.
 */
export function provenAliasCancellation(expression, alias, immutableFunctions = {}) {
  if (typeof expression !== 'string' || typeof alias !== 'string' || expression.length > 2500) return false;
  const lex = /\s+|"(?:[^"]|"")*"|[A-Za-z_][A-Za-z_0-9$]*|\d+|[()+*/,%.=\-]/gy;
  const tokens=[]; let pos=0;
  while (pos<expression.length) {
    lex.lastIndex=pos; const m=lex.exec(expression);
    if (!m) return false;
    pos=lex.lastIndex;
    if (!/^\s+$/.test(m[0])) tokens.push(m[0]);
    if (tokens.length>240) return false;
  }
  const id=t=>typeof t==='string' && (/^[A-Za-z_][A-Za-z_0-9$]*$/.test(t) || /^"(?:[^"]|"")*"$/.test(t));
  const ident=t=>t[0]==='"' ? t.slice(1,-1).replace(/""/g,'"') : t.toLowerCase();
  const scalar=n=>new Map(n===0n ? [] : [[JSON.stringify([]),n]]);
  let seenAlias=false, index=0, failed=false;
  const key=xs=>JSON.stringify(xs.sort());
  function add(a,b,sign=1n) {
    const result=new Map(a);
    for (const [k,v] of b) {
      const n=(result.get(k)||0n)+sign*v;
      if (n===0n) result.delete(k); else result.set(k,n);
      if (n>1000000000000000000000000n || n< -1000000000000000000000000n) failed=true;
    }
    if (result.size>128) failed=true;
    return result;
  }
  function mul(a,b) {
    const result=new Map();
    for (const [ka,va] of a) for (const [kb,vb] of b) {
      const vars=JSON.parse(ka).concat(JSON.parse(kb));
      if (vars.length>12) { failed=true; return result; }
      const k=key(vars), n=(result.get(k)||0n)+va*vb;
      if (n===0n) result.delete(k); else result.set(k,n);
      if (result.size>128 || n>1000000000000000000000000n || n< -1000000000000000000000000n) { failed=true; return result; }
    }
    return result;
  }
  function opaque(name, arguments_) {
    const normalized=arguments_.map(argument=>[...argument.entries()]
      .sort(([a],[b])=>a.localeCompare(b)).map(([k,v])=>[k,String(v)]));
    const depends=arguments_.some(argument=>[...argument.keys()]
      .some(k=>JSON.parse(k).some(v=>JSON.parse(v)[0]===true)));
    const symbol=JSON.stringify([depends,name,normalized]);
    return new Map([[key([symbol]),1n]]);
  }
  function factor(depth) {
    if (depth>40 || index>=tokens.length) { failed=true; return scalar(0n); }
    if (tokens[index]==='-') { index++; return mul(scalar(-1n),factor(depth+1)); }
    if (tokens[index]==='+') { index++; return factor(depth+1); }
    if (tokens[index]==='(') {
      index++; const out=sum(depth+1);
      if (tokens[index]!==')') failed=true; else index++;
      return out;
    }
    const token=tokens[index++];
    if (/^\d+$/.test(token)) {
      if (token.length>20) { failed=true; return scalar(0n); }
      return scalar(BigInt(token));
    }
    // One deliberately small searched CASE form. Every operand is parsed by
    // the same bounded pure-expression grammar; unsupported predicates,
    // functions, or branches make the whole proof inconclusive.
    if (token.toLowerCase()==='case') {
      const kw=word=>typeof tokens[index]==='string' && tokens[index].toLowerCase()===word;
      if (!kw('when')) {failed=true; return scalar(0n);} index++;
      const paren=tokens[index]==='('; if (paren) index++;
      const left=sum(depth+1);
      if (tokens[index]!=='=') {failed=true; return scalar(0n);} index++;
      const right=sum(depth+1);
      if (paren) {if(tokens[index]!==')') {failed=true; return scalar(0n);} index++;}
      if (!kw('then')) {failed=true; return scalar(0n);} index++;
      const yes=sum(depth+1);
      if (!kw('else')) {failed=true; return scalar(0n);} index++;
      const no=sum(depth+1);
      if (!kw('end')) {failed=true; return scalar(0n);} index++;
      return opaque('case:eq',[left,right,yes,no]);
    }
    // These built-in operations are immutable for the numeric types here.
    // Treat each call as an opaque atom: identical calls cancel, but we do not
    // assume algebraic identities between different function applications.
    const fn= id(token) ? ident(token) : '';
    const arities=immutableFunctions;
    const allowed=Object.hasOwn(arities,fn) ? (Array.isArray(arities[fn]) ? arities[fn] : [arities[fn]]) : [];
    if (allowed.some(n=>n===1||n===2) && tokens[index]==='(') {
      index++;
      const arguments_=[sum(depth+1)];
      if (tokens[index]===',') { index++; arguments_.push(sum(depth+1)); }
      if (!allowed.includes(arguments_.length) || tokens[index]!==')') { failed=true; return scalar(0n); }
      index++;
      return opaque('pgfn:'+fn, arguments_);
    }
    if (id(token) && tokens[index]==='.' && id(tokens[index+1])) {
      index++; const column=tokens[index++], owner=ident(token), col=ident(column);
      const target=owner===alias;
      if (target) seenAlias=true;
      const symbol=JSON.stringify([target,owner,col]);
      return new Map([[key([symbol]),1n]]);
    }
    failed=true; return scalar(0n);
  }
  function product(depth) {
    let out=factor(depth+1);
    while (!failed && ['*','/','%'].includes(tokens[index])) {
      const op=tokens[index++], right=factor(depth+1);
      out=op==='*' ? mul(out,right) : opaque('op:'+op,[out,right]);
    }
    return out;
  }
  function sum(depth) {
    let out=product(depth+1);
    while (!failed && (tokens[index]==='+' || tokens[index]==='-')) {
      const op=tokens[index++];out=add(out,product(depth+1),op==='+'?1n:-1n);
    }
    return out;
  }
  try {
    const poly=sum(0);
    if (failed || index!==tokens.length || !seenAlias) return false;
    for (const k of poly.keys())
      if (JSON.parse(k).some(v=>JSON.parse(v)[0]===true)) return false;
    return true;
  } catch (_) { return false; }
}
