// Copia catalogo.json dentro de productos.js de la tienda (respaldo por si el catálogo en vivo no carga). Uso: node sincroniza.js /ruta/a/la/tienda
const fs=require('fs'),f=process.argv[2]+'/productos.js';let s=fs.readFileSync(f,'utf8');const C=JSON.parse(fs.readFileSync(__dirname+'/catalogo.json','utf8'));
const L=o=>'[\n'+o.map(x=>'  '+JSON.stringify(x)).join(',\n')+'\n];';
const pon=(n,o)=>{const a=s.indexOf(`window.${n} = [`),b=s.indexOf('\n];',a);if(a<0||b<0)throw n;s=s.slice(0,a)+`window.${n} = `+L(o)+s.slice(b+3)};
pon('PRODUCTOS',C.productos);pon('LOOKS',C.looks);fs.writeFileSync(f,s);console.log('productos.js al día:',C.productos.length);
