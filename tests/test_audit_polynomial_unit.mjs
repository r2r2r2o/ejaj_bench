import assert from 'node:assert/strict';
import {provenAliasCancellation as proveRaw} from '../tools/pg/plan_polynomial.mjs';
const prove=(expr,alias,catalog={abs:1,sign:1,gcd:2,mod:2})=>proveRaw(expr,alias,catalog);
const varX='dummy.dummy', varY='"*VALUES*".column1';
for (const [expr,want] of [
 [`${varX} - ${varX}`,true],
 [`${varX}*2 - ${varX} - ${varX}`,true],
 [`(${varX}*${varX}) - (${varX}*${varX})`,true],
 [`${varX}*2 - ${varX} - 1`,false],
 [`${varX}*${varY}`,false],
 [`(${varX}-1)*${varX}*(${varX}-2)*(${varX}+1)*(${varX}-3)`,false],
 [`abs(${varX})-abs(${varX})`,true],
 [`sign(${varX})-sign(${varX})`,true],
 [`gcd(${varX},1)-gcd(${varX},1)`,true],
 [`mod(${varX},2)-mod(${varX},2)`,true],
 [`gcd(${varX},1)-gcd(${varX},2)`,false],
 [`gcd(${varX})-gcd(${varX})`,false],
 [`abs(${varX})-${varX}`,false],
 [`random(${varX})-random(${varX})`,false],
 [`${varX}::int-${varX}::int`,false],
 [`${varX}/${varX}`,false],
 [`(${varX}%2)-(${varX}%2)`,true],
 [`(${varX}/2)-(${varX}/2)`,true],
 [`(${varX}%3)-1`,false],
 [`(CASE WHEN (${varX}=1) THEN 1 ELSE 0 END)-(CASE WHEN (${varX}=1) THEN 1 ELSE 0 END)`,true],
 [`CASE WHEN (${varX}=1) THEN 0 ELSE 1 END`,false],
 [`(CASE WHEN (${varX}>1) THEN 1 ELSE 0 END)-(CASE WHEN (${varX}>1) THEN 1 ELSE 0 END)`,false],
 [`(CASE WHEN random()=1 THEN 1 ELSE 0 END)-(CASE WHEN random()=1 THEN 1 ELSE 0 END)`,false],
 [`${varY}-${varY}`,false],
 [`${varX} AND ${varX}`,false],
 [`${varX} - ${varX}; SELECT 1`,false],
 [`(${varX} - ${varX}`,false],
]) assert.equal(prove(expr,'dummy'),want,expr);
assert.equal(prove('lcm(dummy.dummy,1)-lcm(dummy.dummy,1)','dummy',{lcm:2}),true);
assert.equal(prove('custom(dummy.dummy)-custom(dummy.dummy)','dummy'),false);
assert.equal(prove('custom(dummy.dummy)-custom(dummy.dummy)','dummy',{custom:1}),true);
assert.equal(prove('custom(dummy.dummy)-custom(dummy.dummy)','dummy',{custom:999}),false);
assert.equal(prove('custom(dummy.dummy)-custom(dummy.dummy)','dummy',{custom:[1,2]}),true);
assert.equal(prove('custom(dummy.dummy,1)-custom(dummy.dummy,1)','dummy',{custom:[1,2]}),true);
assert.equal(prove('custom(dummy.dummy,1,2)-custom(dummy.dummy,1,2)','dummy',{custom:[1,2]}),false);
assert.equal(prove('"odd.alias".n - "odd.alias".n','odd.alias'),true);
assert.equal(prove('"odd.alias".n - "other".n','odd.alias'),false);
assert.equal(prove(`${varX} - ${varX} ${' '.repeat(2600)}`,'dummy'),false);
assert.equal(prove('('.repeat(60)+varX+'- '+varX+')'.repeat(60),'dummy'),false);

// Independent bounded property check on hand-built random expression trees.
// A finite witness cannot prove general soundness; it can expose arithmetic bugs.
let seed=90210; function rng(n) {seed=(seed*1664525+1013904223)>>>0;return seed%n;}
function tree(depth) {
 if (!depth || rng(4)===0) {
   const n=rng(6); return n===0?{type:'x'}:n===1?{type:'y'}:{type:'n',v:n-3};
 }
 return {type:['+','-','*'][rng(3)],a:tree(depth-1),b:tree(depth-1)};
}
function render(t) {
 if(t.type==='x') return varX;
 if(t.type==='y') return varY;
 if(t.type==='n') return `(${t.v})`;
 return `(${render(t.a)} ${t.type} ${render(t.b)})`;
}
function evaluate(t,x,y) {
 if(t.type==='x') return x;
 if(t.type==='y') return y;
 if(t.type==='n') return BigInt(t.v);
 let a=evaluate(t.a,x,y),b=evaluate(t.b,x,y);
 return t.type==='+'?a+b:t.type==='-'?a-b:a*b;
}
let proven=0;
for (let i=0;i<600;i++) {
 const a=tree(4), b=tree(3);
 // Half of cases intentionally use algebraic cancellation of a repeated tree.
 const t=i%2?{type:'-',a:{type:'+',a,b},b}:{type:'+',a,b};
 if (!prove(render(t),'dummy')) continue;
 proven++;
 for (let y=-2;y<=2;y++) {
  const baseline=evaluate(t,-2n,BigInt(y));
  for (let x=-1;x<=2;x++) assert.equal(evaluate(t,BigInt(x),BigInt(y)),baseline,render(t));
 }
}
assert.ok(proven>50,`too few proven cases: ${proven}`);
console.log(`F0195 polynomial unit matrix: 600 trees, ${proven} proven; bounded counterexample checks passed`);
