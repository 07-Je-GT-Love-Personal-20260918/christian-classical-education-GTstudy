"""Opening essay, reading sequence and shared editorial navigation."""
from html import escape

ICONS = {
    'book': '<path d="M12 6a7 7 0 0 0-9-2v14a7 7 0 0 1 9 2 7 7 0 0 1 9-2V4a7 7 0 0 0-9 2zm0 0v14"/>',
    'compass': '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    'tree': '<path d="M12 21v-9m0 4C6 16 4 13 4 9c5 0 8 2 8 7zm0-4c0-5 3-8 8-8 0 5-3 8-8 8z"/>',
    'map': '<path d="m3 6 6-3 6 3 6-3v15l-6 3-6-3-6 3zm6-3v15m6-12v15"/>',
    'tools': '<path d="M4 20h16M6 16l4-4 3 2 5-7m-4 0h4v4"/>',
    'shield': '<path d="m12 22 3-2c4-3 5-6 5-10V5l-8-3-8 3v5c0 4 1 7 5 10zm-3-10 2 2 4-4"/>',
    'arrow': '<path d="M4 12h15m-5-5 5 5-5 5"/>',
    'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l2 2m10 10 2 2M5 19l2-2M17 7l2-2"/>',
    'back': '<path d="M20 12H5m6-6-6 6 6 6"/>',
    'up': '<path d="M12 20V5m-6 6 6-6 6 6"/>',
    'down': '<path d="M12 4v15m-6-6 6 6 6-6"/>',
    'home': '<path d="m3 10 9-7 9 7v10H3zM9 20v-6h6v6"/>',
    'pen': '<path d="m14 5 5 5M4 20l1-5L16 4l4 4L9 19z"/>',
    'more': '<circle cx="12" cy="5" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="12" cy="19" r="1"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
}

def icon(name):
    return f'<svg class="ui-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

CHAPTERS = [
    ('purpose', '教育为了什么', 'compass', '从受造、堕落、救赎与成全确立教育的目的，也看清教师的责任。', (
        ('education-essence','教育的目的'), ('lat-bible','救赎故事中的教育'), ('faith-culture','圣约与信仰辨析'))),
    ('book', '怎样读懂这本书', 'tree', '从敬虔、身体与乐教出发，理解七艺、哲学和神学的关系。', (
        ('sec-lat','原书的问题与结构'), ('lat-tree','教育之树'), ('lat-part-one','敬虔、身体与乐教'), ('lat-part-two','语言三艺与数学四艺'), ('lat-part-three','哲学与智慧'), ('lat-part-four','神学、呼召与文化'), ('lat-contents','原书目录坐标'), ('lat-appendices','附录研究问题'))),
    ('history', '传统怎样形成', 'map', '沿雅典、希波、巴黎到改革宗城市，追踪问题如何随地域与制度变化。', (
        ('history-atlas','六地地图与年代'), ('learning-lab','历史读法与课堂案例'))),
    ('practice', '怎样在课堂检验', 'tools', '拿一份学生作品来检验技艺、判断与服事，再用认信校准教育边界。', (
        ('curriculum-design','课程与进度'), ('teaching-methods','教学方法'), ('lat-classroom','三个教学案例'), ('workshop','学习证据工作坊'), ('lat-confessional','改革宗辨析'), ('discernment-practice','实践中的取舍'), ('lat-review','复习与共读'))),
    ('reference', '原典与书目', 'shield', '读三份普世信经和三项联合信条，按问题查阅延伸书目与来源。', (
        ('creed-hall','认信原典与背诵'), ('book-library','延伸书目'), ('sources','来源与编校'))),
]

THEME = """
const root=document.documentElement;
try{root.classList.toggle('dark',localStorage.getItem('cce-theme')==='dark')}catch{}
if(location.hash && !['#top','#start','#route','#main','#pageBottom'].includes(location.hash)) location.replace('study.html'+location.hash);
document.addEventListener('DOMContentLoaded',()=>document.querySelector('#homeTheme').addEventListener('click',()=>{
 const dark=root.classList.toggle('dark');try{localStorage.setItem('cce-theme',dark?'dark':'light')}catch{}
}));
"""

def chapter_links(prefix=''):
    return ''.join(f'<a href="{prefix}#chapter-{key}" data-chapter-link="{key}">{icon(symbol)}<span>{title}</span></a>' for key,title,symbol,_,_ in CHAPTERS)

def chapter_block(chapter, sections):
    key,title,symbol,summary,_ = chapter
    index = next(i for i, item in enumerate(CHAPTERS) if item[0] == key)
    following = CHAPTERS[index + 1] if index + 1 < len(CHAPTERS) else None
    continuation = (f'<a class="chapter-next" href="#chapter-{following[0]}"><span>继续阅读 · {following[1]}</span>{icon("arrow")}</a>'
                    if following else '')
    return f'<div class="editorial-chapter" id="chapter-{key}"><header class="chapter-intro"><div class="chapter-symbol">{icon(symbol)}</div><div><h2>{title}</h2><p>{summary}</p></div></header>{"".join(sections)}{continuation}</div>'

def home(version):
    rows = ''.join(
        f'<a class="route-row" href="study.html#chapter-{key}"><span class="route-icon tone-{key}">{icon(symbol)}</span><span class="route-copy"><strong>{title}</strong><small>{summary}</small></span>{icon("arrow")}</a>'
        for key,title,symbol,summary,_ in CHAPTERS
    )
    cover = '<img src="study-cover.webp" width="960" height="720" alt="" fetchpriority="high">'
    return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>自由教育传统 · 阅读指南</title><meta name="description" content="从教育的目的出发，读懂自由七艺、历史和改革宗信仰，最后回到课堂。">
<link rel="stylesheet" href="editorial.css"><script>{THEME}</script></head>
<body class="editorial-home"><a class="home-skip" href="#main">跳到正文</a><header class="home-bar" id="top"><div class="home-bar-inner">
<a class="home-brand" href="./">{icon('book')}<span>自由教育传统</span></a>
<nav aria-label="主导航"><a href="study.html">深读</a><a href="study.html#creed-hall">认信原典</a><button id="homeTheme" type="button" aria-label="切换深浅主题">{icon('sun')}</button></nav></div></header>
<main id="main" class="home-shell">
<div class="opening" id="start"><div class="opening-copy"><p class="book-author">Kevin Clark · Ravi Jain</p><h1>自由教育传统</h1><p class="opening-question">学习怎样成为智慧？</p><p class="opening-lead">七艺训练理解与表达。整全教育还要教人判断什么值得爱，并用学到的本领服事邻舍。</p><div class="opening-actions"><a class="read-primary" href="study.html#chapter-purpose">开始阅读 {icon('arrow')}</a><a class="read-secondary" href="#route">查看阅读路线</a></div></div><figure class="opening-art">{cover}</figure></div>
<div class="home-body"><section class="home-route" id="route"><h2>阅读路线</h2><div>{rows}</div></section>
<aside class="home-recall"><div class="recall-symbol">{icon('compass')}</div><h2>用一件事读懂全书</h2><p>学生测出两株植物高度不同。他还需要说明误差、检验原因，最后把结果写成同学能照做的照料指南。</p>
<dl><div><dt>技艺</dt><dd>能如实观察、准确表达。</dd></div><div><dt>判断</dt><dd>能给理由、考虑反例。</dd></div><div><dt>责任</dt><dd>能让所学服务真实的人。</dd></div></dl>
<a href="study.html#workshop">查看课堂案例 {icon('arrow')}</a><details><summary>合上书，试着复述</summary><p>读完这三步，问自己：好成绩能证明学生学会了什么？老师凭什么判断？</p></details></aside></div>
<footer class="home-footer" id="pageBottom"><span>《自由教育传统》学习导读 · {escape(version)}</span><a href="study.html#sources">来源与版本</a></footer></main></body></html>"""

def covenant_reading():
    return dict(id='faith-culture', title='应许、教导与信心', eyebrow='', lead='圣约教导从神的应许出发，呼召人以信心与悔改回应。', body="""
<h3>神所应许的，与人所受托的</h3>
<p>申命记把教导放在一段已经发生的救赎之后。神先救以色列出埃及，父母才在吃饭、行路和休息时讲述神的作为，教孩子敬畏那位救主（申6:4—9）。在新约，保罗把儿女的教养放在主的管教与劝戒之下（弗6:4）。两处经文都把教导置于日常关系中。</p>
<p class="note-core"><b>应许给教导以方向，恩典使信心成为可能。</b>海德堡要理问答第74问把信徒儿女置于神的约与教会中。第65问把产生信心的工作归给圣灵，并指出福音的宣讲和圣礼在信心生发、坚固中的关系。可见的教导、告白和习惯都有实际意义，神使人重生的工作仍由神自己成就。</p>
<h3>把责任交给正确的人</h3>
<div class="study-verdicts"><article><h4>家庭 · 日常教养</h4><p>在真实生活中讲述神的作为，以自己的悔改和信实给孩子可见的榜样。</p></article>
<article><h4>教会 · 福音、圣礼与牧养</h4><p>按基督的设立宣讲福音、施行圣礼、牧养群羊。参比利时信条第29、33条。</p></article>
<article><h4>学校 · 知识、能力与责任</h4><p>要求学生如实记录、论证和改正。学习评价说明作品和能力的进展；属灵关怀须尊重其职分与关系。</p></article></div>
<h3>恩典与操练怎样相连</h3>
<p>多特信经第三、四项第11–17条把重生归于神有效的恩典，同时肯定神所设立的途径。课堂中可以要求勤勉，仍须把称义置于基督和信心的关系，把善行放回感恩的次序。比较海德堡第60、86问；比利时信条第22–24条。</p>
<details class="study-case"><summary>复述：课堂秩序能说明什么？</summary><p>秩序能说明课堂习惯与管理发生改变。教师据此给予具体反馈，也能与家庭协作关怀学生。信心的根基仍是基督的救恩。</p></details>""")

def core_thread():
    return """
<h3>同一堂课的三项责任</h3>
<p>让学生观察两株植物。事实层面，他须记下日期、单位和测量误差。判断层面，他须说明能否用光照或水量解释差异。实践层面，他须把结论写成另一位学生读得懂、能照做的照料办法。</p>
<div class="v10-flow"><article><b>观察与表达</b><p>句子能还原记录，数量能复核。</p></article><article><b>解释与判断</b><p>理由能接受反例，结论能随证据修订。</p></article><article><b>责任与服事</b><p>实际的人因此被帮助，受造物因此被认真照料。</p></article></div>
<h3>教育的目的怎样决定课程</h3>
<p>课程首先要说明希望学生学会什么，再决定读什么书、怎样练习、如何检验。身体、情感、语言和数量各有位置。古典传统为这些练习提供了成熟形式，基督教信仰给出爱神、爱人、诚实对待受造世界的方向。</p>
<h3>把学习成果说准确</h3>
<p class="note-core">学生能把一段文本说准确，这是阅读进步；能在被纠正时查证、修订，这是判断与习惯的进步。福音所赐的与神和好和新生命，有其在基督里的根基。</p>
<p>接下来沿整本圣经的故事，说明教育为什么有价值，为什么会偏离，以及教师靠什么继续忠心。</p>"""
