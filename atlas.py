"""Original historical context with offline geography and independently cited sources."""
import json
from pathlib import Path
from lat import table
PLACES=[
 dict(name='雅典',lat=37.98,lon=23.73,date='古典希腊',icon='🏛',word='养成',region='爱琴海 · 希腊语世界',fact='体育与心智训练共同进入古希腊教育理想。雅典在本图中代表这一文化背景，不是七艺全部产生的唯一地点。',meaning='身体、节奏与公共表达提醒我们：学习发生在生活方式之中。基督教承接可用的训练，同时必须重新审察何为善、谁是邻舍。',limit='不能把古代城邦的社会等级与排除机制一起理想化。',source='https://olympicgames.culture.gov.gr/en/ideodi/kalos_kai_agathos/index_kalos_agathos.html'),
 dict(name='希波／今安纳巴',lat=36.90,lon=7.76,date='4—5世纪',icon='📜',word='辨取',region='北非 · 拉丁基督教',fact='奥古斯丁《论基督教教义》第二卷讨论语言、历史与其他学问怎样帮助理解圣经，也要求辨别其中的迷信和错误。希波在今阿尔及利亚安纳巴一带。',meaning='关键不是知识来自哪里就自动好坏，而是它是否真实、怎样使用、服务何种目的。阅读传统需要分辨，也需要谦卑。',limit='这个北非节点提醒我们：基督教思想史不能缩成西欧史。',source='https://faculty.georgetown.edu/jod/augustine/ddc2.html'),
 dict(name='巴黎',lat=48.86,lon=2.35,date='13世纪',icon='📚',word='论证',region='西欧 · 拉丁学术共同体',fact='中世纪巴黎大学的师生共同体发展为制度化的大学。文艺、神学、教会法与医学等学科在其教学组织中并存。',meaning='学习不仅是私人阅读，也需要公共解释、质疑与答辩。把“我懂了”变成“我能向别人说明理由”，是课堂仍可继承的要求。',limit='大学制度、学院与后世学校体系不可简单视为同一种组织。',source='https://www.bis-sorbonne.fr/evenements-hub/il-y-800-ans-naissait-luniversite-de-paris'),
 dict(name='日内瓦',lat=46.20,lon=6.15,date='1559',icon='🌱',word='建校',region='法语改革宗 · 城市教育',fact='日内瓦学院于1559年创立，是今日日内瓦大学的前身。其教育计划联系神学与人文学习。',meaning='改革宗教育关心怎样让长期、系统的学习成为现实。教会、家庭与学校可以协作，但各自责任不能被一所学校包办。',limit='历史机构的存在，不等于其所有安排都成为跨时代的神圣命令。',source='https://www.unige.ch/en/university/history'),
 dict(name='海德堡',lat=49.41,lon=8.71,date='1563',icon='💬',word='教问',region='德语地区 · 要理教导',fact='《海德堡要理问答》于1563年在海德堡发表。其传播史联系德语地区与荷兰地区。',meaning='问答帮助信仰形成可以复述的结构；真正理解还需说明答案之间的关联。罪、救赎、感恩的次序阻止我们把善行当作得救的价款。',limit='会背问答与真实信心不可画等号；问答也不是全部课程内容。',source='https://www.uu.nl/en/special-collections/collections/early-printed-books/theological-works/heidelberg-catechism-1563'),
 dict(name='多特／多德雷赫特',lat=51.81,lon=4.67,date='1618—1619',icon='⚓',word='辨恩',region='低地国家 · 跨地域认信',fact='多特会议在1618—1619年举行，《多特信经》围绕救恩争论陈述改革宗立场。它不是一份古典课程纲要。',meaning='在本书学习中，这一节点用于分辨教育与救恩：训练能改变熟练程度，却不能靠人的技术生产重生。',limit='认信为教育提供教义界限；具体教材和教学方法仍须另行论证。',source='https://canrc.org/canons-of-dort')]

def geography():
    geo=json.loads((Path(__file__).parent/'land.json').read_text())
    def xy(lon,lat):return ((lon+13)*18,(58-lat)*18)
    paths=[]
    for f in geo['features']:
        rings=f['geometry']['coordinates']
        if f['geometry']['type']=='MultiPolygon':rings=[ring for polygon in rings for ring in polygon]
        for ring in rings:
            if not any(-16<x<34 and 29<y<61 for x,y in ring):continue
            points=[xy(x,y) for x,y in ring]
            paths.append('M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in points)+' Z')
    s='<svg class="atlas-geo" viewBox="0 0 850 520" role="img" aria-labelledby="geoTitle geoDesc"><title id="geoTitle">欧洲与北非教育记忆地图</title><desc id="geoDesc">按经纬度投影的简化陆地轮廓，六个数字对应下方地点按钮；无历史国界与传播路线。</desc><defs><clipPath id="landClip"><rect width="850" height="520" rx="20"/></clipPath></defs><rect width="850" height="520" rx="20" fill="var(--sea)"/><g clip-path="url(#landClip)" fill="var(--land)" stroke="var(--line)" stroke-width="1">'
    s+=''.join(f'<path d="{p}"/>' for p in paths)+'</g><text x="40" y="40" class="map-caption">N ↑ · 地理位置示意</text><text x="360" y="390" class="map-caption">地 中 海</text>'
    offsets=[(22,12),(20,25),(-50,-12),(18,25),(30,0),(-55,-20)]
    for i,p in enumerate(PLACES):
        x,y=xy(p['lon'],p['lat']);dx,dy=offsets[i];s+=f'<g class="geo-point" data-geo="{i}"><circle cx="{x}" cy="{y}" r="6"/><line x1="{x}" y1="{y}" x2="{x+dx}" y2="{y+dy}"/><circle class="geo-label" cx="{x+dx}" cy="{y+dy}" r="15"/><text x="{x+dx}" y="{y+dy+5}" text-anchor="middle">{i+1}</text></g>'
    return s+'</svg>'

def render_atlas():
    s='<div class="study-thesis"><span>✦ 核心判断</span><p><b>传统不是一条自动进步的直线，而是一连串对“知识为谁、学习为何”的重新回答。</b>这六个地点是阅读锚点，不构成完整教育史，也不表示彼此有直接的师承或单线传播。</p></div><h3>一张地理图，六个文化问题</h3><p>本地图随网页内置，无需外部地图服务器。数字与下方按钮对应；选择地点可联动历史说明，在线底图需要主动加载。</p>'+geography()+'<p class="source-note">底图：Natural Earth 1:110m 公有领域陆地数据；等距经纬示意，非导航测量图。坐标为城市附近参考点，非历史校园或遗址精确界址。<a href="https://www.naturalearthdata.com/about/terms-of-use/">数据许可</a></p><div class="atlas-stops">'
    for i,p in enumerate(PLACES):s+=f'<button data-stop="{i}" aria-pressed="{str(i==0).lower()}"><span>{p["icon"]}</span><b>{i+1} · {p["name"]}</b><small>{p["date"]} · {p["word"]}</small></button>'
    s+='</div><div class="atlas-focus" aria-live="polite"><b id="atlasFocus">雅典 · 养成</b><p id="atlasSummary">身体与心智共同参与学习；继承训练，也审察目的。</p></div><div class="memory-controls"><button id="atlasPlay" aria-pressed="false">▶ 播放六地记忆</button><button id="atlasStop">停止并复位</button></div><h3>现代在线地图：看地理，不替代历史</h3><p>默认不请求在线底图，避免拖慢阅读。点击加载后可缩放、平移；切换服务不会丢失下方历史内容。“在线”表示访问服务商提供的现行地图，不表示实时监测古迹或复原古代边界。</p><div class="map-controls"><label>地图服务 <select id="mapProvider"><option value="google">Google Maps · 内嵌</option><option value="osm">OpenStreetMap · 内嵌</option><option value="bing">Bing Maps · 新窗口</option><option value="apple">Apple Maps · 新窗口</option><option value="geo">GeoHack · 多平台入口</option></select></label><button id="loadMap">加载所选地点地图</button><button id="unloadMap">关闭在线地图</button><a id="mapExternal" target="_blank" rel="noopener noreferrer" href="https://www.openstreetmap.org/?mlat=37.98&amp;mlon=23.73#map=11/37.98/23.73">新窗口打开 ↗</a></div><p id="mapStatus" class="source-note" aria-live="polite">尚未加载。服务受网络及地区影响；若空白，请切换服务或新窗口打开。离线地理图始终保留。</p><div id="liveMap" class="live-map" hidden></div><h3>历史—文化—教育：逐地读懂</h3>'
    for i,p in enumerate(PLACES):s+=f'<article class="culture-card" id="culture-{i}"><h4>{p["icon"]} {i+1} · {p["name"]}｜{p["date"]}</h4><div class="culture-region">{p["region"]}</div><p><b>历史事实：</b>{p["fact"]} <a class="ref" href="{p["source"]}">来源 ↗</a></p><p class="note-core"><b>教育意义（本站分析）：</b>{p["meaning"]}</p><p class="note-boundary"><b>辨析边界：</b>{p["limit"]}</p></article>'
    s+='<h3>概念路线：养成 → 辨取 → 论证 → 建校 → 教问 → 辨恩</h3><div class="concept-route">'+''.join(f'<div><span>{p["icon"]}</span><b>{p["word"]}</b><small>{p["name"]}</small></div>' for p in PLACES)+'</div><p>这是帮助复述的概念顺序，并非六阶段发展定律。它帮助读者把本书的身体与乐教、自由技艺、哲学与神学，放进不同历史问题中思考。</p>'
    s+='<h3>文化迁移：哪些可学，哪些要重作</h3>'+table(['问题','可继承的要求','进入中文课堂时的判断'],[('语言','细读、语法辨析、准确翻译与表达。','汉语阅读与写作也可承担训练；学习古典语言要说明具体目标，不能只凭身份感。'),('共同体','学习需要榜样、秩序与相互责任。','尊敬教师不等于不准提问；学生质疑也须准确、公平。'),('审美','作品、节奏与形式训练注意和判断。','先认真听、看、比较，再解释理由；不能把某一地域的审美习惯等同圣洁。'),('制度','持续课程、师资训练与可复核评价。','依据年龄、语言、资源作安排；“复古”不能代替对真实学生的了解。')])
    s+='<div class="study-thesis"><span>↗ 回到本书</span><p>本书值得读，因为它把七艺放回更完整的教育理解；历史值得查，因为它使我们看清哪些是恒常问题、哪些是处境性的回答。<b>借鉴传统的成熟标志，是能解释为什么保留、为什么修订。</b></p></div><p class="source-note">希波地名核对：<a href="https://academic.oup.com/edited-volume/61673/chapter-abstract/548932204">Oxford Classical Dictionary</a>。历史资料核对：2026-10-23；本节为原创背景导读，不冒充本书逐页内容。</p>'
    return dict(id='history-atlas',eyebrow='历史 × 地理 × 文化',title='六地教育地图：传统怎样进入课堂',lead='把历史记成六个问题，而不是一串孤立年代。',body=s)
