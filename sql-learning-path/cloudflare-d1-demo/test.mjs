import { DatabaseSync } from 'node:sqlite';
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';
import worker from './worker.mjs';
const db = new DatabaseSync(':memory:');
db.exec('PRAGMA foreign_keys=ON;');
db.exec(readFileSync(new URL('./schema.sql',import.meta.url),'utf8'));
// D1 adapter: execute the real SQLite statements issued by the Worker.
const env={DB:{prepare(sql){return {bind(...args){return{
  first:async()=>db.prepare(sql).get(...args)||null,
  run:async()=>({success:true,meta:{changes:Number(db.prepare(sql).run(...args).changes)}})
};}};}}};
const base='https://quiz.example';
const post=(code, fields={q0:'0',q1:'1',q2:'2'}, origin=base)=>
  new Request(base+'/submit',{method:'POST',headers:{origin,'content-type':'application/x-www-form-urlencoded'},
    body:new URLSearchParams({code,...fields})});
assert.equal((await worker.fetch(new Request(base),env)).status,200);
assert.equal((await worker.fetch(post('INVALID'),env)).status,400);
assert.equal((await worker.fetch(post('DEMO001',{q0:'0'}),env)).status,400);
assert.equal((await worker.fetch(post('DEMO001',undefined,'https://other.example'),env)).status,403);
let r=await worker.fetch(post('DEMO001'),env);assert.equal(r.status,201);assert.match(await r.text(),/3 \/ 3/);
assert.equal((await worker.fetch(post('DEMO001'),env)).status,409);
r=await worker.fetch(post('DEMO002',{q0:'1',q1:'1',q2:'0'}),env);assert.equal(r.status,201);assert.match(await r.text(),/1 \/ 3/);
assert.equal((await worker.fetch(new Request(base+'/results'),env)).status,404);
assert.equal(db.prepare('SELECT COUNT(*) AS n FROM submissions').get().n,2);
assert.equal(db.prepare('SELECT score FROM submissions WHERE code=?').get('DEMO002').score,1);
assert.deepEqual(db.prepare("SELECT json_extract(a.value,'$.answer') AS answer FROM submissions s,json_each(s.answers_json) a WHERE s.code=? ORDER BY a.key").all('DEMO001').map(x=>x.answer),['Όταν έχουν ίδια φάση','180°','λ/2']);
console.log('11 checks passed: real local SQLite; no Cloudflare account or production deployment used.');
