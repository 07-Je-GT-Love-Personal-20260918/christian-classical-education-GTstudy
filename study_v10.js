;(() => {
  const icons = ['✦', '◈', '▤', '⚖', '✎', '↗'];

  function readNodes(map) {
    const section = map.closest('.section');
    const suitable = [...section.querySelectorAll('.body-content h3, .body-content h4')].filter(heading =>
      !heading.closest('.culture-card,.book-card,.study-memory,.study-verdicts,.culture-lens'));
    const broad = suitable.filter(heading => heading.matches('h3'));
    const headings = (broad.length >= 3 ? broad : suitable).slice(0, 6);
    const trimHeading = heading => (heading.querySelector('.heading-number')?.nextSibling?.textContent ?? heading.textContent).trim();
    const fallback = (section.querySelector('.lead')?.textContent ?? '').trim();
    return headings.length ? headings.map(heading => {
      let nearby = heading.nextElementSibling;
      if (nearby?.matches('.source-note,.study-sources')) nearby = nearby.nextElementSibling;
      const detail = nearby?.matches('p,blockquote') ? nearby.innerHTML : nearby?.querySelector('p')?.innerHTML;
      return {title: trimHeading(heading), detail, id: heading.id};
    }) : [{title: map.dataset.label, detail: fallback, id: section.id}];
  }

  function render(map, mode) {
    const canvas = map.querySelector('.study-canvas');
    const nodes = readNodes(map);
    const list = document.createElement(mode === 'table' ? 'dl' : mode === 'flow' ? 'ol' : 'ul');
    canvas.dataset.mode = mode;
    if (mode === 'tree') {
      const root = document.createElement('p');
      root.className = 'study-root';
      root.textContent = map.dataset.label;
      canvas.replaceChildren(root, list);
    } else canvas.replaceChildren(list);

    nodes.forEach((node, index) => {
      const item = document.createElement(mode === 'table' ? 'div' : 'li');
      const title = document.createElement(mode === 'table' ? 'dt' : 'div');
      const link = document.createElement('a');
      link.href = '#' + node.id;
      link.textContent = node.title;
      if (mode === 'tiles' || mode === 'flow' || mode === 'tree') {
        const icon = document.createElement('span');
        icon.setAttribute('aria-hidden', 'true');
        icon.className = 'study-icon';
        icon.textContent = mode === 'flow' ? String(index + 1) : icons[index];
        title.append(icon);
      }
      title.append(link);
      item.append(title);
      if (mode === 'table' || mode === 'recall') {
        const summary = document.createElement(mode === 'table' ? 'dd' : 'details');
        if (mode === 'recall') {
          const trigger = document.createElement('summary');
          trigger.textContent = '先复述，再核对';
          summary.append(trigger);
        }
        if (node.detail) {
          const paragraph = document.createElement('p');
          paragraph.innerHTML = node.detail;
          summary.append(paragraph);
        } else {
          const check = link.cloneNode(true);
          check.textContent = '回到本节核对 ↗';
          summary.append(check);
        }
        item.append(summary);
      }
      list.append(item);
    });
  }

  const startingMode = 'tiles';
  document.querySelectorAll('[data-study-memory]').forEach(map => {
    map.addEventListener('toggle', () => {
      if (map.open && !map.querySelector('.study-canvas').childElementCount) render(map, startingMode);
    });
    map.querySelector('.study-mode').addEventListener('click', event => {
      const choice = event.target.closest('[data-study-mode]');
      if (!choice || choice.getAttribute('aria-pressed') === 'true') return;
      for (const button of choice.parentElement.children) button.setAttribute('aria-pressed', String(button === choice));
      render(map, choice.dataset.studyMode);
    });
  });

  const atlas = document.querySelector('.atlas-geo');
  atlas.addEventListener('click', event => {
    const point = event.target.closest('[data-geo]');
    if (point) document.querySelector('[data-stop="' + point.dataset.geo + '"]').click();
  });
  const lens = document.querySelector('#historyLens');
  lens.querySelector('.study-mode').addEventListener('click', event => {
    const active = event.target.closest('[data-lens]');
    if (!active) return;
    const key = active.dataset.lens;
    lens.querySelectorAll('[data-lens]').forEach(button => button.setAttribute('aria-pressed', String(button === active)));
    lens.querySelectorAll('[data-lens-panel]').forEach(panel => panel.hidden = panel.dataset.lensPanel !== key);
  });

  const film = document.querySelector('.study-video');
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) film.pause();
  });
})();
