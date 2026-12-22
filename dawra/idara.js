(function () {
  var D = window.DR, k = document.getElementById('ak'), b = document.getElementById('ab'), out = document.getElementById('ar');
  var hk = decodeURIComponent(location.hash.slice(1)).trim();
  if (hk) D.ls('dr_admin', hk);
  k.value = hk || D.ls('dr_admin') || '';
  function td(t, w) { return '<td style="padding:6px;border-bottom:1px solid #eee;' + (w ? 'font-weight:700' : '') + '">' + t + '</td>'; }
  b.onclick = function () {
    var key = k.value.trim(); if (!key) return;
    out.innerHTML = '<p>جاري التحميل...</p>';
    D.call({ action: 'results', key: key }, function (d) {
      if (!d.ok) { out.innerHTML = '<p style="color:#b33">المفتاح غلط أو في مشكلة اتصال.</p>'; return; }
      D.ls('dr_admin', key);
      var rows = d.rows || [], codes = (d.codes || []).filter(function (c) { return c[1]; });
      var tests = Object.keys(D.NAMES), st = {};
      rows.forEach(function (r) { var c = r[1], t = r[3]; st[c] = st[c] || {}; if (!st[c][t] || r[4] > st[c][t].s) st[c][t] = { s: r[4], n: r[5] }; });
      var used = tests.filter(function (t) { return rows.some(function (r) { return r[3] === t; }); });
      var h = '<p>الطلاب اللي دخلوا: <b>' + codes.length + '</b> · عدد المحاولات: <b>' + rows.length + '</b></p>';
      h += '<table style="border-collapse:collapse;font-size:14px;min-width:100%"><tr>' + td('الطالب', 1) + td('الكود', 1) + used.map(function (t) { return td(D.NAMES[t], 1); }).join('') + '</tr>';
      codes.forEach(function (c) {
        var s = st[c[0]] || {};
        h += '<tr>' + td(D.esc(c[1])) + td(c[0]) + used.map(function (t) { return td(s[t] ? s[t].s + '/' + s[t].n : '–'); }).join('') + '</tr>';
      });
      h += '<tr>' + td('المتوسط', 1) + td('') + used.map(function (t) {
        var v = rows.filter(function (r) { return r[3] === t; }); var a = 0; v.forEach(function (r) { a += r[5] ? r[4] / r[5] : 0; });
        return td(v.length ? Math.round(a * 100 / v.length) + '%' : '–', 1);
      }).join('') + '</tr></table>';
      out.innerHTML = h;
    });
  };
  if (k.value) b.click();
})();
