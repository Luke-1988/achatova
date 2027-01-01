const fs=require('fs'),assert=require('assert'),html=fs.readFileSync('Technicka-rendery.html','utf8');
let dom={};for(const id of ['photo','now','then','full','title','desc','camera','pass','plan','vs','cs'])dom[id]={children:[0,1,2].map(n=>({textContent:id==='vs'?'ACD'[n]:String(n+1)}))};
const document={getElementById:id=>dom[id]};
eval(html.split('<script>')[1].split('</script>')[0]);
for(let v=0;v<3;v++)for(let c=0;c<3;c++){
dom.vs.children[v].onclick();dom.cs.children[c].onclick();
const id='ACD'[v]+(c+1);
assert.equal(dom.photo.alt.replace(' ',''),id);
assert(!dom.plan.innerHTML.includes('NaN'));
assert(fs.readFileSync(dom.photo.src).equals(fs.readFileSync('photo/views/'+id+'.jpg')));
dom.then.onclick();assert(fs.readFileSync(dom.photo.src).equals(fs.readFileSync('views/'+id+'.png')));dom.now.onclick();
console.log(id,'OK');
}
