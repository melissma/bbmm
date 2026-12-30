// Revisa catalogo.json antes de subirlo (la tienda lo lee en vivo). Uso: node revisar.js /ruta/a/la/tienda
const fs=require('fs'),path=require('path'),r=path.resolve(process.argv[2]||'.');global.window={};
require(r+'/productos.js');const C=JSON.parse(fs.readFileSync(__dirname+'/catalogo.json','utf8')),P=C.productos,m=[],ids=P.map(p=>p.id);
const hay=f=>f.startsWith('n-')?fs.existsSync(`${__dirname}/img/${f}.jpg`)&&fs.statSync(`${__dirname}/img/${f}.jpg`).size<200000:fs.existsSync(`${r}/img/${f}.jpg`);
if(new Set(ids).size!==ids.length)m.push('ids repetidos');if(P.length<60)m.push('faltan productos: '+P.length);
for(const p of P){
  for(const k of ['id','b','n','c','d','x'])if(!p[k])m.push(`${p.id}: falta ${k}`);
  if(!Number.isInteger(p.p)||(!p.z&&!p.ag&&(p.p<3000||p.p>600000)))m.push(`${p.id}: precio raro ${p.p}`);
  if(!['labios','rostro','mejillas','ojos','brochas','calendarios','piel','cabello','cuerpo'].includes(p.c))m.push(`${p.id}: categoría ${p.c}`);
  if(!p.f?.length)m.push(`${p.id}: sin foto`);if(!Array.isArray(p.t)||!p.t.length)m.push(`${p.id}: sin tonos (t)`);
  for(const f of p.f||[])if(!hay(f))m.push(`${p.id}: no existe la foto ${f} o pesa más de 200 KB`);
  if((p.f||[]).some(f=>/^(i-|n-(brochas?|paleta|paleta35)$)/.test(f))&&!p.il)m.push(`${p.id}: falta il: 1`);
  if(/[<>]/.test(p.b+p.n+p.d+p.x))m.push(`${p.id}: tiene < o >`);
}
const u={};P.filter(p=>!p.off).forEach(p=>{const k=(p.b+'|'+p.n).toLowerCase();if(u[k])m.push(`${p.id}: repetido con ${u[k]}`);u[k]=p.id});
for(const l of C.looks||[])for(const i of l.i)if(!ids.includes(i))m.push(`look "${l.n}": no existe ${i}`);
if(/magna|costo|proveedor|surtidor|ganancia/i.test(JSON.stringify(C)))m.push('hay datos de surtidor o costos en el catálogo público');
if(window.TIENDA.whatsapp!=='573164634353')m.push('cambió el WhatsApp');
console.log(m.length?'MAL\n'+m.join('\n'):`BIEN: ${P.length} productos, ${P.filter(p=>!p.ag&&!p.off).length} disponibles, ${(C.looks||[]).length} looks`);process.exit(m.length?1:0);
