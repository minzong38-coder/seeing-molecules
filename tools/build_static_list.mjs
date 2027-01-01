// 重新產生首頁的靜態連結清單和 sitemap.xml。新增模擬器到 SIMS 之後，在網站根目錄執行：
//   node tools/build_static_list.mjs
// 清單放在 #list 裡，瀏覽器執行首頁程式後會換成原本的卡片，畫面不變。
import fs from 'node:fs';
const BASE='https://minzong38-coder.github.io/seeing-molecules/';
let page=fs.readFileSync('index.html','utf8');
const a=page.indexOf('const CATS'), b=page.indexOf('const UI ');
if(a<0||b<0) throw new Error('找不到 CATS 或 SIMS');
const {CATS,SIMS}=new Function(page.slice(a,b)+';return {CATS,SIMS};')();
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const START='<!-- static-list:start -->', END='<!-- static-list:end -->';
const body=CATS.map(c=>{
  const items=SIMS.filter(s=>s.cat===c.id);
  if(!items.length) return '';
  return `<h2>${esc(c.en.name)} ${esc(c.zh.name)}</h2><ul>${items.map(s=>`<li><a href="${esc(s.url)}">${esc(s.en.name)} ${esc(s.zh.name)}</a>: ${esc(s.en.text)} ${esc(s.zh.text)}</li>`).join('\n')}</ul>`;
}).filter(Boolean).join('\n');
const block=START+'\n'+body+'\n'+END;
if(page.includes(START)) page=page.slice(0,page.indexOf(START))+block+page.slice(page.indexOf(END)+END.length);
else{
  const m=page.match(/<(\w+)([^>]*\bid="list"[^>]*)><\/\1>/);
  if(!m) throw new Error('找不到空的 #list');
  page=page.replace(m[0],()=>`<${m[1]}${m[2]}>${block}</${m[1]}>`);
}
fs.writeFileSync('index.html',page);
const urls=[BASE];
for(const d of fs.readdirSync('.',{withFileTypes:true})){
  if(!d.isDirectory()||d.name.startsWith('.')) continue;
  const f=d.name+'/index.html';
  if(fs.existsSync(f)&&!/name=["']robots["'][^>]*noindex/.test(fs.readFileSync(f,'utf8'))) urls.push(BASE+d.name+'/');
}
fs.writeFileSync('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls.map(u=>`<url><loc>${u}</loc></url>`).join('\n')+'\n</urlset>\n');
console.log('首頁連結',SIMS.length,'sitemap',urls.length);
