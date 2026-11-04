/* SemiAnalysis Study Guide — event delegation for reliable mobile taps.
   IMPORTANT: do not switch to inline onclick attributes. iOS Safari has a
   long-running quirk where onclick on non-button elements (divs, headers)
   fires inconsistently. Document-level delegation works reliably across all
   browsers. */

function toggle(id, force) {
  const el = document.getElementById(id);
  if (!el) return;
  const tap = el.previousElementSibling && el.previousElementSibling.classList.contains('card-tap')
    ? el.previousElementSibling : null;
  const isOpen = !el.classList.contains('collapsed');
  if (force === 'open' || (force === undefined && !isOpen)) {
    el.classList.remove('collapsed');
    if (tap) tap.classList.add('open');
  } else if (force === 'close' || (force === undefined && isOpen)) {
    el.classList.add('collapsed');
    if (tap) tap.classList.remove('open');
  }
}

function toggleTier3(btn) {
  const id = btn.getAttribute('data-tier3');
  const el = document.getElementById(id);
  if (!el) return;
  const isOpen = !el.classList.contains('collapsed');
  if (isOpen) {
    el.classList.add('collapsed');
    btn.classList.remove('open');
    btn.querySelector('span:last-child').textContent = 'Show original SemiAnalysis text';
  } else {
    el.classList.remove('collapsed');
    btn.classList.add('open');
    btn.querySelector('span:last-child').textContent = 'Hide original text';
  }
}

function expandAll() {
  document.querySelectorAll('.tier2').forEach(t => t.classList.remove('collapsed'));
  document.querySelectorAll('.card-tap').forEach(h => h.classList.add('open'));
}
function collapseAll() {
  document.querySelectorAll('.tier2').forEach(t => t.classList.add('collapsed'));
  document.querySelectorAll('.tier3').forEach(t => t.classList.add('collapsed'));
  document.querySelectorAll('.card-tap').forEach(h => h.classList.remove('open'));
  document.querySelectorAll('.tier3-btn').forEach(b => {
    b.classList.remove('open');
    const lbl = b.querySelector('span:last-child');
    if (lbl) lbl.textContent = 'Show original SemiAnalysis text';
  });
}

// Single global click delegate — reliable on iOS Safari.
document.addEventListener('click', (e) => {
  // Glossary term tapped on mobile — toggle the definition popover
  const gloss = e.target.closest('.gloss');
  if (gloss) {
    const wasOpen = gloss.classList.contains('show-def');
    document.querySelectorAll('.gloss.show-def').forEach(g => g.classList.remove('show-def'));
    if (!wasOpen) gloss.classList.add('show-def');
    e.stopPropagation();
    return;
  }
  // Tap anywhere else dismisses open glossary
  if (!e.target.closest('.gloss')) {
    document.querySelectorAll('.gloss.show-def').forEach(g => g.classList.remove('show-def'));
  }
  // Tier-3 button (check BEFORE card-tap because tier3 button is inside tier2 which is inside card)
  const t3btn = e.target.closest('.tier3-btn');
  if (t3btn) {
    e.stopPropagation();
    toggleTier3(t3btn);
    return;
  }
  // Card tap → expand/collapse Tier-2
  const tap = e.target.closest('.card-tap');
  if (tap) {
    const targetId = tap.getAttribute('data-toggle');
    if (targetId) toggle(targetId);
  }
});

// Keyboard accessibility — Enter/Space on focused .card-tap toggles
document.addEventListener('keydown', (e) => {
  if ((e.key === 'Enter' || e.key === ' ') && e.target.classList && e.target.classList.contains('card-tap')) {
    e.preventDefault();
    const id = e.target.getAttribute('data-toggle');
    if (id) toggle(id);
  }
});

// Sidebar nav: highlight active section as user scrolls
function updateActive() {
  const cards = document.querySelectorAll('section.card');
  let bestId = null, bestTop = -Infinity;
  cards.forEach(c => {
    const r = c.getBoundingClientRect();
    if (r.top <= 120 && r.top > bestTop) { bestTop = r.top; bestId = c.id; }
  });
  document.querySelectorAll('.nav-item').forEach(a => a.classList.remove('active'));
  if (bestId) {
    const link = document.querySelector(`.nav-item[href="#${bestId}"]`);
    if (link) link.classList.add('active');
  }
}
window.addEventListener('scroll', updateActive, { passive: true });
window.addEventListener('load', updateActive);

// Search
function clearHighlights() {
  document.querySelectorAll('mark.search-hit').forEach(m => {
    const p = m.parentNode;
    p.replaceChild(document.createTextNode(m.textContent), m);
    p.normalize();
  });
}
function highlight(node, term) {
  const rx = new RegExp(term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi');
  const walker = document.createTreeWalker(node, NodeFilter.SHOW_TEXT, {
    acceptNode: (n) => {
      if (!n.nodeValue || !n.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
      if (n.parentElement.closest('mark, script, style, .search-input, .nav-item')) return NodeFilter.FILTER_REJECT;
      return rx.test(n.nodeValue) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT;
    }
  });
  const matches = [];
  let n;
  while (n = walker.nextNode()) matches.push(n);
  matches.forEach(n => {
    const frag = document.createDocumentFragment();
    const parts = n.nodeValue.split(rx);
    const found = n.nodeValue.match(rx);
    parts.forEach((part, i) => {
      frag.appendChild(document.createTextNode(part));
      if (i < parts.length - 1 && found) {
        const mark = document.createElement('mark');
        mark.className = 'search-hit';
        mark.textContent = found[i];
        frag.appendChild(mark);
      }
    });
    n.parentNode.replaceChild(frag, n);
  });
}

let searchTimer = null;
function doSearch(e) {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(() => {
    const term = e.target.value.trim();
    clearHighlights();
    if (!term) return;
    document.querySelectorAll('section.card').forEach(card => {
      const text = card.textContent.toLowerCase();
      if (text.includes(term.toLowerCase())) {
        card.style.display = '';
        const t2 = card.querySelector(':scope > .tier2');
        if (t2) {
          t2.classList.remove('collapsed');
          const tap = card.querySelector('.card-tap');
          if (tap) tap.classList.add('open');
        }
      }
    });
    highlight(document.querySelector('.main'), term);
    const first = document.querySelector('mark.search-hit');
    if (first) first.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }, 200);
}

// Init: collapse all tier2 by default for tier-1-only skim mode
window.addEventListener('DOMContentLoaded', () => {
  collapseAll();
});
