/* Featured Winery 2027 status strip (Appellation Healdsburg).
   Reads the attached dataset "Featured Winery 2027 · team status (Healdsburg)"
   (alias fwstatus, owned by Tess Housholder, kept in sync with Tess HQ) and adds a
   "Where it's at" block to each 2027 month card on healdsburg/schedule/.
   Read-only. If the data can't load, the cards stay exactly as Jules built them. */
(function () {
  var MONTHS = ['january','february','march','april','may','june','july','august','september','october','november','december'];
  var URL = '/winery-of-the-month/_ds/fwstatus/rows?limit=100';

  var LABELS = {
    confirm: { confirmed: ['Confirmed', 'ok'], interested: ['Interested', 'wait'], sent: ['Invite sent, no reply', 'wait'], not_sent: ['Not invited yet', 'todo'], declined: ['Declined', 'bad'] },
    marketing: { received: ['Received', 'ok'], partial: ['Partly in', 'wait'], not_started: ['Not in yet', 'todo'] },
    dinner: { locked: ['Locked', 'ok'], menu: ['Menu set', 'ok'], live: ['On sale', 'ok'], done: ['Done', 'ok'], proposed: ['Date proposed', 'wait'], tbd: ['TBD', 'todo'] },
    pick: { set: ['Set', 'ok'], todo: ['TBC', 'todo'] }
  };

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function md(d) { // 'YYYY-MM-DD' -> 'M/D'
    if (!d) return '';
    var p = String(d).slice(0, 10).split('-');
    return (+p[1]) + '/' + (+p[2]);
  }
  function wd(d) {
    if (!d) return '';
    var p = String(d).slice(0, 10).split('-');
    var dt = new Date(+p[0], +p[1] - 1, +p[2]);
    return ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][dt.getDay()] + ' ' + md(d);
  }
  function chip(title, map, val, extra) {
    var l = map[val] || [val ? String(val).replace(/_/g, ' ') : 'TBC', 'todo'];
    return '<span class="fws-chip fws-' + l[1] + '"><b>' + esc(title) + '</b> ' + esc(l[0]) + (extra ? ' &middot; ' + esc(extra) : '') + '</span>';
  }
  function row(k, v) {
    return v ? '<div class="fws-row"><span class="fws-k">' + esc(k) + '</span><span>' + esc(v) + '</span></div>' : '';
  }

  function css() {
    if (document.getElementById('fws-css')) return;
    var s = document.createElement('style');
    s.id = 'fws-css';
    s.textContent =
      '.fws{margin-top:18px;padding:14px 16px;border-radius:8px;background:var(--green-tint,#EEF0E7);border:1px solid var(--border,#E4DCCB)}' +
      '.fws-head{display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap;margin-bottom:10px}' +
      '.fws-title{font-family:Arial,Helvetica,sans-serif;font-size:11px;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:var(--green,#5C6B41)}' +
      '.fws-upd{font-family:Arial,Helvetica,sans-serif;font-size:12px;color:var(--muted,#A69C86)}' +
      '.fws-chips{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}' +
      '.fws-chip{font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.3;padding:5px 9px;border-radius:999px;background:#fff;border:1px solid var(--border,#E4DCCB);color:var(--body,#3D3A34)}' +
      '.fws-chip b{font-weight:700;margin-right:2px}' +
      '.fws-ok{border-color:rgba(92,107,65,.45);color:var(--green-dark,#3F4A2D)}' +
      '.fws-wait{border-color:rgba(181,117,74,.5);color:#8a5530}' +
      '.fws-todo{color:#7a7366}' +
      '.fws-bad{border-color:#b04a3a;color:#b04a3a}' +
      '.fws-where{font-size:15px;line-height:1.5;color:var(--body,#3D3A34);margin:0 0 6px}' +
      '.fws details{margin-top:6px}' +
      '.fws summary{cursor:pointer;font-family:Arial,Helvetica,sans-serif;font-size:13px;color:var(--green,#5C6B41);min-height:32px;display:flex;align-items:center}' +
      '.fws-row{display:grid;grid-template-columns:140px 1fr;gap:10px;font-size:14px;line-height:1.45;padding:5px 0;border-top:1px solid var(--rule,#EFE9DC)}' +
      '.fws-k{font-family:Arial,Helvetica,sans-serif;font-size:12px;color:var(--muted,#A69C86);text-transform:uppercase;letter-spacing:.5px;padding-top:2px}' +
      '.fws-dinners-note{text-align:center;font-size:14px;line-height:1.5;color:var(--muted,#A69C86);max-width:640px;margin:-6px auto 18px}' +
      '.dinner-card .q-note{font-size:14px;line-height:1.45;color:var(--body,#3D3A34);margin-top:8px}' +
      '@media (max-width:600px){.fws-row{grid-template-columns:1fr;gap:2px}}';
    document.head.appendChild(s);
  }

  function render(d) {
    if (!d || !d.month) return;
    var m = +String(d.month).slice(5, 7);
    var card = document.getElementById(String(d.month).slice(0, 4) + '-' + MONTHS[m - 1]);
    if (!card) return;
    var body = card.querySelector('.card-body') || card;
    var old = body.querySelector('.fws');
    if (old) old.remove();

    var box = document.createElement('div');
    box.className = 'fws';
    box.innerHTML =
      '<div class="fws-head"><span class="fws-title">Featured Winery status</span>' +
      (d.updated ? '<span class="fws-upd">Updated ' + esc(md(d.updated)) + '</span>' : '') + '</div>' +
      '<div class="fws-chips">' +
        chip('Winery', LABELS.confirm, d.confirm, d.confirm === 'confirmed' && d.confirm_on ? md(d.confirm_on) : '') +
        chip('Questionnaire', LABELS.marketing, d.marketing) +
        chip('Dinner', LABELS.dinner, d.dinner_status, wd(d.dinner_date)) +
        chip('Welcome pour', LABELS.pick, d.welcome_status) +
        chip('By the glass', LABELS.pick, d.btg_status) +
      '</div>' +
      (d.where_at ? '<p class="fws-where">' + esc(d.where_at) + '</p>' : '') +
      '<details><summary>Wines, dates and marketing</summary>' +
        row('Welcome pour', (d.welcome_wine || 'TBC') + (d.welcome_by ? ' (drop-off by ' + md(d.welcome_by) + ')' : '')) +
        row('By the glass', d.btg_wine || 'TBC') +
        row('Wine dinner', d.dinner_note || (d.dinner_date ? wd(d.dinner_date) : 'TBC')) +
        row('Yappy Hour', d.yappy ? wd(d.yappy) : '') +
        row('Friday Pours', d.pour_dates) +
        row('Marketing', d.marketing_note) +
      '</details>';

    var anchor = body.querySelector('.sub-programs');
    if (anchor && anchor.nextSibling) body.insertBefore(box, anchor.nextSibling);
    else body.appendChild(box);
  }

  /* "2027 Wine Dinners · Confirmed": only dinners whose date is locked (or later). */
  var LOCKED = { locked: 1, menu: 1, live: 1, done: 1 };
  var MONTH_NAMES = ['January','February','March','April','May','June','July','August','September','October','November','December'];
  var DAY_NAMES = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
  function longDate(d) {
    var p = String(d).slice(0, 10).split('-');
    var dt = new Date(+p[0], +p[1] - 1, +p[2]);
    return DAY_NAMES[dt.getDay()] + ', ' + MONTH_NAMES[dt.getMonth()] + ' ' + dt.getDate();
  }
  function renderDinners(rows) {
    var grid = document.getElementById('fws-dinners');
    if (!grid) return;
    var list = rows.filter(function (d) { return d && LOCKED[d.dinner_status] && d.dinner_date; })
      .sort(function (a, b) { return String(a.dinner_date) < String(b.dinner_date) ? -1 : 1; });
    if (!list.length) { grid.innerHTML = '<div class="dinner-card"><div class="q-winery tbd-name">No dates locked yet</div></div>'; return; }
    grid.innerHTML = list.map(function (d) {
      var m = +String(d.month || d.dinner_date).slice(5, 7);
      var card = document.getElementById(String(d.month || d.dinner_date).slice(0, 4) + '-' + MONTHS[m - 1]);
      var nameEl = card && card.querySelector('.featured-name');
      var name = nameEl ? nameEl.textContent.trim() : d.winery;
      var room = /Atelier/i.test(d.dinner_note || '') ? ' \u00b7 Atelier' : '';
      return '<div class="dinner-card">' +
        '<div class="q-label">' + esc(MONTH_NAMES[m - 1] + ' ' + String(d.month || d.dinner_date).slice(0, 4)) + '</div>' +
        '<div class="q-winery">' + esc(name) + '</div>' +
        '<span class="q-status confirmed">' + esc(longDate(d.dinner_date) + room) + '</span>' +
      '</div>';
    }).join('');
  }

  async function load() {
    try {
      var r = await fetch(URL, { cache: 'no-store', credentials: 'same-origin' });
      if (!r.ok) { console.warn('fw-status: rows', r.status); return; }
      var j = await r.json();
      css();
      var rows = (j.rows || []).map(function (x) { return x.data || x; });
      rows.forEach(render);
      renderDinners(rows);
    } catch (e) {
      console.warn('fw-status: could not load featured winery status', e);
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', load);
  else load();
})();
