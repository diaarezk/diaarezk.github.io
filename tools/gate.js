(function () {
  var API = 'https://script.google.com/macros/s/AKfycbwifTUiV2dNagkG3do0M81uVUq5ICL04gnY59Vf8lePmbPH7yiT0wzLukbuF7pbyu6N_Q/exec';
  var NAMES = { qabli: 'الاختبار القبلي', baadi: 'الاختبار البعدي' };
  for (var i = 1; i <= 8; i++) NAMES['w' + i] = 'واجب الحصة ' + i;
  for (var j = 1; j <= 7; j++) NAMES['k' + j] = 'الختامي ' + j;
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (x) { return null; } }
  var n = 0;
  function call(params, cb) {
    var name = '__dr' + (++n) + Date.now(), s = document.createElement('script'), done = false;
    window[name] = function (d) { done = true; cb(d); delete window[name]; s.remove(); };
    var q = Object.keys(params).map(function (k) { return k + '=' + encodeURIComponent(params[k]); }).join('&');
    s.src = API + '?' + q + '&callback=' + name;
    s.onerror = function () { if (!done) cb({ ok: false, err: 'net' }); };
    document.body.appendChild(s);
    setTimeout(function () { if (!done) cb({ ok: false, err: 'net' }); }, 30000);
  }
  function esc(t) { return String(t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  window.DR = { call: call, ls: ls, esc: esc, NAMES: NAMES };
  var code = ls('dr_code'), nm = ls('dr_name');
  var path = location.pathname.replace(/\/index\.html$/, '/');
  var m = path.match(/\/dawra\/(qabli|baadi|khitami-(\d)|(\d))\.html$/);
  if (m) {
    var key = m[2] ? 'k' + m[2] : m[3] ? 'w' + m[3] : m[1];
    if (!code) { location.href = '/dawra/?next=' + encodeURIComponent(path); return; }
    var inp = document.getElementById('nm');
    if (inp) { inp.value = nm || ''; inp.style.display = 'none'; }
    var go = document.getElementById('go');
    var confirmed = false;
    document.addEventListener('change', function (ev) { var q = ev.target.closest && ev.target.closest('.q'); if (q) q.style.outline = ''; });
    document.addEventListener('click', function (ev) {
      if (!go || ev.target !== go || confirmed || go.dataset.sent) return;
      var boxes = document.querySelectorAll('.q'), miss = [];
      for (var i = 0; i < boxes.length; i++) { if (!document.querySelector('input[name=q' + i + ']:checked')) { miss.push(boxes[i]); boxes[i].style.outline = '3px solid #b33'; } }
      if (!miss.length) return;
      ev.stopPropagation(); ev.preventDefault(); confirmed = true;
      var w = document.getElementById('miss');
      if (!w) { w = document.createElement('p'); w.id = 'miss'; w.style.cssText = 'color:#b33;font-weight:700;text-align:center'; go.parentNode.insertBefore(w, go); }
      w.textContent = 'فاضل ' + miss.length + ' سؤال ما حلّيتهمش (عليهم إطار أحمر). كمّلهم، ولو عايز تسلّم كده برضه اضغط «تسليم» تاني.';
      miss[0].scrollIntoView({ behavior: 'smooth', block: 'center' });
    }, true);
    if (go) go.addEventListener('click', function () {
      if (go.dataset.sent) return;
      var boxes = document.querySelectorAll('.q'), ans = [], s = 0;
      var res = document.getElementById('res').textContent.match(/(\d+) من (\d+)/);
      for (var i = 0; i < boxes.length; i++) { var c = document.querySelector('input[name=q' + i + ']:checked'); ans.push(c ? c.value : '-'); }
      if (res) s = +res[1];
      go.dataset.sent = 1; go.disabled = true; go.textContent = 'جاري حفظ نتيجتك...';
      call({ action: 'submit', code: code, test: key, score: s, total: boxes.length, ans: ans.join('') }, function (d) {
        go.textContent = d.ok ? 'اتحفظت نتيجتك عند أ. ضياء ✓' : 'ما اتحفظتش النتيجة، صوّرها وابعتها واتساب';
      });
    });
    return;
  }
  if (!/\/dawra\/$/.test(path)) return;
  var box = document.getElementById('gate'), main = document.getElementById('portal');
  function showLogin(msg) {
    main.style.display = 'none'; box.style.display = 'block';
    box.innerHTML = '<h2>ادخل صفحة الدورة</h2><p style="margin:0 0 8px">اكتب اسمك والكود اللي وصلك من أ. ضياء على الواتساب بعد الحجز.</p>' +
      '<input id="gn" placeholder="اسمك" value="' + esc(nm || '') + '" style="font:inherit;width:100%;padding:11px;border:1px solid #ccd;border-radius:10px;margin:4px 0">' +
      '<input id="gc" placeholder="الكود (مثال: DR-AB12C)" dir="ltr" style="font:inherit;width:100%;padding:11px;border:1px solid #ccd;border-radius:10px;margin:4px 0;text-transform:uppercase">' +
      '<button class="btn" id="gb" style="width:100%;margin-top:8px">دخول</button><p id="ge" style="color:#b33;margin:8px 0 0">' + (msg || '') + '</p>' +
      '<p style="margin:10px 0 0;font-size:15px">ما معاكش كود؟ <a href="/dawra-lafzi/">احجز مكانك في الدورة</a></p>';
    document.getElementById('gb').onclick = function () {
      var a = document.getElementById('gn').value.trim(), b = document.getElementById('gc').value.trim().toUpperCase();
      if (!a || !b) { document.getElementById('ge').textContent = 'اكتب اسمك والكود'; return; }
      this.disabled = true; this.textContent = 'جاري الدخول...';
      login(b, a);
    };
  }
  function login(c, a) {
    call({ action: 'login', code: c, name: a || '' }, function (d) {
      if (!d.ok) { ls('dr_code', null); showLogin(d.err === 'code' ? 'الكود ده مش صحيح. راجعه أو كلم أ. ضياء.' : 'في مشكلة في الاتصال، جرّب تاني.'); return; }
      ls('dr_code', c); ls('dr_name', d.name || a); code = c;
      var nx = new URLSearchParams(location.search).get('next');
      if (nx && /^\/dawra\/[\w-]+\.html$/.test(nx)) { location.href = nx; return; }
      render(d);
    });
  }
  function render(d) {
    box.style.display = 'none'; main.style.display = 'block';
    document.getElementById('hi').innerHTML = 'أهلًا <b>' + esc(d.name) + '</b> · <a href="#" id="out" style="font-size:14px">خروج</a>';
    document.getElementById('out').onclick = function (ev) { ev.preventDefault(); ls('dr_code', null); location.reload(); };
    var r = d.results || [], best = {};
    r.forEach(function (x) { if (!best[x.test] || x.s > best[x.test].s) best[x.test] = x; });
    var keys = Object.keys(best);
    document.getElementById('myres').innerHTML = keys.length ? '<table style="width:100%;border-collapse:collapse;font-size:15px">' + keys.map(function (k) { var x = best[k]; return '<tr><td style="padding:6px;border-bottom:1px solid #eee">' + esc(NAMES[k] || k) + '</td><td style="padding:6px;border-bottom:1px solid #eee;font-weight:700">' + x.s + ' من ' + x.n + '</td></tr>'; }).join('') + '</table>' : '<p class="g" style="margin:0">لسه ما حليتش اختبارات. ابدأ بالاختبار القبلي.</p>';
    keys.forEach(function (k) { var b = document.querySelector('[data-k="' + k + '"]'); if (b) b.insertAdjacentHTML('afterend', '<span class="g" style="font-size:14px"> ✓ ' + best[k].s + '/' + best[k].n + '</span>'); });
    var f = d.files || [];
    document.getElementById('files').innerHTML = f.length ? f.map(function (x) { return '<button class="btn fl" data-id="' + esc(x.id) + '" data-n="' + esc(x.name) + '" style="margin:4px 0 4px 6px">⬇ ' + esc(x.name) + '</button>'; }).join('') : '<p class="g">الملفات هتظهر هنا قريب.</p>';
    document.querySelectorAll('.fl').forEach(function (b) {
      b.onclick = function () {
        var t = b.textContent; b.disabled = true; b.textContent = 'جاري التحميل...';
        call({ action: 'file', code: code, id: b.dataset.id }, function (x) {
          b.disabled = false; b.textContent = t;
          if (!x.ok) { alert('ما قدرناش ننزّل الملف، جرّب تاني'); return; }
          var bin = atob(x.data), u = new Uint8Array(bin.length);
          for (var i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
          var url = URL.createObjectURL(new Blob([u], { type: 'application/pdf' })), a = document.createElement('a');
          a.href = url; a.download = b.dataset.n + '.pdf'; document.body.appendChild(a); a.click(); a.remove();
        });
      };
    });
    var now = new Date();
    document.querySelectorAll('[data-live]').forEach(function (el) {
      var st = new Date(el.dataset.live), en = new Date(st.getTime() + 90 * 60000), op = new Date(st.getTime() - 60 * 60000);
      if (d.zoom && now >= op && now <= en) el.innerHTML = '<a class="btn" style="background:#2d8cff" target="_blank" rel="noopener" href="' + esc(d.zoom) + '">ادخل الحصة الآن (Zoom)</a>';
    });
  }
  if (code) { main.style.display = 'none'; box.style.display = 'block'; box.innerHTML = '<p>جاري التحميل...</p>'; login(code, nm); } else showLogin();
})();
