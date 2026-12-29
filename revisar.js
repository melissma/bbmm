// Revisa productos.js antes de publicar. Uso: node revisar.js /ruta/a/la/tienda
const fs=require('fs'),r=require('path').resolve(process.argv[2]||'.');global.window={};
require(r+'/productos.js');const P=window.PRODUCTOS,m=[],ids=P.map(p=>p.id);
if(new Set(ids).size!==ids.length)m.push('ids repetidos');
for(const p of P){
  for(const k of ['id','b','n','c','d','x'])if(!p[k])m.push(`${p.id}: falta ${k}`);
  if(!p.z&&(!Number.isInteger(p.p)||p.p<3000||p.p>600000))m.push(`${p.id}: precio raro ${p.p}`);
  if(!['labios','rostro','mejillas','ojos','brochas','calendarios'].includes(p.c))m.push(`${p.id}: categoría ${p.c}`);
  if(!p.f.length&&!p.z)m.push(`${p.id}: sin foto`);
  for(const f of p.f)if(!fs.existsSync(`${r}/img/${f}.jpg`))m.push(`${p.id}: no existe img/${f}.jpg`);
  if(p.f.some(f=>f.startsWith('i-'))&&!p.il)m.push(`${p.id}: falta il: 1`);
}
if(/magna|costo|proveedor:/i.test(P.map(p=>JSON.stringify(p)).join()))m.push('hay datos de proveedor en la tienda');
if(window.TIENDA.whatsapp!=='573164634353')m.push('cambió el WhatsApp');
console.log(m.length?'MAL\n'+m.join('\n'):`BIEN: ${P.length} productos, ${window.LOOKS.length} looks`);process.exit(m.length?1:0);
