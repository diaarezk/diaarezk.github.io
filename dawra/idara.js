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

(function () {
  var D = window.DR, o = document.getElementById('tr'), k = D && D.ls('dr_admin');
  if (!o) return; if (!k) { o.textContent = 'اكتب مفتاح الإدارة تحت وهيظهروا.'; return; }
  D.call({ action: 'trials', key: k }, function (d) {
    if (!d.ok) { o.textContent = 'مفيش بيانات أو المفتاح غلط.'; return; }
    var h = '<p>عدد المسجلين: <b>' + d.rows.length + '</b></p><table style="border-collapse:collapse;font-size:14px;min-width:100%"><tr><td><b>الاسم</b></td><td><b>الواتساب</b></td><td><b>المرحلة</b></td></tr>';
    d.rows.forEach(function (r) { var w = String(r[2]).replace(/^0/, '966'); h += '<tr><td style="padding:6px;border-bottom:1px solid #eee">' + D.esc(r[1]) + '</td><td style="padding:6px;border-bottom:1px solid #eee"><a href="https://wa.me/' + D.esc(w) + '">' + D.esc(r[2]) + '</a></td><td style="padding:6px;border-bottom:1px solid #eee">' + D.esc(r[3]) + '</td></tr>'; });
    o.innerHTML = h + '</table>';
  });
})();

(function () { var L = [['qabli', 'القبلي'], ['baadi', 'البعدي']]; for (var i = 1; i <= 8; i++) L.push([i, 'واجب ' + i]); for (var j = 1; j <= 7; j++) L.push(['khitami-' + j, 'ختامي ' + j]); var h = '<div class="c"><h2>اختباراتي – تفتح لك في أي وقت</h2><p style="margin:0 0 8px">بتفتح من غير كود على الجهاز اللي كتبت فيه مفتاح الإدارة. ولطالب خصوصي: ابعتله رابط الاختبار مع كوده.</p>' + L.map(function (x) { return '<a class="btn" style="margin:4px" href="/dawra/' + x[0] + '.html">' + x[1] + '</a>'; }).join('') + '</div>'; var c = document.querySelector('.c'); if (c) c.insertAdjacentHTML('beforebegin', h); })();
