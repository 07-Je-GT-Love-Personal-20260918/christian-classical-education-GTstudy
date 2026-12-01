(()=>{'use strict';
const $=s=>document.querySelector(s),$$=s=>Array.from(document.querySelectorAll(s));
const reduce=matchMedia('(prefers-reduced-motion:reduce)');
let locationIndex=0,atlasTimer=null,mapLoaded=false;
function mapUrl(external=false){const p=DATA.places[locationIndex],provider=$('#mapProvider').value;
if(provider==='bing')return 'https://www.bing.com/maps?cp='+p.lat+'~'+p.lon+'&lvl=11';
if(provider==='apple')return 'https://maps.apple.com/?ll='+p.lat+','+p.lon+'&z=11';
if(provider==='geo')return 'https://geohack.toolforge.org/geohack.php?params='+p.lat+'_N_'+p.lon+'_E';
if(provider==='google')return 'https://maps.google.com/maps?q='+p.lat+','+p.lon+'&z=11'+(external?'':'&output=embed');
return external?'https://www.openstreetmap.org/?mlat='+p.lat+'&mlon='+p.lon+'#map=11/'+p.lat+'/'+p.lon:'https://www.openstreetmap.org/export/embed.html?bbox='+[p.lon-.18,p.lat-.12,p.lon+.18,p.lat+.12].join('%2C')+'&layer=mapnik&marker='+p.lat+'%2C'+p.lon}
function mapLinks(){$('#mapExternal').href=mapUrl(true)}
function closeMap(){mapLoaded=false;$('#liveMap').replaceChildren();$('#liveMap').hidden=true;$('#mapStatus').textContent='在线地图已关闭；内置示意图与历史说明仍可阅读。'}
function loadMap(){if(['bing','apple','geo'].includes($('#mapProvider').value)){closeMap();mapLinks();$('#mapStatus').textContent='此服务采用官方新窗口入口，避免内嵌限制。点击“新窗口打开”；示意图仍可离线使用。';return}mapLoaded=true;const frame=document.createElement('iframe');frame.title=DATA.places[locationIndex].name+'现代在线地图';frame.src=mapUrl();frame.referrerPolicy='strict-origin-when-cross-origin';frame.loading='lazy';frame.setAttribute('allowfullscreen','');$('#liveMap').replaceChildren(frame);$('#liveMap').hidden=false;$('#mapStatus').textContent='已请求地图。若空白或加载缓慢，请切换服务或新窗口打开。跨域限制使页面无法可靠确认底图是否成功显示。';mapLinks()}
function place(i,manual=false){locationIndex=i;const p=DATA.places[i];$$('[data-stop]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.stop)===i)));$$('[data-geo]').forEach(g=>g.classList.toggle('selected',Number(g.dataset.geo)===i));$('#atlasFocus').textContent=p.name+' · '+p.date+' · '+p.word;$('#atlasSummary').textContent=p.meaning;mapLinks();if(mapLoaded){closeMap();$('#mapStatus').textContent='已选择'+p.name+'。点击加载更新地图，避免播放时连续请求外部服务。'}if(manual)$('#atlasFocus').focus?.()}
function stopAtlas(){clearInterval(atlasTimer);atlasTimer=null;$('#atlasPlay').textContent='▶ 播放六地记忆';$('#atlasPlay').setAttribute('aria-pressed','false');$('.atlas-geo').classList.remove('playing')}
$$('[data-stop]').forEach(b=>b.addEventListener('click',()=>{stopAtlas();place(Number(b.dataset.stop))}));
$('#atlasPlay').addEventListener('click',()=>{if(atlasTimer){stopAtlas();return}place(0);$('.atlas-geo').classList.add('playing');$('#atlasPlay').textContent='Ⅱ 暂停';$('#atlasPlay').setAttribute('aria-pressed','true');atlasTimer=setInterval(()=>{if(locationIndex===DATA.places.length-1){stopAtlas();return}place(locationIndex+1)},5000)});
$('#atlasStop').addEventListener('click',()=>{stopAtlas();place(0)});$('#loadMap').addEventListener('click',loadMap);$('#unloadMap').addEventListener('click',closeMap);$('#mapProvider').addEventListener('change',()=>{mapLinks();if(mapLoaded)loadMap()});document.addEventListener('visibilitychange',()=>{if(document.hidden)stopAtlas()});place(0);
// Native browser history and document anchors; no scroll hijacking.
$('#navBack').addEventListener('click',()=>history.back());$('#navForward').addEventListener('click',()=>history.forward());$('#navToc').addEventListener('click',()=>$('#tocToggle').click());
$('#navTools').addEventListener('click',()=>{const open=$('#navTools').getAttribute('aria-expanded')!=='true';$('#navTools').setAttribute('aria-expanded',String(open));$('#navItems').hidden=!open});
// Paragraph marks preserve the text and its DOM; local notes never leave the browser.
const storageKey='cce-reading-notes-v1',styles=['gold','mint','rose','line','bold','blue'];let notes={},activeStyle='gold',noteMode=false;
try{const stored=JSON.parse(localStorage.getItem(storageKey)||'{}');if(stored&&typeof stored==='object'&&!Array.isArray(stored))notes=stored}catch{}
const targets=new Map();$$('main .section').forEach(section=>{section.querySelectorAll('.body-content p').forEach((p,i)=>{if(p.closest('.memory,.live-map,.study-memory,.study-sources')||p.hasAttribute('aria-live')||p.id||p.querySelector('button,input,textarea'))return;const key=section.id+':'+i;p.dataset.noteKey=key;targets.set(key,p)})});
function persist(){try{localStorage.setItem(storageKey,JSON.stringify(notes));$('#noteStatus').textContent='已保存在当前浏览器。清除网站数据会删除笔记；可导出备份。'}catch{$('#noteStatus').textContent='浏览器无法保存。当前标记仅保留到关闭页面，请导出备份。'}}
function decorate(key){const p=targets.get(key);if(!p)return;styles.forEach(style=>p.classList.remove('user-'+style));if(notes[key]&&styles.includes(notes[key].style))p.classList.add('user-'+notes[key].style)}
function renderNotes(){const list=$('#noteList');list.replaceChildren();for(const [key,n] of Object.entries(notes)){if(!n||typeof n.text!=='string')continue;const li=document.createElement('li'),jump=document.createElement('button'),memo=document.createElement('textarea'),remove=document.createElement('button');jump.textContent=n.text.slice(0,100);jump.className='note-jump';jump.addEventListener('click',()=>{const p=targets.get(key);if(p&&p.textContent===n.text){let parent=p.parentElement;
while(parent){if(parent.matches('details'))parent.open=true;parent=parent.parentElement}
p.scrollIntoView({behavior:reduce.matches?'auto':'smooth',block:'center'});$('#notesPanel').hidden=true}else $('#noteStatus').textContent='这段内容已经变更；摘录仍可查看。'});memo.value=typeof n.memo==='string'?n.memo:'';memo.placeholder='写一句自己的理解……';memo.setAttribute('aria-label','这条摘录的笔记');memo.maxLength=2000;memo.addEventListener('input',()=>{n.memo=memo.value;persist()});remove.textContent='删除标记';remove.addEventListener('click',()=>{delete notes[key];decorate(key);persist();renderNotes()});li.dataset.style=n.style;li.append(jump,memo,remove);list.append(li)}$('#noteCount').textContent=String(Object.keys(notes).length)}
function restoreNote(key,n){
  if(!n||typeof n.text!=='string'||!styles.includes(n.style))return null;
  if(targets.get(key)?.textContent===n.text)return key;
  const candidates=[...targets].filter(([,paragraph])=>paragraph.textContent===n.text);
  const inSection=candidates.filter(([candidate])=>candidate.split(':')[0]===key.split(':')[0]);
  if(inSection.length===1)return inSection[0][0];
  if(candidates.length===1)return candidates[0][0];
  return key.startsWith('archive:')?key:'archive:'+key;
}
const restoredNotes=Object.create(null);
for(const [key,n] of Object.entries(notes)){
  const resolved=restoreNote(key,n);
  if(resolved!==null)restoredNotes[resolved]=n;
}
notes=restoredNotes;
for(const key of Object.keys(notes))decorate(key);

function mode(on){noteMode=on;document.body.classList.toggle('note-mode',on);$('#noteMode').setAttribute('aria-pressed',String(on));$('#noteMode').textContent=on?'结束标记':'开始标记段落';$('#noteExit').hidden=!on}
$('#noteExit').addEventListener('click',()=>mode(false));
$('#noteMode').addEventListener('click',()=>{mode(!noteMode);if(noteMode)$('#notesPanel').hidden=true});
document.addEventListener('click',e=>{if(!noteMode||e.target.closest('a,button,input,textarea,select'))return;const p=e.target.closest('[data-note-key]');if(!p)return;const key=p.dataset.noteKey;notes[key]={text:p.textContent,style:activeStyle,memo:notes[key]?.memo||''};decorate(key);persist();renderNotes()});
$$('[data-note-style]').forEach(b=>b.addEventListener('click',()=>{activeStyle=b.dataset.noteStyle;$$('[data-note-style]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)))}));
$('#notesOpen').addEventListener('click',()=>{$('#notesPanel').hidden=!$('#notesPanel').hidden;$('#navItems').hidden=true;$('#navTools').setAttribute('aria-expanded','false');renderNotes()});$('#notesClose').addEventListener('click',()=>$('#notesPanel').hidden=true);
$('#noteExport').addEventListener('click',()=>{const blob=new Blob([JSON.stringify({format:'cce-notes-v1',exported:new Date().toISOString(),notes},null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='cce-reading-notes.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)});
$('#noteImport').addEventListener('change',async e=>{try{const file=e.target.files[0];if(!file)return;if(file.size>2000000)throw Error('文件超过2MB');const data=JSON.parse(await file.text());if(data.format!=='cce-notes-v1'||!data.notes||typeof data.notes!=='object')throw Error('不是本站笔记文件');for(const [key,n] of Object.entries(data.notes)){if(!n||typeof n.text!=='string'||!styles.includes(n.style))continue;const resolved=restoreNote(key,n);if(resolved===null)continue;notes[resolved]={text:n.text.slice(0,20000),style:n.style,memo:String(n.memo||'').slice(0,2000)};if(targets.get(resolved)?.textContent===n.text)decorate(resolved)}persist();renderNotes();$('#noteStatus').textContent='已合并导入。原文变化的摘录保留为档案，不会标到其他段落。'}catch(err){$('#noteStatus').textContent='导入失败：'+err.message}e.target.value=''});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){mode(false);$('#notesPanel').hidden=true;$('#navItems').hidden=true;$('#navTools').setAttribute('aria-expanded','false')}});renderNotes();
})();
