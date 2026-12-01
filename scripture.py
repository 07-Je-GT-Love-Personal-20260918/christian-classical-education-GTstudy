"""Link Scripture references without changing the wording or punctuation."""
import re
from html.parser import HTMLParser

BOOKS = dict(pair.split('=') for pair in (
    '创=GEN 出=EXO 利=LEV 民=NUM 申=DEU 书=JOS 士=JDG 得=RUT 撒上=1SA 撒下=2SA 王上=1KI 王下=2KI '
    '代上=1CH 代下=2CH 拉=EZR 尼=NEH 斯=EST 伯=JOB 诗=PSA 箴=PRO 传=ECC 歌=SNG 赛=ISA 耶=JER 哀=LAM 结=EZK '
    '但=DAN 何=HOS 珥=JOL 摩=AMO 俄=OBA 拿=JON 弥=MIC 鸿=NAM 哈=HAB 番=ZEP 该=HAG 亚=ZEC 玛=MAL '
    '太=MAT 可=MRK 路=LUK 约=JHN 徒=ACT 罗=ROM 林前=1CO 林后=2CO 加=GAL 弗=EPH 腓=PHP 西=COL '
    '帖前=1TH 帖后=2TH 提前=1TI 提后=2TI 多=TIT 门=PHM 来=HEB 雅=JAS 彼前=1PE 彼后=2PE '
    '约一=1JN 约二=2JN 约三=3JN 约壹=1JN 约贰=2JN 约叁=3JN 犹=JUD 启=REV').split())
BOOKS.update({k.translate(str.maketrans('创书诗传赛耶结弥鸿玛约罗启门亚贰叁','創書詩傳賽耶結彌鴻瑪約羅啟門亞貳參')):v for k,v in list(BOOKS.items())})
BOOKS.update(dict(pair.split('=') for pair in '創世記=GEN 创世记=GEN 罗马书=ROM 羅馬書=ROM 约翰福音=JHN 約翰福音=JHN 詩篇=PSA 诗篇=PSA 希伯来书=HEB 希伯來書=HEB 申命记=DEU 申命記=DEU 以弗所书=EPH 以弗所書=EPH 歌罗西书=COL 歌羅西書=COL 哥林多前书=1CO 哥林多前書=1CO 启示录=REV 啟示錄=REV 提摩太后书=2TI 提摩太後書=2TI 约翰一书=1JN 約翰一書=1JN'.split()))
PATTERN = (
    r'(?P<book>'+'|'.join(sorted(BOOKS,key=len,reverse=True))+r')[ \u00a0]*'
    r'(?P<chapter>[1-9][0-9]{0,2})(?:[:：．.](?P<verse>[1-9][0-9]{0,2}))?'
    r'(?:[–—－\-至](?P<end>[1-9][0-9]{0,2})(?:[:：．.](?P<last>[1-9][0-9]{0,2}))?)?'
    r'(?![0-9%％])')
REF = re.compile(PATTERN)
FOLLOW = re.compile(r'([；;，、,][ \u00a0]*)([1-9][0-9]{0,2})(?:[:：．.]([1-9][0-9]{0,2}))?(?:[–—－\-至]([1-9][0-9]{0,2})(?:[:：．.]([1-9][0-9]{0,2}))?)?(?![0-9%％])')
BASE = 'https://www.bible.com/zh-CN/bible/140/'
CHAPTERS = dict(zip(
    'GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split(),
    (50,40,27,36,34,24,21,4,31,24,22,25,29,36,10,13,10,42,150,31,12,8,66,52,5,48,12,14,3,9,1,4,7,3,3,3,2,14,4,28,16,24,21,28,16,16,13,6,6,4,4,5,3,6,4,3,1,13,5,5,3,5,1,1,1,22)))
FHL_BOOKS = dict(zip(CHAPTERS, (
    '創 出 利 民 申 書 士 得 撒上 撒下 王上 王下 代上 代下 拉 尼 斯 伯 詩 箴 傳 歌 賽 耶 哀 結 但 何 珥 摩 俄 拿 '
    '彌 鴻 哈 番 該 亞 瑪 太 可 路 約 徒 羅 林前 林後 加 弗 腓 西 帖前 帖後 提前 提後 多 門 來 雅 彼前 彼後 約一 約二 約三 猶 啟'
).split(), strict=True))

def link(label, book, chapter, verse=None, end=None, last=None):
    start = f'{book}.{chapter}'
    if verse:
        start += '.'+verse
    if end and verse and not last:
        start += '-'+end
    end_chapter = end if end and (last or not verse) else chapter
    last_verse = last or (end if verse and end else verse) or ''
    return (
        f'<a class="verse-ref" aria-controls="verseCard" data-book="{book}" data-fhl-book="{FHL_BOOKS[book]}" '
        f'data-chapter="{chapter}" data-endchapter="{end_chapter}" '
        f'data-firstverse="{verse or ""}" data-lastverse="{last_verse}" '
        f'href="{BASE}{start}.RCUVSS" aria-expanded="false">{label}</a>'
    )

def link_text(value):
    out, pos = [], 0
    for m in REF.finditer(value):
        if m.start() < pos:
            continue
        bookName,chapter,verse,end,last = m.groups()
        book = BOOKS[bookName]
        if CHAPTERS[book] == 1 and verse is None:
            chapter, verse = '1', chapter
        if int(chapter) > CHAPTERS[book] or ((last or not verse) and end and int(end)>CHAPTERS[book]):
            continue
        if not m.group('verse') and CHAPTERS[book] != 1 and (re.match(r'\s*(?:世纪|年代|[年月日%％])',value[m.end():]) or (bookName in ('约','約') and ' ' in m[0])):
            continue
        if not verse and m.start() and value[m.start()-1] in '盟抵斷断公海新简簡':
            continue
        out.extend((value[pos:m.start()],link(m[0],book,chapter,verse,end,last)))
        pos = m.end()
        while tail := FOLLOW.match(value,pos):
            separator, number, second, finish, final = tail.groups()
            if second or not verse:
                if int(number)>CHAPTERS[book]:break
                chapter, verse = number,second
                part = link(tail[0][len(separator):],book,chapter,verse,finish,final)
            elif separator.strip() in '，、,':
                part = link(tail[0][len(separator):],book,chapter,number,finish,final)
            else:
                break
            out.extend((separator,part))
            pos = tail.end()
    return ''.join(out)+value[pos:]

class Linker(HTMLParser):
    omitted = {'script','style','textarea','a','button','select','svg','code','pre','title','summary'}
    def __init__(self, html):
        super().__init__(convert_charrefs=False)
        self.parts=[]
        self.skip=[]
        self.feed(html)
        self.close()
    def handle_starttag(self,tag,attrs):
        self.parts.append(self.get_starttag_text())
        if tag in self.omitted:self.skip.append(tag)
    def handle_endtag(self,tag):
        self.parts.append(f'</{tag}>')
        if self.skip and self.skip[-1]==tag:self.skip.pop()
    def handle_startendtag(self,tag,attrs):self.parts.append(self.get_starttag_text())
    def handle_data(self,data):self.parts.append(data if self.skip else link_text(data))
    def handle_entityref(self,name):self.parts.append('&'+name+';')
    def handle_charref(self,name):self.parts.append('&#'+name+';')
    def handle_decl(self,text):self.parts.append('<!'+text+'>')
    def handle_comment(self,text):self.parts.append('<!--'+text+'-->')


def link_scripture(html):
    return "".join(Linker(html).parts)
