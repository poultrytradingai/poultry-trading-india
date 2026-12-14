(function () {
  var form = document.getElementById('mainForm');
  if (!form) return;
  var msg = document.getElementById('msg');
  function T(k, f) { var e = document.querySelector('#pt-fm [data-k="' + k + '"]'); return (e && e.textContent) || f; }
  var btn = document.getElementById('submitBtn');

  // Dependent category -> sub-category (directory form only).
  // Category is a <select id="category"> or a set of radio chips name="category".
  var cat = document.getElementById('category');
  var sub = document.getElementById('subCategory');
  var radios = form.querySelectorAll('input[type=radio][name=category]');
  var trainerBox = document.getElementById('trainerBox');
  var isTrainer = function (v) { return /^trainer/i.test(v || ''); };
  function catValue() {
    if (cat) return cat.value;
    var r = form.querySelector('input[type=radio][name=category]:checked');
    return r ? r.value : '';
  }
  function fillSub() {
    var v = catValue(), list = (window.CATS && window.CATS[v]) || [];
    var pick = sub.querySelector('option[value=""]');
    var sel = document.querySelector('#country option[value=""]');
    if (pick && !fillSub.hint) fillSub.hint = pick.outerHTML;
    var first = !v && fillSub.hint ? fillSub.hint : '<option value="">' + (sel ? sel.textContent : 'Select') + '</option>';
    var lab = {};
    Array.prototype.forEach.call((document.getElementById('subtx') || { content: document.createDocumentFragment() }).content.querySelectorAll('i'), function (i) { lab[i.getAttribute('data-v')] = i.textContent; });
    var e = function (t) { return String(t).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;'); };
    sub.innerHTML = first + list.map(function (s) { return '<option value="' + e(s) + '">' + e(lab[s] || s) + '</option>'; }).join('');
    if (trainerBox) trainerBox.hidden = !isTrainer(v);
  }
  if (sub && window.CATS) {
    if (cat) { sub.innerHTML = '<option value="">Select category first</option>'; cat.addEventListener('change', fillSub); }
    if (radios.length) {
      Array.prototype.forEach.call(radios, function (r) { r.addEventListener('change', function () { document.getElementById('catChips').classList.remove('bad'); fillSub(); }); });
      var want = new URLSearchParams(location.search).get('type');
      if (want) Array.prototype.forEach.call(radios, function (r) { if (r.value.toLowerCase().indexOf(want.toLowerCase()) === 0) { r.checked = true; fillSub(); } });
    }
  }

  function setMsg(text, isErr) {
    msg.textContent = text;
    msg.className = 'msg' + (isErr ? ' err' : '');
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    setMsg('', false);

    var bad = null;
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.name || !el.required) return;
      if (el.type === 'radio') {
        var picked = !!form.querySelector('input[type=radio][name="' + el.name + '"]:checked');
        var box = el.closest('.chips'); if (box) box.classList.toggle('bad', !picked);
        if (!picked && !bad) bad = el;
        return;
      }
      var ok = el.value && el.value.trim() && (el.type !== 'email' || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim()));
      el.classList.toggle('bad', !ok);
      if (!ok && !bad) bad = el;
    });
    if (bad) { bad.focus(); setMsg(T('fill', 'Please fill the highlighted fields.'), true); return; }

    var data = {};
    new FormData(form).forEach(function (v, k) { data[k] = typeof v === 'string' ? v.trim() : v; });
    data.form = form.getAttribute('data-form');
    // Trainer details ride in existing columns so the listings sheet needs no new ones.
    if (data.form === 'directory') {
      if (isTrainer(data.category)) {
        var t = ['Mode: ' + (data.trainerMode || ''), data.trainerLanguage ? 'Language: ' + data.trainerLanguage : '', data.courseLink ? 'Course link: ' + data.courseLink : ''].filter(Boolean).join(' | ');
        data.productsServices = t + (data.productsServices ? ' || ' + data.productsServices : '');
        if (!data.website && data.courseLink) data.website = data.courseLink;
      }
      delete data.trainerMode; delete data.trainerLanguage; delete data.courseLink;
    }

    btn.disabled = true;
    var label = btn.textContent;
    btn.textContent = T('sending', 'Sending...');

    fetch('/api/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    }).then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (res) {
        if (res.ok) {
          form.hidden = true;
          document.getElementById('success').hidden = false;
          window.scrollTo({ top: 0, behavior: 'smooth' });
          window.dataLayer = window.dataLayer || [];
          window.dataLayer.push({ event: 'form_submit', form_name: data.form });
        } else {
          var m = {
            rate_limited: T('rate', 'Too many submissions. Please try again later.'),
            captcha_failed: T('cfail', 'Captcha failed. Please try again.'),
            captcha_missing: T('cmiss', 'Please complete the captcha.')
          }[res.error] || T('err', 'Something went wrong. Please try again.');
          setMsg(m, true);
          if (window.turnstile) try { window.turnstile.reset(); } catch (x) {}
          btn.disabled = false; btn.textContent = label;
        }
      })
      .catch(function () {
        setMsg(T('net', 'Network error. Please try again.'), true);
        btn.disabled = false; btn.textContent = label;
      });
  });
})();
