import {parser} from '@shaderfrog/glsl-parser';
import fs from 'fs';
const html=fs.readFileSync(new URL('../index.html',import.meta.url),'utf8');
const src=html.split('<script type="module">')[1];
const arr=(re)=>{const m=src.match(re);if(!m)throw new Error('miss '+re);return m[1]};
const COMMON=eval('['+arr(/var COMMON=\[([\s\S]*?)\]\.join/)+']').join('\n');
const vs=eval('['+arr(/ var vs=\[([\s\S]*?)\]\.join/)+']').join('\n');
const fs_=eval('['+arr(/ var fs=\[([\s\S]*?)\]\.join/)+']').join('\n');
const vsAll=[...src.matchAll(/vertexShader:\[([\s\S]*?)\]\.join/g)].map(m=>eval('['+m[1]+']').join('\n'));
const fsAll=[...src.matchAll(/fragmentShader:\[([\s\S]*?)\]\.join/g)].map(m=>eval('['+m[1]+']').join('\n'));
const lineFs=src.match(/fragmentShader:'([^']*)'/)[1];
const pre='precision highp float;uniform mat4 modelMatrix,viewMatrix,projectionMatrix,modelViewMatrix;attribute vec3 position;attribute vec2 uv;\n';
const list=[['vs',vs],['fs',fs_],['lineFs',lineFs],...vsAll.map((s,i)=>['vsAll'+i,s]),...fsAll.map((s,i)=>['fsAll'+i,s])];
for(const [n,s] of list){try{parser.parse(pre+s,{failOnWarn:false});console.log('parsed',n,s.length)}catch(e){console.log('FAIL',n,e.message.slice(0,400))}}
// duplicate uniform names check per program
for(const [n,s] of list){const names=[...s.matchAll(/uniform\s+\w+\s+([^;]+);/g)].flatMap(m=>m[1].split(',').map(x=>x.trim()));const d=names.filter((x,i)=>names.indexOf(x)!==i);if(d.length)console.log('DUP',n,d)}
