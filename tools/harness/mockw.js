(()=>{
const FAIL=new URLSearchParams(location.search).get('ro')==='1';
const store={};
function col(path){return{
  doc:(id)=>docr(path+'/'+id),
  orderBy(){return this},limit(){return this},where(){return this},
  get:async()=>{const pre=path+'/';const docs=Object.keys(store).filter(k=>k.startsWith(pre)&&!k.slice(pre.length).includes('/')).map(k=>({id:k.slice(pre.length),data:()=>store[k],exists:true}));return{docs,empty:!docs.length,forEach:f=>docs.forEach(f),size:docs.length}},
  add:async(d)=>{if(FAIL)throw Object.assign(new Error('invalid_argument'),{code:'invalid_argument'});const id='x'+Math.random().toString(36).slice(2);store[path+'/'+id]=d;return docr(path+'/'+id)},
  onSnapshot(){return()=>{}}
}}
function docr(p){return{id:p.split('/').pop(),collection:(c)=>col(p+'/'+c),
  get:async()=>({exists:p in store,data:()=>store[p],id:p.split('/').pop()}),
  set:async(d)=>{if(FAIL)throw Object.assign(new Error('invalid_argument'),{code:'invalid_argument'});store[p]=d;(window.__W=window.__W||[]).push(p)},
  update:async(d)=>{if(FAIL)throw Object.assign(new Error('invalid_argument'),{code:'invalid_argument'});store[p]=Object.assign(store[p]||{},d);(window.__W=window.__W||[]).push(p)},
  delete:async()=>{delete store[p]},onSnapshot(){return()=>{}}}}
const db={collection:col,doc:docr};
const user={id:async()=>'u_test',can:async()=>!FAIL,isOwner:async()=>false,name:async()=>'Tester'};
window.claude={use:async(n)=>n==='db'?db:n==='user'?user:null};
try{localStorage.setItem('bushido-clips','0')}catch(e){}
})();
