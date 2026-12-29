// Promo tahun baru 2027: form pendaftaran 3 slot gratis
(function () {
  // Isi dengan URL Web App Apps Script (berakhiran /exec) setelah PromoTahunBaru.gs di-deploy.
  // Selama kosong, pendaftaran dikirim lewat WhatsApp.
  var ENDPOINT = '';
  var WA = '6285156342553';
  var DEADLINE = new Date('2027-01-10T23:59:59+07:00');
  var SENT_KEY = 'jk-promo-2027-terkirim';

  var form = document.getElementById('promo-form');
  var msg = document.getElementById('form-msg');
  var btn = document.getElementById('submit');
  var done = document.getElementById('done');
  var closed = document.getElementById('closed');
  var note = document.getElementById('privacy-note');

  note.textContent = ENDPOINT
    ? 'Datamu hanya dipakai untuk seleksi promo ini dan tidak dibagikan ke pihak lain.'
    : 'Setelah klik kirim, WhatsApp akan terbuka dengan isian formmu. Tinggal tekan kirim di WhatsApp.';
  if (!ENDPOINT) btn.textContent = 'Kirim lewat WhatsApp';

  if (Date.now() > DEADLINE.getTime()) {
    form.hidden = true; closed.hidden = false;
    document.querySelectorAll('[data-deadline]').forEach(function (n) { n.innerHTML = 'Pendaftaran sudah <b>ditutup</b>'; });
    document.querySelectorAll('a[href="#daftar"]').forEach(function (a) { a.textContent = 'Lihat pengumuman'; a.href = 'https://www.instagram.com/jejakkarya.kreatif/'; });
    return;
  }
  try { if (localStorage.getItem(SENT_KEY)) { form.hidden = true; done.hidden = false; } } catch (e) {}

  var LABELS = { nama: 'Nama', wa: 'WhatsApp', email: 'Email', kota: 'Kota', role: 'Role', slot: 'Slot', status: 'Status',
    karya: 'Jumlah karya', link: 'Link karya', target: 'Target', alasan: 'Alasan', sumber: 'Tahu dari' };

  function val(n) { var el = form.elements[n]; return el ? String(el.value || '').trim() : ''; }

  function validate() {
    var bad = [];
    form.querySelectorAll('.field').forEach(function (f) { f.classList.remove('invalid'); });
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.required || el.type === 'checkbox') return;
      var v = String(el.value || '').trim(), ok = !!v;
      if (ok && el.type === 'email') ok = /^\S+@\S+\.\S+$/.test(v);
      if (ok && el.type === 'tel') ok = v.replace(/\D/g, '').length >= 9;
      if (ok && el.type === 'url') ok = /^(https?:\/\/)?\S+\.\S+/.test(v);
      if (!ok) { bad.push(el); el.closest('.field').classList.add('invalid'); }
    });
    if (bad.length) { bad[0].focus(); return 'Cek lagi kolom yang ditandai merah.'; }
    if (!form.elements.setuju.checked) return 'Centang persetujuan syarat dulu ya.';
    return '';
  }

  function finish() {
    try { localStorage.setItem(SENT_KEY, '1'); } catch (e) {}
    form.hidden = true; done.hidden = false;
    done.scrollIntoView({ behavior: 'smooth', block: 'center' });
    if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: 'promo-2027-daftar', title: 'Daftar promo 2027', event: true });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var err = validate();
    msg.hidden = !err; msg.textContent = err;
    if (err) return;
    var data = {};
    Object.keys(LABELS).forEach(function (k) { data[k] = val(k); });
    if (data.link && !/^https?:\/\//.test(data.link)) data.link = 'https://' + data.link;

    // Hitung di GoatCounter: pendaftar promo yang berhasil isi form.
    if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: 'daftar-promo', title: 'Kirim form promo', event: true });

    if (!ENDPOINT) {
      var lines = ['Halo Jejak Karya, saya mau daftar promo tahun baru (3 portofolio gratis).', ''];
      Object.keys(LABELS).forEach(function (k) { if (data[k]) lines.push(LABELS[k] + ': ' + data[k]); });
      lines.push('', 'Saya setuju dengan 3 syarat promo.');
      window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
      finish();
      return;
    }
    btn.disabled = true; btn.textContent = 'Mengirim...';
    fetch(ENDPOINT, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(data) })
      .then(finish)
      .catch(function () {
        btn.disabled = false; btn.textContent = 'Kirim pendaftaran';
        msg.hidden = false; msg.textContent = 'Gagal mengirim. Cek koneksi internet lalu coba lagi.';
      });
  });
})();
