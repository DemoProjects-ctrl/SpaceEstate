import fs from 'node:fs/promises';
await fs.mkdir('public/draco',{recursive:true});
await fs.mkdir('public/basis',{recursive:true});
for(const f of ['draco_decoder.js','draco_decoder.wasm','draco_wasm_wrapper.js'])await fs.copyFile('node_modules/three/examples/jsm/libs/draco/gltf/'+f,'public/draco/'+f);
for(const f of ['basis_transcoder.js','basis_transcoder.wasm'])await fs.copyFile('node_modules/three/examples/jsm/libs/basis/'+f,'public/basis/'+f);
