import {JSDOM} from 'jsdom';
import fs from 'fs';
import * as THREEreal from 'three';
const html=fs.readFileSync(new URL('../index.html',import.meta.url),'utf8');
const dom=new JSDOM(html,{pretendToBeVisual:true,url:'https://example.test/',runScripts:'outside-only'});
const w=dom.window,d=w.document;const errs=[];
w.matchMedia=(q)=>({matches:/hover:hover|pointer:fine|dark/.test(q),addEventListener(){},removeEventListener(){}});
w.console.warn=(...a)=>errs.push('WARN '+a.map(String).join(' '));
Object.defineProperty(w,'innerWidth',{value:1440,writable:true});Object.defineProperty(w,'innerHeight',{value:900,writable:true});
w.addEventListener('error',e=>errs.push(String(e.error&&e.error.stack||e.message)));
const blocks=[...html.matchAll(/<script(?: type="module")?>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
console.log('script blocks',blocks.length);
try{ w.eval(blocks[0]); w.eval(blocks[1]); console.log('ui ok') }catch(e){console.log('UI ERR',e.stack)}
let renders=0;
class R{constructor(){this.toneMapping=0}getContext(){return {}}setPixelRatio(){}setSize(){}setClearColor(c){this.cc=c}render(){}}
class C{constructor(){this.passes=[]}addPass(p){this.passes.push(p)}setPixelRatio(){}setSize(){}render(){renders++}}
class P{constructor(){this.enabled=true}}
class SP{constructor(s){this.uniforms=THREEreal.UniformsUtils.clone(s.uniforms);this.enabled=true}}
w.__T={THREE:{...THREEreal,WebGLRenderer:R},C,P,SP};
const code=blocks[2].replace(/^import .*$/mg,'');
try{ w.__glErr=function(e){console.log('GL ERR',e&&e.stack||e);process.exitCode=1}; w.eval('(async function(THREE,EffectComposer,RenderPass,UnrealBloomPass,OutputPass,ShaderPass){'+code+'})(__T.THREE,__T.C,__T.P,__T.P,__T.P,__T.SP).catch(__glErr)'); console.log('gl started') }catch(e){console.log('GL ERR',e.stack);process.exitCode=1}
await new Promise(r=>setTimeout(r,3000));
console.log('look',d.documentElement.dataset.look,'pal',d.documentElement.dataset.pal,'theme',d.documentElement.dataset.theme,'body',d.body.className,'glReady',w.__glReady,'renders',renders);
console.log('anchors',[...d.querySelectorAll('[data-scene]')].map(e=>(e.id||e.tagName)+':'+e.dataset.scene).join(' '));
console.log('mw',d.querySelectorAll('.mw').length,'srows',d.querySelectorAll('.srow').length,'projects',d.querySelectorAll('.proj').length,'plans',d.querySelectorAll('.plan').length,'faq',d.querySelectorAll('.faq details').length,'steps',d.querySelectorAll('.steps li').length);
console.log('brand',[...d.querySelectorAll('[data-brand]')].map(e=>e.textContent).join('|'));
const pb=d.getElementById('pal');pb.click();const open1=d.getElementById('palpop').classList.contains('open');
for(const n of ['cobalt','carbon','evergreen','slate','indigo','bordeaux','mono','workshop','kiln','ember','aurora','graphite','ultraviolet','glacier','midnight']){d.querySelector('[data-p='+n+']').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));await new Promise(r=>setTimeout(r,60));const cs=w.getComputedStyle(d.documentElement);console.log(n,d.documentElement.dataset.pal,cs.getPropertyValue('--acc').trim(),cs.getPropertyValue('--bg').trim(),d.getElementById('palname').textContent,w.localStorage.getItem('rel-pal'))}
console.log('pal opened',open1,'still open after picks',d.getElementById('palpop').classList.contains('open'));
d.body.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));console.log('closed by outside click',!d.getElementById('palpop').classList.contains('open'));
d.getElementById('theme').click();await new Promise(r=>setTimeout(r,100));console.log('theme now',d.documentElement.dataset.theme,w.localStorage.getItem('ks-theme'));
w.__svcHover=3;await new Promise(r=>setTimeout(r,500));w.__svcHover=-1;
const zs=[];for(const y of [1400,2200,3000,99999]){w.scrollY=y;w.dispatchEvent(new w.Event('scroll'));await new Promise(r=>setTimeout(r,400));zs.push(+(w.__camZ||0).toFixed(2))}
console.log('camZ',zs.join(' '),'segs',w.__lineSegs);
const f=d.getElementById('book');f.querySelector('[name=name]').value='Test';f.querySelector('[name=email]').value='a@b.co';f.dispatchEvent(new w.Event('submit',{cancelable:true}));console.log('form',d.getElementById('doneT').textContent.slice(0,40));

for(const L of ['centred','stage','editorial','split']){d.getElementById('pal').click();d.querySelector('[data-l='+L+']').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));await new Promise(r=>setTimeout(r,600));
 const sw=d.getElementById('software'),fw=d.getElementById('firmware'),hero=d.getElementById('top');
 console.log('layout',d.documentElement.dataset.layout,w.localStorage.getItem('rel-layout'),'name',d.getElementById('layname').textContent,'hero',hero.dataset.side,hero.dataset.y,hero.dataset.fade,'sw',sw.dataset.side,sw.dataset.y,'fw',fw.dataset.side,'checked',d.querySelector('[data-l='+L+']').getAttribute('aria-checked'));}
console.log('bignums',d.querySelectorAll('.bignum').length,'lays',d.querySelectorAll('[data-l]').length);
console.log('errors',errs.slice(0,8));
process.exit(0);
