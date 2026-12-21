const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync('RobloxRadar.html','utf8');
const js=html.split('<script>')[1].split('</script>')[0];
const el={};const doc={getElementById(id){return el[id]??={value:id==='sort'?'avg':'',showModal(){},close(){}}},addEventListener(){}};
vm.runInNewContext(js+`
assert(selected.length===db.rows.length);
$('q').value='Tóc RỐI vào nhau';render();assert(selected.some(r=>r.i==='XQXSw7o-yWA'));
$('q').value='';$('lang').value='EN';tab=1;render();assert(selected.length && selected.every(x=>x.lang==='EN'&&recent(x)));
$('lang').value='';tab=3;render();assert(selected.every(x=>x.ratio>=3));
tab=4;render();assert(selected.length>0&&selected.every(x=>x.script));
$('peer').value='XQXSw7o-yWA';detail('uhjYl95nK3M');assert($('reason').textContent.includes('Gneef'));assert($('side').innerHTML.includes('Tóc RỐI'));
console.log('OK: script, filters, known match and detail');
`,{document:doc,console,assert});
