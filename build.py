from pathlib import Path
import json
import shutil
from html.parser import HTMLParser
from lat import LAT, TREE, DISC
from framework import EXTRA
from books import render_books, BOOKS
from atlas import render_atlas, PLACES
from learning_v9 import render_learning
from visuals import enrich, RELATIONS, ART_STEPS, CYCLE
from scripture import link_scripture
from study_v10 import (
    CREEDS, confessions_page, creed_page, load_cci, memory_map, render_creed_hall,
    render_history_lens, render_workshop, source_footer,
)

from editorial import CHAPTERS, chapter_block, chapter_links, core_thread, covenant_reading, home, icon

ROOT=Path(__file__).resolve().parent
SLUG='christian-classical-education-GTstudy'
VERSION='2026-12-01 v11'
class EditorialNotes(HTMLParser):
    """Move provenance paragraphs to the end of the section that uses them."""

    def __init__(self, body):
        super().__init__(convert_charrefs=False)
        self.body = []
        self.notes = []
        self.current = None
        self.feed(body)
        self.close()

    def _write(self, value):
        (self.body if self.current is None else self.current).append(value)

    def handle_starttag(self, tag, attrs):
        classes = dict(attrs).get('class', '').split()
        if tag == 'p' and 'source-note' in classes and 'aria-live' not in dict(attrs) and 'id' not in dict(attrs):
            self.current = []
        self._write(self.get_starttag_text())

    def handle_endtag(self, tag):
        self._write(f'</{tag}>')
        if tag == 'p' and self.current is not None:
            note = ''.join(self.current)
            self.current = None
            if any(word in note for word in ('来源', '核对', '整理', '逐字', '照录', '校勘', '版本', '页码', '许可', '原书', '原创', '授权', '底图')):
                self.notes.append(note)
            else:
                self.body.append(note)

    def handle_data(self, data):
        self._write(data)

    def handle_entityref(self, name):
        self._write(f'&{name};')

    def handle_charref(self, name):
        self._write(f'&#{name};')

    def handle_startendtag(self, tag, attrs):
        self._write(self.get_starttag_text())


def section(a,n):
    parsed = EditorialNotes(a["body"])
    if parsed.notes:
        section_sources.append(f'<li><a href="#{a["id"]}">{a["title"]}</a>{"".join(parsed.notes)}</li>')
    bottom = source_footer('各模块来源与编校说明', '<ul>'+''.join(section_sources)+'</ul>') if a["id"] == 'sources' else ''
    memory = memory_map(a["id"], a["title"]) if a["id"] != 'sources' else ''
    body = '\n'.join(line.rstrip() for line in ''.join(parsed.body).split('\n'))
    labels = {'lat-contents':'展开原书目录','lat-appendices':'展开七个附录','book-library':'展开书目馆'}
    if a['id'] in labels:
        body = f'<details class="study-search reading-appendix" id="contents-{a["id"]}"><summary>{labels[a["id"]]}</summary>{body}</details>'
    body += memory + bottom
    return f'<section class="section" id="{a["id"]}"><div class="section-head"><div><h2>{a["title"]}</h2></div></div><p class="lead">{a["lead"]}</p><div class="body-content">{body}</div></section>'
items={a['id']:dict(a) for a in LAT+EXTRA}
enrich(items)
items["history-atlas"]=render_atlas()
items["history-atlas"]["body"] = items["history-atlas"]["body"].replace('<h3>历史—文化—教育：逐地读懂</h3>', render_history_lens()+'<h3>历史—文化—教育：逐地读懂</h3>')
items["faith-culture"]=covenant_reading()
items["education-essence"].update(title='教育怎样养成智慧', lead='判断教育，先看学生怎样理解真实的事物，并怎样运用所学。', body=core_thread())
items["workshop"]=render_workshop()
items["creed-hall"]=render_creed_hall()
items["learning-lab"]=render_learning()
order=['education-essence','lat-bible','sec-lat','history-atlas','faith-culture','learning-lab','lat-contents','lat-tree','lat-part-one','lat-part-two','lat-part-three','lat-part-four','lat-appendices','curriculum-design','teaching-methods','lat-classroom','lat-confessional','discernment-practice','lat-review']
searchbox='<details class="study-search"><summary>搜索深读正文</summary><div class="search-box"><label for="search" class="sr-only">搜索本页</label><input id="search" type="search" placeholder="搜索：诗性知识 / 七艺 / 课程 / 恩典"></div><p id="searchStatus" class="source-note" aria-live="polite">输入关键词，定位相关章节。</p><ul id="searchResults"></ul></details>'
items[order[0]]['body']=items[order[0]]['body']+searchbox
recall='''<div class="memory"><div class="eyebrow">本书概念回忆卡 <span id="memoryCount"></span></div><p class="question" id="memoryQuestion"></p><div class="answer" id="memoryAnswer" hidden></div><div class="memory-controls"><button id="revealMemory" aria-controls="memoryAnswer" aria-expanded="false">查看答案</button><button id="prevMemory">← 上一张</button><button id="nextMemory">下一张 →</button><button id="shuffleMemory">随机一张</button></div></div>'''
items['lat-review']['body']=recall+items['lat-review']['body']
items['book-library']=dict(id='book-library',eyebrow='延伸书目 · 版本 · 原创评析',title='书目馆：围绕问题选择下一本书',lead='主读始终是《自由教育传统》。31项核心与关联书目，为不同问题提供延伸路径。',body=render_books())
items['sources']=dict(id='sources',eyebrow='证据 · 版本 · 阅读边界',title='回到来源：什么已经核实，什么仍需原文',lead='框架有依据，解读有边界，应用接受检验。',body='''<div class="callout"><b>三层内容，分别对待</b><p>照片中的题名、目录与教育树是用户提供的资料；总体范式以作者和出版社公开材料核对；神学辨析、教学案例、课程安排和讨论答案是本站原创分析。没有获得全书正文，不声称完成逐页解读。</p></div><ul class="focused-sources"><li><a href="https://classicalacademicpress.com/products/the-liberal-arts-tradition-a-philosophy-of-classical-christian-education">Classical Academic Press：本书出版页</a>——核对英文作者、版本与出版资料。</li><li><a href="https://classicalu.com/wp-content/uploads/Liberal-Arts-Tradition-Lesson-2.pdf">作者课程第2课：范式</a>——核对七艺与更大教育结构的关系。</li><li><a href="https://classicalu.com/wp-content/uploads/Liberal-Arts-Tradition-Lesson-3.pdf">作者课程第3课：PGMAPT</a>——核对总体概念，不把讲义等同全书。</li><li><a href="https://canrc.org/heidelberg-catechism">海德堡要理问答</a>、<a href="https://canrc.org/belgic-confession">比利时信条</a>、<a href="https://canrc.org/canons-of-dort">多特信经</a>——作为改革宗评析依据，不为单一课程品牌背书。</li><li><a href="https://classical-christian-education-study-continental-20261012.surge.sh/#sec-lat">用户指定参考框架</a>——借鉴从教育本质到课程、实践、辨析、复习的组织方式；不将其中推断自动当作本书事实。</li></ul><p>照片未含版权页，中文译者、出版方和年份仍不确定；模糊目录不补造。书目馆另附各项来源。主读资料核对：2026-10-13。</p>''')
items['sources']['body']+='''<h3>圣约教导的认信依据</h3><ul><li><a href="confessions.html#heidelberg-65">海德堡第65问</a>、<a href="confessions.html#heidelberg-74">第74问</a>。信心、圣礼与儿女在圣约中的位置。</li><li><a href="confessions.html#belgic-29">比利时第29条</a>与<a href="confessions.html#belgic-33">第33条</a>。教会、牧养与圣礼的职分。</li><li><a href="confessions.html#dort-40">多特信经第三、四项第11–17条</a>。重生与蒙恩途径。</li></ul>'''
items['sources']['body']+='''<h3>经文版本与引用说明</h3><p>经文按钮采用《和合本修订版》2010（RCUVSS，简体上帝版）。已收录的短段以简体随网页保存；其余引用与整章在卡片内加载信望爱承载的繁体上帝版。经文版权属香港圣经公会。© 2006, 2010 Hong Kong Bible Society.</p><p class="source-note">内置摘录沿用 v9 的短段范围。罗8:20—21按来源合并显示，不人为拆开。来源：<a href="https://www.bible.com/zh-CN/bible/140/ROM.8.RCUVSS">YouVersion · RCUVSS</a>。核对日期：2026-11-30。</p>'''
order+=['workshop','creed-hall','book-library','sources']
section_sources = []
grouped = [entry for chapter in CHAPTERS for entry, _ in chapter[-1]]
assert set(grouped) == set(order) and len(grouped) == len(order)
parts = {key: section(items[key], index+1) for index, key in enumerate(grouped)}
chapters = ''.join(chapter_block(chapter,[parts[key] for key,_ in chapter[-1]]) for chapter in CHAPTERS)
css=(ROOT/'styles.css').read_text()+(ROOT/'enhancements.css').read_text()+(ROOT/'reading_v9.css').read_text()+(ROOT/'study_v10.css').read_text()+(ROOT/'editorial.css').read_text();js=(ROOT/'app.js').read_text()+(ROOT/'enhancements.js').read_text()+(ROOT/'reading_v9.js').read_text()+(ROOT/'verse_card.js').read_text()+(ROOT/'study_v10.js').read_text()
verse_data=(ROOT/'verses.json').read_text().replace('</','<\\/')
data=json.dumps({'chapters':[[key,title,entries] for key,title,_,_,entries in CHAPTERS],'places':PLACES,'tree':TREE,'recall':DISC,'relations':RELATIONS,'arts':ART_STEPS,'cycle':CYCLE},ensure_ascii=False).replace('</','<\\/')
output=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="《自由教育传统》深读：教育本质、圣经框架、敬虔与七艺、哲学神学、课程设计、教学方法和改革宗辨析。"><meta name="theme-color" content="#153e38"><title>自由教育传统｜基督教古典教育哲学深读｜{VERSION}</title><style>{css}</style></head><body class="editorial-study"><a class="skip" href="#main">跳到正文</a><header class="topbar" id="pageHeader"><div class="top-inner"><div class="top-left"><button id="tocToggle" aria-controls="sidebar" aria-expanded="true">隐藏目录</button><a class="brand" href="./">{icon("book")}<strong>自由教育传统</strong></a></div><div class="toolbar"><button id="headerHide" aria-controls="pageHeader">隐藏页眉</button><button id="fontToggle" class="font-button" aria-label="调整正文字号">字 A+</button><button id="themeToggle">☾ 深色</button></div></div><div class="progress-track"><div id="progress"></div></div></header><button id="headerShow" aria-controls="pageHeader" hidden>显示页眉</button><div id="tocResize" role="separator" tabindex="0" aria-label="调整目录宽度：左右拖动或使用方向键" aria-orientation="vertical" aria-valuemin="220" aria-valuemax="520" aria-valuenow="265"></div><div class="layout"><aside id="sidebar" aria-label="详细目录"><div class="toc-label">深读目录</div><label class="toc-depth-label">展开层级<select id="tocDepth"><option value="4">四级 · 全部</option><option value="3">三级 · 细读</option><option value="2" selected>二级 · 节标题</option><option value="1">一级 · 五章</option></select></label><div class="toc-actions"><button id="tocCollapse">折叠分支</button><button id="tocExpand">展开全部</button></div><p class="source-note">点标题阅读，点箭头展开。</p><nav id="toc"></nav></aside><main id="main"><header class="study-intro" id="top"><a href="./">← 阅读指南</a><h1>自由教育传统 · 深读</h1><p>目的、方法、历史、课堂与认信。按顺序读，或从目录进入一个问题。</p><nav aria-label="阅读章节">{chapter_links()}</nav></header>{chapters}<footer class="footer" id="pageBottom"><b>《自由教育传统》学习导读 · {VERSION}</b><p><a href="https://github.com/07-Je-GT-Love-Personal-20260918/{SLUG}">源码仓库 · {SLUG}</a></p></footer></main></div><button id="backtop" class="backtop" aria-label="返回顶部">↑</button><nav class="reading-dock" aria-label="阅读快捷导航"><div id="navItems" hidden><button id="navBack" title="返回上一页或上个位置" aria-label="返回">{icon("back")}</button><button id="navForward" title="前进" aria-label="前进">{icon("arrow")}</button><a href="#top" title="到顶部" aria-label="到顶部">{icon("up")}</a><a href="#pageBottom" title="到底部" aria-label="到底部">{icon("down")}</a><a href="./" title="回到主页" aria-label="回到主页">{icon("home")}</a><button id="navToc" title="显示或隐藏目录" aria-label="切换目录">{icon("menu")}</button><button id="notesOpen" title="笔记与标记" aria-label="打开笔记">{icon("pen")}</button></div><button id="navTools" aria-expanded="false" aria-controls="navItems" title="展开阅读工具" aria-label="展开阅读导航">{icon("more")}</button></nav><aside id="notesPanel" aria-label="我的阅读笔记" hidden><div class="notes-head"><b>✎ 我的笔记 · <span id="noteCount">0</span></b><button id="notesClose" aria-label="关闭笔记">×</button></div><p class="source-note">选择样式，再点“开始标记段落”，点击正文即可标记。可添加自己的理解；仅保存在当前浏览器，不会跨设备同步。</p><div class="note-palette"><button data-note-style="gold" aria-pressed="true">金色·核心</button><button data-note-style="mint" aria-pressed="false">绿色·联系</button><button data-note-style="rose" aria-pressed="false">珊瑚·难点</button><button data-note-style="bold" aria-pressed="false">加粗·定义</button><button data-note-style="blue" aria-pressed="false">蓝线·论证</button><button data-note-style="line" aria-pressed="false">紫虚线·待查</button></div><div class="note-tools"><button id="noteMode" aria-pressed="false">开始标记段落</button><button id="noteExport">导出备份</button><label class="import-label">导入备份<input id="noteImport" type="file" accept="application/json,.json"></label></div><p id="noteStatus" class="source-note" aria-live="polite">笔记留在本机；建议导出备份。</p><ol id="noteList"></ol></aside><button type="button" id="noteExit" hidden>结束标记</button><script type="application/json" id="verseData">{verse_data}</script><script>const DATA={data};</script><script>{js}</script></body></html>'''
output=link_scripture(output)
cci=load_cci()
for folder in ['public','docs']:
    (ROOT/folder).mkdir(exist_ok=True)
    (ROOT/folder/'index.html').write_text(home(VERSION), encoding='utf-8')
    (ROOT/folder/'study.html').write_text(output, encoding='utf-8')
    shutil.copyfile(ROOT/'editorial.css', ROOT/folder/'editorial.css')
    (ROOT/folder/'reader.css').write_text(css, encoding='utf-8')
    shutil.copyfile(ROOT/'verse_card.js', ROOT/folder/'verse-card.js')
    for creed in CREEDS:
        slug = creed[0]
        (ROOT/folder/f'creed-{slug}.html').write_text(creed_page(creed, cci[slug], verse_data), encoding='utf-8')
    (ROOT/folder/'confessions.html').write_text(confessions_page(cci, verse_data), encoding='utf-8')
    for media in ('garden-poster.webp','garden-study.mp4','garden-study.vtt','study-cover.webp'):
        shutil.copyfile(ROOT/'media'/media, ROOT/folder/media)
(ROOT/'docs/.nojekyll').touch()
print(json.dumps({'html_bytes':len(output.encode()),'sections':len(parts),'books':len(BOOKS),'recall':len(DISC)},ensure_ascii=False))
