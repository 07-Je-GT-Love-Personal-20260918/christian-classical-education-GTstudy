"""Content and view markup for the field atlas, memory maps and creed practice."""
from html import escape
import hashlib
import json
from pathlib import Path

from scripture import link_scripture
from lat import table

CCI = 'https://ccifellowship.org/books/book-of-praise'
CREEDS = [
    ('apostles', '使徒信经', '父、子、圣灵', [
        ('创造', '谁创造天地？', '全能的父是天地的创造者。'),
        ('救赎', '子的工作怎样展开？', '从降生、受苦与受死，到复活、升天与再来审判。'),
        ('盼望', '圣灵与教会怎样连到末后的盼望？', '圣灵、教会与圣徒相通，连到赦罪、身体复活与永生。'),
    ]),
    ('nicene', '尼西亚信经', '独一神、同质、复活', [
        ('神性', '为什么敬拜基督？', '子与父同一神性，万物藉子受造。'),
        ('降卑', '神的儿子为我们做了什么？', '为我们的救恩降生、受死、复活，升天并将再来。'),
        ('教会与将来', '信经怎样从圣灵走向盼望？', '承认圣灵的神性，宣认教会、一洗和死人复活的盼望。'),
    ]),
    ('athanasian', '亚他那修信经', '一体三位、一位二性', [
        ('三位一体', '什么是一，什么是三？', '一个神性，父、子、灵三个位格；位格可以区分，神性不可分割。'),
        ('道成肉身', '基督怎样既是神又是人？', '同一位基督具有完整神性与完整人性；二性各保其特性。'),
        ('终末', '宣认如何指向基督的工作？', '从基督为我们受苦、复活、升天，记到再来、复活与审判。'),
    ]),
]
FORMS = [
    ('海德堡要理问答', 'heidelberg-catechism', '问答1–2、21、60、86、103', '安慰 → 认识罪 → 蒙救赎 → 感恩生活。'),
    ('比利时信条', 'the-belgic-confession', '第2、7、12、14、22–24、29–35条', '启示 → 创造与堕落 → 称义与成圣 → 教会与圣礼。'),
    ('多特信经', 'canons-of-dort', '第一项及第三、四项第11–17条', '拣选出于恩典；神使人重生，并使用所设立的途径。'),
]

HISTORY_LENSES = [
    ('雅典', '身体与言说进入城邦公共生活', '教育的资格常受身份与性别限制。', '同一场课堂辩论如何让平时少发言的学生也提出证据？'),
    ('希波', '晚期罗马北非的拉丁读写与释经', '地理上的北非与学术上的拉丁世界可以同时成立。', '用一项非基督教学者的成果，说明它在哪些问题上有效。'),
    ('巴黎', '跨地域学人与拉丁学术语言', '讲解和答辩依赖共同术语，也有进入门槛。', '先向同桌复述反方观点，经对方认可后才回应。'),
    ('日内瓦', '城市、学院和教会共同面对人才培养', '1559年创校可核实，现今课程仍要逐项论证。', '分别写出家长、任课教师、教会长老能承担的一件事。'),
    ('海德堡', '本地语言、公共教导和问答结构', '背诵帮助检索全貌，迁移还需要解释。', '合上书后，用自己的例子说明感恩怎样产生顺服。'),
    ('多特', '跨地区教会在争议中形成共同告白', '会议核心是救恩，适用于教育的是恩典与责任的区分。', '写出同一学生的技能进步与属灵关怀各该怎样回应。'),
]

def render_history_lens():
    groups = [
        ('history', '年代与制度', lambda location, place, culture, question: place['date'] + ' · ' + place['fact']),
        ('culture', '语言与社会', lambda location, place, culture, question: culture),
        ('classroom', '中文课堂', lambda location, place, culture, question: question),
    ]
    from atlas import PLACES
    buttons = []
    panels = []
    for i, (key, label, describe) in enumerate(groups):
        buttons.append(f'<button type="button" data-lens="{key}" aria-pressed="{str(i == 0).lower()}">{label}</button>')
        cards = []
        for place, (location, society, caution, question) in zip(PLACES, HISTORY_LENSES, strict=True):
            cultural_context = society + '。' + caution
            cards.append(f'<article><b>{place["icon"]} {location}</b><p>{describe(location, place, cultural_context, question)}</p></article>')
        panels.append(f'<div class="culture-lens" data-lens-panel="{key}"{" hidden" if i else ""}>{"".join(cards)}</div>')
    return '<h3>一张图的三种读法</h3><div id="historyLens" class="history-lens"><div class="study-mode" role="group" aria-label="地图阅读角度">' + ''.join(buttons) + '</div>' + ''.join(panels) + '</div>'

def memory_map(section_id, label):
    modes = [
        ('tiles', '▦', '图标卡'), ('flow', '⇢', '关系链'), ('tree', '♧', '分支图'),
        ('table', '▤', '对照表'), ('recall', '◇', '主动回忆'),
    ]
    buttons = ''.join(
        f'<button type="button" data-study-mode="{mode}" aria-controls="memory-{section_id}" aria-pressed="{str(mode == "tiles").lower()}"><span aria-hidden="true">{icon}</span> {name}</button>'
        for mode, icon, name in modes
    )
    return f'''<details class="study-memory" data-study-memory data-label="{escape(label, quote=True)}">
<summary id="memory-heading-{section_id}"><span aria-hidden="true">◇</span> 图标记忆地图</summary>
<div class="study-mode" role="group" aria-label="记忆地图模式">{buttons}</div>
<div id="memory-{section_id}" class="study-canvas"></div></details>'''

def source_footer(title, body):
    return f'<details class="study-sources"><summary>{title}</summary>{body}</details>'

def render_workshop():
    return dict(id='workshop', eyebrow='经文 · 教义 · 一堂课', title='怎样判断一堂课有没有养成智慧',
        lead='用同一件课堂作品，分别检查技艺、判断与邻舍是否真的从中得益。',
        body='''<div class="v10-flow"><article><b>◉ 观察</b><p>记录两株植物同一天的高度，注明误差。</p></article><article><b>∴ 判断</b><p>提出一个竞争解释，再说怎样检验。</p></article><article><b>✋ 服事</b><p>把照料办法写给低年级同学，请对方试用。</p></article></div>
<h3>三把尺子，分开使用</h3>
<div class="study-verdicts"><article><h4>事实证据</h4><p>每条解释都标明来自观察、推论还是资料。高分只记录可见的学习成果。</p></article><article><h4>圣经神学</h4><p>受造物值得如实观察；堕落使人可能扭曲证据；恩典呼召人以能力服事；复活盼望支持有限工作中的忠心（创2:15；弗2:8—10；林前15:58）。</p></article><article><h4>圣约责任</h4><p>家庭有日常教导与榜样的责任；教会以道、圣礼和牧养服事；学校负责其受托的课程与评价（申6:4—9；弗6:4）。</p></article></div>
<h3>遇到冲突，怎样诊断</h3>
<div class="study-case"><details><summary>观察准确，结论武断</summary><p>保留准确的观察；要求指出一个与原结论同样能解释现象的因素，再设计对照。</p></details>
<details><summary>表达漂亮，材料无法复核</summary><p>先补原始记录、单位和出处，再评分表达。修辞的力量越大，作者越有义务诚实交代证据。</p></details>
<details><summary>纪律良好，教师把它当作信心证明</summary><p>把规律行为记入课堂反馈，把属灵关怀交给相应的家庭与教会关系。重生出于神的恩典。参多特信经第三、四项第11–17条。</p></details></div>
<h3>一堂课的四幕短片</h3>
<video class="study-video" controls playsinline preload="none" aria-label="从记录到服事的四幕教学短片" poster="garden-poster.webp"><source src="garden-study.mp4" type="video/mp4"><track kind="captions" label="简体中文" srclang="zh-CN" src="garden-study.vtt" default></video>
<details class="study-case"><summary>查看短片文字稿</summary><ol><li>观察。记录日期、单位、植株高度。</li><li>表达。比较两组数据，说明测量误差。</li><li>判断。光照和水分都可能影响生长，设计对照来区分。</li><li>服事。写一份别人读得懂、能照做的照料说明。</li></ol></details>''')

def render_creed_hall():
    cards = []
    for slug, name, key, prompts in CREEDS:
        cards.append(f'<article><h3>{name}</h3><strong>{key}</strong><p>{prompts[0][1]}</p><a href="creed-{slug}.html">清洁原文与背诵 →</a></article>')
    forms = ''.join(f'<li><a href="confessions.html#{key}">{name}原文</a> · {where}<br>{focus}</li>'
        for key, (name, slug, where, focus) in zip(("heidelberg", "belgic", "dort"), FORMS, strict=True))
    return dict(id='creed-hall', eyebrow='三大信经 · 三项联合信条', title='认信与背诵',
        lead='先记创造、救赎与盼望，再用三一和基督二性的表达校准复述。',
        body='<div class="study-verdicts">'+''.join(cards)+'</div><h3>三份信经怎样互相照明</h3>'
        +table(['信经','阅读问题','把握重点'],[
            ('使徒信经','受洗者怎样简明宣认？','沿父、子、圣灵复述，从创造到身体复活。'),
            ('尼西亚信经','我们为何与父同样敬拜子？','读325与381年的会议背景，看子与父同质、受生非受造怎样保护救赎的告白。CCI 文本承接包含“和子”的西方传统。'),
            ('亚他那修信经','一与三怎样分别陈述？','一神性、三个位格。道成肉身后一位基督具完整神性和人性。'),
        ])+'<h3>三项联合信条阅读路径</h3><ul class="confession-path">'+forms+'</ul>'
)

def load_cci():
    path = Path(__file__).with_name('cci_texts.json')
    result = json.loads(path.read_text(encoding='utf-8'))
    documents = {document['key']: document for document in result['documents']}
    expected = {'apostles': 1, 'nicene': 1, 'athanasian': 1, 'heidelberg': 129, 'belgic': 37, 'dort': 63}
    if {key: len(document['sections']) for key, document in documents.items()} != expected:
        raise ValueError('CCI source sections do not match the verified edition')
    for document in documents.values():
        for section in document['sections']:
            for field, digest in [('text', 'sha256'), ('html', 'html_sha256')]:
                if hashlib.sha256(section[field].encode()).hexdigest() != section[digest]:
                    raise ValueError('CCI source hash mismatch: ' + section['title'])
    return documents

DOCK = """<nav class="reading-dock creed-dock" aria-label="阅读快捷导航"><div><button type="button" data-history="back" title="返回" aria-label="返回">‹</button><button type="button" data-history="forward" title="前进" aria-label="前进">›</button><a href="#top" title="顶部" aria-label="顶部">↑</a><a href="#pageBottom" title="底部" aria-label="底部">↓</a><a href="./" title="主页" aria-label="主页">⌂</a></div></nav>"""
READER_SCRIPT = """document.querySelectorAll('[data-history]').forEach(button=>button.addEventListener('click',()=>history[button.dataset.history]()));document.querySelector('[data-print]')?.addEventListener('click',()=>print());function openReference(){const panel=document.getElementById(location.hash.slice(1));if(panel?.matches('details'))panel.open=true}addEventListener('hashchange',openReference);openReference();"""

def reader_page(title, body, sources, verse_data):
    return link_scripture(f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · 自由教育传统</title><script>try{{document.documentElement.classList.toggle("dark",localStorage.getItem("cce-theme")==="dark")}}catch{{}}</script><link rel="stylesheet" href="reader.css"><script defer src="verse-card.js"></script></head>
<body class="creed-reading"><main id="top"><a class="creed-back" href="study.html#creed-hall">← 返回认信与背诵</a><h1>{title}</h1>{body}
<footer id="pageBottom">{source_footer('来源与版本说明', sources)}</footer></main>{DOCK}
<script type="application/json" id="verseData">{verse_data}</script><script>{READER_SCRIPT}</script></body></html>""")

def cci_attribution():
    return '<p>《敬拜手册》2015版中文文本采用同组织三大信经项目中用户确认可公开使用、已经与 CCI 原站核对的版本。构建时校验文字与排版源数据的 SHA-256。版权归原权利人。</p>'

def creed_page(creed, document, verse_data):
    slug, title, key, prompts = creed
    section = document['sections'][0]
    source = section['source']
    exercises = ''.join(f'<details class="study-case"><summary>{topic} · {question}</summary><p>{answer}</p></details>'
        for topic, question, answer in prompts)
    links = ''.join(f'<a href="creed-{other}.html">{name}</a>' for other, name, *_ in CREEDS if other != slug)
    body = f"""<div class="cci-original">{section['html']}</div>
<details class="study-case creed-practice"><summary>闭卷回忆 · {key}</summary>{exercises}</details>
<nav aria-label="其他信经">{links}<button type="button" data-print>打印清洁版</button></nav>"""
    sources = f'<p><a href="{source}">华人基督徒网络团契 · {title}</a></p>' + cci_attribution()
    return reader_page(title, body, sources, verse_data)

def confessions_page(documents, verse_data):
    contents = []
    index = []
    sources = []
    for key in ('heidelberg', 'belgic', 'dort'):
        document = documents[key]
        title = escape(document['title'])
        index.append(f'<a href="#{key}">{title}</a>')
        sections = []
        for i, section in enumerate(document['sections'], 1):
            sections.append(f'<details class="study-case confession-panel" id="{key}-{i}"><summary>{escape(section["title"])}</summary><div class="cci-original">{section["html"]}</div></details>')
        contents.append(f'<section id="{key}"><h2>{title}</h2>{"".join(sections)}</section>')
        sources.append(f'<li><a href="{escape(document["source"], quote=True)}">{title} · CCI 原站</a></li>')
    body = '<nav class="confession-menu" aria-label="信条目录">' + ''.join(index) + '</nav>' + ''.join(contents)
    return reader_page('三项联合信条', body, cci_attribution()+'<ul>'+''.join(sources)+'</ul>', verse_data)
