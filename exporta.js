// Solo si hay que rehacer catalogo.json desde la tienda: node exporta.js /ruta/a/la/tienda
const fs=require('fs');global.window={};let s=fs.readFileSync(process.argv[2]+'/productos.js','utf8').split('/* off: 1')[0];eval(s);
const L=o=>o.map(x=>'  '+JSON.stringify(x)).join(',\n');
fs.writeFileSync(__dirname+'/catalogo.json',`{"actualizado":"${new Date().toISOString()}",\n"productos":[\n${L(window.PRODUCTOS)}\n],\n"looks":[\n${L(window.LOOKS)}\n]}\n`);console.log(window.PRODUCTOS.length,window.LOOKS.length);
