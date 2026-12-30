// Test the local model against an explicit enumeration of final booking counts.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const html = fs.readFileSync(__dirname + '/booking.html','utf8');
const source = html.match(/<script id="calculation">([\s\S]*?)<\/script>/)[1];
const {evaluate,regions} = Function(source + '\nreturn {evaluate,regions}')();
const ids = (p,s,c,key=false) => evaluate(p,s,c,key).winners.map(a=>a.id);
assert.deepEqual(ids(25,0,10),['check']);
assert.deepEqual(ids(25,60,10),['retry','check']);
assert.deepEqual(ids(50,80,10),['retry','stop','check']);
assert.deepEqual(ids(25,100,10),['retry']);
assert.deepEqual(ids(25,100,10,true),['key']);

// State order: no booking, booking present and visible, booking present but hidden.
// Each tuple is final booking count, extra calls, paid inspections.
const outcomes = {
  retry:[[1,1,0],[2,1,0],[2,1,0]],
  stop:[[0,0,0],[1,0,0],[1,0,0]],
  check:[[1,2,1],[1,1,1],[2,2,1]],
  key:[[1,1,0],[1,1,0],[1,1,0]]
};
let checked=0;
for(let s=0;s<=100;s++)for(let c=0;c<=100;c++){
  for(const key of [false,true]){
    const bands=regions(s,c,key);
    let edge=0;
    for(const [,l,h] of bands){assert.equal(l,edge);assert.ok(h>l);edge=h}
    assert.equal(edge,100);
    for(let p=0;p<=100;p++){
      const weights=[(100-p)*100,p*(100-s),p*s];
      const {actions,best,winners}=evaluate(p,s,c,key);
      assert.equal(actions.length,key?4:3);
      let max=-Infinity;
      for(const a of actions){
        const final=[0,0,0];
        let calls=0,paid=0;
        for(let i=0;i<3;i++){
          const [count,cost,reads]=outcomes[a.id][i];
          final[count]+=weights[i];calls+=weights[i]*cost;paid+=weights[i]*reads;
        }
        assert.equal(a.none,final[0]);assert.equal(a.one,final[1]);assert.equal(a.two,final[2]);
        assert.equal(a.calls,calls);assert.equal(a.score,final[1]-paid*c/100);
        max=Math.max(max,a.score);
      }
      assert.equal(best,max);
      assert.equal(winners.length,actions.filter(a=>a.score===max).length);
      for(const [id,l,h] of bands){
        if(p>=l && p<=h)assert.ok(winners.some(a=>a.id===id));
      }
      checked++;
    }
  }
}
console.log(checked,'slider settings verified by state enumeration');
