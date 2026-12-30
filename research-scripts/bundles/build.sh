#!/bin/sh
# Bundles each entry with Vite and with esbuild, then prints raw and Brotli bytes.
set -e
cd "$(dirname "$0")"
npm ci --ignore-scripts
for f in gl gpu nc rc; do
  echo "export default {logLevel:'error',build:{outDir:'o_$f',emptyOutDir:true,lib:{entry:'$f.js',formats:['es'],fileName:'$f'},minify:true}}" > v.mjs
  npx vite build -c v.mjs
  npx esbuild $f.js --bundle --minify --format=esm --log-level=error --outfile=e_$f.mjs
done
node -e "
const z=require('zlib'),fs=require('fs');for(const f of['gl','gpu','nc','rc']){let r=0,b=0;for(const n of fs.readdirSync('o_'+f)){const d=fs.readFileSync('o_'+f+'/'+n);r+=d.length;b+=z.brotliCompressSync(d).length}const e=fs.readFileSync('e_'+f+'.mjs');console.log(f,'vite',r,b,'esbuild',e.length,z.brotliCompressSync(e).length)}"
