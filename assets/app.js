(function () {
  var S = window.SITE || {}, D = window.DOCS || [];
  var $ = function (id) { return document.getElementById(id); };
  var state = { q: '', group: 'all', facet: 'all', sort: (S.sort && S.sort[0] && S.sort[0].v) || 'id', shown: S.pageSize || 40 };
  var esc = function (s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  };

  // chips
  var groups = [{ v: 'all', l: '全部', c: D.length }].concat(S.groups || []);
  $('groups').innerHTML = groups.map(function (g) {
    return '<button class="chip" type="button" data-v="' + esc(g.v) + '" aria-pressed="' + (g.v === 'all') + '">' +
      esc(g.l) + '<i>' + g.c + '</i></button>';
  }).join('');
  $('groups').addEventListener('click', function (e) {
    var b = e.target.closest('.chip'); if (!b) return;
    state.group = b.dataset.v; state.shown = S.pageSize || 40;
    [].forEach.call($('groups').children, function (c) { c.setAttribute('aria-pressed', String(c === b)); });
    render();
  });

  // facet select + sort
  if (S.facet) {
    var fs = $('facet');
    fs.hidden = false;
    fs.innerHTML = '<option value="all">' + esc(S.facet.label) + '：全部</option>' +
      S.facet.options.map(function (o) { return '<option value="' + esc(o.v) + '">' + esc(o.v) + '（' + o.c + '）</option>'; }).join('');
    fs.addEventListener('change', function () { state.facet = fs.value; state.shown = S.pageSize || 40; render(); });
  }
  var so = $('sort');
  if (S.sort) {
    so.innerHTML = S.sort.map(function (o) { return '<option value="' + esc(o.v) + '">' + esc(o.l) + '</option>'; }).join('');
    so.addEventListener('change', function () { state.sort = so.value; render(); });
  }

  var q = $('q');
  q.placeholder = S.searchHint || '搜索';
  var timer = null;
  q.addEventListener('input', function () {
    clearTimeout(timer);
    timer = setTimeout(function () { state.q = q.value.trim().toLowerCase(); state.shown = S.pageSize || 40; render(); }, 120);
  });

  function match(d) {
    if (state.group !== 'all' && d.group !== state.group) return false;
    if (state.facet !== 'all' && d.facet !== state.facet) return false;
    if (!state.q) return true;
    return (d.hay || '').indexOf(state.q) > -1;
  }
  function cmp(a, b) {
    var k = state.sort, av, bv;
    if (k === 'id') { av = a.id; bv = b.id; return String(av).localeCompare(String(bv), 'zh-Hans-CN', { numeric: true }); }
    av = (a.sort && a.sort[k]) || ''; bv = (b.sort && b.sort[k]) || '';
    return String(av).localeCompare(String(bv), 'zh-Hans-CN');
  }

  function refHTML(r) {
    if (r.u) return '<a href="' + esc(r.u) + '" target="_blank" rel="noopener" title="' + esc(r.t || r.u) + '">[' + esc(r.n) + ']</a>';
    return '<span title="' + esc(r.t || '') + '">[' + esc(r.n) + ']</span>';
  }

  function card(d) {
    var badges = (d.badges || []).map(function (b) {
      return '<span class="badge ' + esc(b.tone || '') + '">' + esc(b.t) + '</span>';
    }).join('');
    var rows = (d.rows || []).filter(function (r) { return r.v; }).map(function (r) {
      return '<dt>' + esc(r.k) + '</dt><dd>' + esc(r.v) + '</dd>';
    }).join('');
    var refs = (d.refs || []).map(refHTML).join('');
    return '<article class="card" id="r-' + esc(d.id) + '">' +
      '<div class="card-top"><span class="num">' + esc(d.id) + '</span><div class="badges">' + badges + '</div></div>' +
      '<h2>' + esc(d.title) + '</h2>' +
      (d.sub ? '<p class="sub">' + esc(d.sub) + '</p>' : '') +
      (rows ? '<dl class="rows">' + rows + '</dl>' : '') +
      (d.body ? '<details><summary>展开全文</summary><div class="body">' + d.body + '</div></details>' : '') +
      '<div class="foot">' + (refs ? '<div class="refs">' + refs + '</div>' : '<span></span>') +
      '<button class="cite" type="button" data-id="' + esc(d.id) + '">复制引用</button></div>' +
      '</article>';
  }

  function render() {
    var list = D.filter(match).sort(cmp);
    $('count').textContent = '共 ' + list.length + ' 条' + (S.countSuffix || '') +
      (state.q ? '，匹配「' + state.q + '」' : '') + ' · 核验日 ' + (S.updated || '');
    var slice = list.slice(0, state.shown);
    $('list').innerHTML = slice.length ? slice.map(card).join('') :
      '<p class="empty">没有匹配项。试试清空搜索，或切换分类。</p>';
    $('more').hidden = list.length <= state.shown;
    $('more').textContent = '显示更多（还有 ' + Math.max(0, list.length - state.shown) + ' 条）';
    document.body.dataset.count = list.length;
  }

  $('more').addEventListener('click', function () { state.shown += S.pageSize || 40; render(); });

  $('list').addEventListener('click', function (e) {
    var b = e.target.closest('.cite'); if (!b) return;
    var d = D.filter(function (x) { return x.id === b.dataset.id; })[0]; if (!d) return;
    var url = location.origin && location.origin !== 'null' ? location.origin + location.pathname : location.pathname;
    var text = '《' + S.title + '》#' + d.id + ' ' + d.title + ' · 核验 ' + (S.updated || '') + ' · ' + url + '#r-' + d.id;
    var done = function () { b.textContent = '已复制'; setTimeout(function () { b.textContent = '复制引用'; }, 1400); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, done);
    else { var t = document.createElement('textarea'); t.value = text; document.body.appendChild(t); t.select(); document.execCommand('copy'); t.remove(); done(); }
  });

  // deep link
  function openHash() {
    var m = (location.hash || '').match(/^#r-(.+)$/);
    if (!m) return;
    var d = D.filter(function (x) { return x.id === m[1]; })[0];
    if (!d) return;
    var go = function () {
      var el = document.getElementById('r-' + d.id); if (!el) return;
      el.scrollIntoView({ block: 'center' });
    };
    // make sure the item is rendered: reset filters progressively
    var tries = 0;
    (function attempt() {
      render();
      if (document.getElementById('r-' + d.id)) { go(); return; }
      if (tries++ > 6) return;
      state.group = 'all'; state.facet = 'all'; state.q = ''; q.value = '';
      [].forEach.call($('groups').children, function (c) { c.setAttribute('aria-pressed', String(c.dataset.v === 'all')); });
      if ($('facet')) $('facet').value = 'all';
      state.shown = D.length;
      setTimeout(attempt, 0);
    })();
  }
  window.addEventListener('hashchange', openHash);
  render();
  openHash();
})();
