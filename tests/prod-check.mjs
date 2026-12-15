// Launch checks that need no browser: axe accessibility rules, structure, links, contrast of the palette, size.
import {JSDOM} from 'jsdom';import fs from 'fs';import {createRequire} from 'module';
const require=createRequire(import.meta.url);const axeSrc=fs.readFileSync(require.resolve('axe-core/axe.min.js'),'utf8');
const html=fs.readFileSync(process.env.PAGE||new URL('../index.html',import.meta.url),'utf8');
const out=[];const bad=(m)=>{out.push('FAIL '+m)};const ok=(m)=>out.push('ok   '+m);
for(const theme of ['dark','light']){
 const dom=new JSDOM(html.replace(/<script[\s\S]*?<\/script>/g,''),{pretendToBeVisual:true,url:'https://example.test/',runScripts:'outside-only'});
 const w=dom.window,d=w.document;d.documentElement.dataset.theme=theme;d.documentElement.dataset.pal='ember';
 w.eval(axeSrc);
 const r=await w.axe.run(d,{rules:{'color-contrast':{enabled:false},region:{enabled:false}}});
 const v=r.violations.filter(x=>x.impact==='serious'||x.impact==='critical');
 v.length?v.forEach(x=>bad(theme+' axe '+x.id+': '+x.help+' -> '+x.nodes.slice(0,3).map(n=>n.target.join(' ')).join(' | '))):ok(theme+' axe: no serious or critical issues ('+r.passes.length+' rules pass)');
 r.violations.filter(x=>!(x.impact==='serious'||x.impact==='critical')).forEach(x=>out.push('note '+theme+' axe '+x.impact+' '+x.id+': '+x.nodes.slice(0,2).map(n=>n.target.join(' ')).join(' | ')));
 if(theme==='dark'){
  const ids=[...d.querySelectorAll('[id]')].map(e=>e.id);const dup=ids.filter((x,i)=>ids.indexOf(x)!==i);dup.length?bad('duplicate ids '+dup):ok('ids unique ('+ids.length+')');
  const miss=[...d.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!d.getElementById(h.slice(1)));miss.length?bad('anchors with no target '+[...new Set(miss)]):ok('all in-page links have a target');
  const dead=[...d.querySelectorAll('a')].filter(a=>a.getAttribute('href')==='#'&&!a.closest('[hidden]'));dead.length?bad('links that go nowhere: '+dead.map(a=>a.textContent.trim()).join(', ')):ok('no links that go nowhere');
  const h1=d.querySelectorAll('h1').length;h1===1?ok('one h1'):bad('h1 count '+h1);
  let last=1,skip=[];d.querySelectorAll('h1,h2,h3,h4').forEach(h=>{const l=+h.tagName[1];if(l>last+1)skip.push(h.textContent.trim().slice(0,30));last=l});skip.length?bad('heading levels skipped at '+skip):ok('heading order');
  const txt=d.body.textContent;['Placeholder','TBD','Lorem','yourdomain','Draft bio','Your photo here','TODO'].forEach(t=>txt.includes(t)?bad('visible text still says '+t):0);ok('placeholder words checked');
  /[—]/.test(txt)?bad('em dash in page text'):ok('no em dashes');
  const imgs=[...d.querySelectorAll('img')].filter(i=>!i.hasAttribute('alt'));imgs.length?bad('images without alt '+imgs.length):ok('images have alt text');
  const ext=[...html.matchAll(/(?:src|href)="(https?:[^"]+)"/g)].map(m=>new URL(m[1]).host);ok('outside hosts: '+[...new Set(ext)].join(', '));
  const head=d.head;for(const [sel,name] of [['title','title'],['meta[name=description]','description'],['link[rel=canonical]','canonical'],['meta[property="og:image"]','og:image'],['meta[name=viewport]','viewport'],['link[rel=icon]','favicon'],['html[lang]','lang']]){(d.querySelector(sel))?0:bad('missing '+name)}
  const og=d.querySelector('meta[property="og:image"]').content;/^https:\/\//.test(og)?ok('share image link is absolute'):bad('share image link not absolute');
  try{const g=JSON.parse(html.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/)[1])['@graph'];const fq=g.find(x=>x['@type']==='FAQPage');const n=d.querySelectorAll('.faq details').length;
   (fq&&fq.mainEntity.length===n?ok:bad)('structured data parses; FAQ schema has '+(fq?fq.mainEntity.length:0)+' of '+n+' questions');
   const o=g.find(x=>[].concat(x['@type']).includes('Organization'));(o&&o.hasOfferCatalog.itemListElement.length>=9?ok:bad)('organisation schema lists '+(o?o.hasOfferCatalog.itemListElement.length:0)+' services and plans')}catch(e){bad('structured data '+e.message)}
  const tl=d.title.length,dl=d.querySelector('meta[name=description]').content.length;(tl<=70?ok:bad)('title '+tl+' characters');(dl>=110&&dl<=160?ok:bad)('description '+dl+' characters');
  fs.existsSync(new URL('../llms.txt',import.meta.url))?ok('llms.txt present'):bad('llms.txt missing');
  const svgs=[...d.querySelectorAll('button svg,a svg')].filter(x=>x.getAttribute('aria-hidden')!=='true');svgs.length?bad(svgs.length+' icons inside buttons or links not hidden from screen readers'):ok('icons inside buttons and links are hidden from screen readers');
  ok('page size '+(Buffer.byteLength(html)/1024).toFixed(0)+' KB, gzip about '+(require('zlib').gzipSync(html).length/1024).toFixed(0)+' KB');
 }
}
// contrast of the palette, both themes, from the built CSS
const lum=h=>{const c=[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255).map(v=>v<=.03928?v/12.92:((v+.055)/1.055)**2.4);return .2126*c[0]+.7152*c[1]+.0722*c[2]};
const cr=(a,b)=>{const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
const P=JSON.parse(process.env.PAL||require('child_process').execFileSync('python3',['-B','-c',"import json;from palettes import P;print(json.dumps({'dark':P['ember'][4],'light':P['ember'][5]}))"],{cwd:new URL('../src/',import.meta.url).pathname}).toString());
for(const t of ['dark','light']){const p=P[t];const [bg,bg2,ink,mute,solid,cool,acc,accink,onacc]=p;
 for(const [n,f,b,min] of [['body text',ink,bg,7],['muted text',mute,bg,4.5],['muted on panel',mute,bg2,4.5],['accent links',accink,bg,4.5],['button text',onacc,acc,4.5],['accent on bg (large/UI)',acc,bg,3]]){const c=cr(f,b);(c>=min?ok:bad)(t+' contrast '+n+' '+c.toFixed(2)+' (needs '+min+')')}}
console.log(out.join('\n'));
