;(() => {
  const card = document.createElement('aside');
  card.id = 'verseCard';
  card.hidden = true;
  card.setAttribute('role', 'region');
  card.setAttribute('aria-labelledby', 'verseTitle');
  card.innerHTML = '<div class="verse-top"><strong id="verseTitle" tabindex="-1"></strong><button type="button" aria-label="关闭经文">×</button></div><p class="verse-version"></p><div class="verse-source-list" aria-label="选择章节"></div><div id="verseBody"></div><p class="source-note">和合本修订版 © 2006, 2010 香港圣经公会</p><a class="verse-source" target="_blank" rel="noopener">在来源网站阅读 ↗</a>';
  document.body.append(card);
  const title = card.querySelector('#verseTitle');
  const closeButton = card.querySelector('button');
  const body = card.querySelector('#verseBody');
  const version = card.querySelector('.verse-version');
  const source = card.querySelector('.verse-source');
  const chapters = card.querySelector('.verse-source-list');
  const offline = JSON.parse(document.querySelector('#verseData').textContent);
  let active;

  function close(restoreFocus = false) {
    if (!active) return;
    const anchor = active;
    active = undefined;
    anchor.setAttribute('aria-expanded', 'false');
    body.replaceChildren();
    card.hidden = true;
    if (restoreFocus) anchor.focus({preventScroll: true});
  }

  function position() {
    if (!active) return;
    const rect = active.getBoundingClientRect();
    const width = document.documentElement.clientWidth;
    const height = window.innerHeight;
    const cardWidth = Math.min(536, width - 20);
    const placeBelow = rect.top < height / 2;
    const gap = 8;
    const maxHeight = Math.min(580, placeBelow ? height - rect.bottom - 20 : rect.top - 20);
    card.style.width = cardWidth + 'px';
    card.style.left = Math.max(10, Math.min(rect.left, width - cardWidth - 10)) + 'px';
    card.style.maxHeight = Math.max(60, maxHeight) + 'px';
    card.style.top = placeBelow ? Math.max(10, rect.bottom + gap) + 'px' : 'auto';
    card.style.bottom = placeBelow ? 'auto' : Math.max(10, height - rect.top + gap) + 'px';
  }

  function fhlUrl(anchor, chapter) {
    const {fhlBook, chapter: firstChapter, endchapter, firstverse, lastverse} = anchor.dataset;
    const start = Number(firstChapter) === chapter && firstverse ? firstverse : '1';
    const end = Number(endchapter) === chapter && lastverse ? lastverse : '999';
    const params = new URLSearchParams({TABFLAG: '0', VERSION: 'rcuv', chap: chapter, chineses: fhlBook});
    if (firstverse) params.set('sec', start === end ? start : start + '-' + end);
    return 'https://bible.fhl.net/new/read.php?' + params.toString() + '#' + chapter + ':' + start;
  }

  function render(anchor, chapter) {
    body.replaceChildren();
    for (const button of chapters.children) button.setAttribute('aria-pressed', String(Number(button.dataset.chapter) === chapter));
    const {book, chapter: firstChapter, endchapter, firstverse, lastverse} = anchor.dataset;
    const sameChapter = firstChapter === endchapter;
    const lookup = [];
    if (sameChapter && firstverse && lastverse) {
      for (let verse = Number(firstverse); verse <= Number(lastverse); verse++) {
        lookup.push(offline[book + '.' + chapter + '.' + verse]);
      }
    }
    if (lookup.length && lookup.every(Boolean)) {
      version.textContent = '和合本修订版 2010 · 简体上帝版';
      source.href = anchor.href;
      const groups = new Set();
      for (const entry of lookup) {
        if (groups.has(entry.group)) continue;
        groups.add(entry.group);
        const row = document.createElement('p');
        const number = document.createElement('b');
        number.textContent = entry.label + ' ';
        row.append(number, document.createTextNode(entry.text));
        body.append(row);
      }
    } else {
      version.textContent = '和合本修订版 2010 · 繁体上帝版';
      source.href = fhlUrl(anchor, chapter);
      const frame = document.createElement('iframe');
      frame.title = '和合本修订版 2010 · 第' + chapter + '章';
      frame.referrerPolicy = 'strict-origin-when-cross-origin';
      frame.src = source.href;
      body.append(frame);
    }
    position();
  }

  document.addEventListener('click', event => {
    const anchor = event.target.closest('a.verse-ref');
    if (!anchor) {
      if (!card.contains(event.target)) close();
      return;
    }
    if (event.button || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    if (anchor === active) {
      close(true);
      return;
    }
    close();
    active = anchor;
    active.setAttribute('aria-expanded', 'true');
    title.textContent = anchor.textContent;
    chapters.replaceChildren();
    const start = Number(anchor.dataset.chapter);
    const end = Number(anchor.dataset.endchapter);
    for (let chapter = start; start < end && chapter <= end; chapter++) {
      const button = document.createElement('button');
      button.type = 'button';
      button.dataset.chapter = chapter;
      button.textContent = '第' + chapter + '章';
      button.addEventListener('click', () => render(anchor, chapter));
      chapters.append(button);
    }
    chapters.hidden = !chapters.childElementCount;
    card.hidden = false;
    render(anchor, start);
    if (!event.detail) title.focus({preventScroll: true});
  });
  closeButton.addEventListener('click', () => close(true));
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && active) close(true);
  });
  addEventListener('resize', () => close(), {passive: true});
  let frameRequest;
  addEventListener('scroll', () => {
    if (!active || frameRequest) return;
    frameRequest = requestAnimationFrame(() => {
      frameRequest = undefined;
      if (!active) return;
      const rect = active.getBoundingClientRect();
      if (rect.bottom <= 0 || rect.top >= innerHeight) close();
      else position();
    });
  }, {passive: true});
  addEventListener('pagehide', () => close());
})();
