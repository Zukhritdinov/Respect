/* Darslar 407–432: select ro'yxatlari va Event obyekti (koordinatalar, klavishlar, ko'tarilish, delegatsiya) */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const U = "https://code.mu/ru/javascript/book/prime/dom/";
  const Sl = add("DOM: Ochiluvchi ro'yxatlar", U + "form/select/");
  const Ev = add("DOM: Event obyekti", U + "object-Event/");

  const sel = `<select id="select">
  <option value="1">Bir</option>
  <option value="2" selected>Ikki</option>
  <option value="3">Uch</option>
</select>`;

  Sl(407, "intro", "Ochiluvchi ro'yxatlar bilan ishlash", {
    theory: `<p><code>select</code> ning <code>value</code> xossasi tanlangan <code>option</code> ning qiymatini beradi. O'zgarishni <code>change</code> hodisasi bilan kuzatamiz.</p>`,
    examples: [{
      title: "Tanlangan qiymat",
      html: sel + `
<p id="out"></p>`,
      js: `let select = document.querySelector('#select');
let out = document.querySelector('#out');
out.textContent = select.value;               // '2'
select.addEventListener('change', function() {
  out.textContent = this.value;               // yangi tanlov
});`
    }],
    tasks: [{
      q: "Shaharlar ro'yxati berilgan. Tanlov o'zgarganda shahar nomini paragrafga chiqaring.",
      html: `<select id="city">
  <option>Toshkent</option>
  <option>Samarqand</option>
  <option>Buxoro</option>
</select>
<p id="out"></p>`,
      js: `document.querySelector('#city').addEventListener('change', function() {
  document.querySelector('#out').textContent = this.value;
});`
    }]
  });

  Sl(408, "value-attribute", "Ro'yxatlarda value atributi", {
    theory: `<p><code>option</code> da <code>value</code> atributi bo'lsa, <code>select.value</code> shu qiymatni beradi; bo'lmasa — option <b>matnini</b>. Ko'rinadigan matn va dasturdagi qiymat har xil bo'lishi mumkin.</p>`,
    examples: [{
      title: "value va matn",
      html: `<select id="select">
  <option value="tas">Toshkent</option>
  <option>Samarqand</option>
</select>
<button id="btn">Qiymat</button>`,
      js: `let select = document.querySelector('#select');
document.querySelector('#btn').addEventListener('click', function() {
  console.log(select.value);   // 'tas' yoki 'Samarqand'
});`
    }],
    tasks: [{
      q: "Valyuta tanlovi: ko'rinishda nom, value da kurs. Tanlangan kursni inputdagi summaga ko'paytirib chiqaring.",
      html: `<input id="sum" type="number" value="100">
<select id="cur">
  <option value="12800">Dollar</option>
  <option value="14000">Yevro</option>
</select>
<p id="out"></p>`,
      js: `let sum = document.querySelector('#sum');
let cur = document.querySelector('#cur');
function calc() {
  document.querySelector('#out').textContent = sum.value * cur.value + " so'm";
}
cur.addEventListener('change', calc);
sum.addEventListener('input', calc);
calc();`
    }]
  });

  Sl(409, "selected-item-changing", "Tanlangan bandni o'zgartirish", {
    theory: `<p><code>select.value = 'qiymat'</code> yozilsa, shu value'li band tanlanadi.</p>`,
    examples: [{
      title: "Dasturiy tanlash",
      html: sel + `
<button id="btn">Uchni tanlash</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  document.querySelector('#select').value = '3';
});`
    }],
    tasks: [{
      q: "Inputga raqam (1–3) kiritilganda ro'yxatda mos band tanlansin.",
      html: `<input id="inp" type="number" min="1" max="3">
` + sel,
      js: `document.querySelector('#inp').addEventListener('input', function() {
  document.querySelector('#select').value = this.value;
});`
    }]
  });

  Sl(410, "selected-item-number", "Tanlangan band raqami", {
    theory: `<p><code>select.selectedIndex</code> — tanlangan bandning <b>indeksi</b> (0 dan). Unga qiymat yozib ham tanlash mumkin.</p>`,
    examples: [{
      title: "selectedIndex",
      html: sel,
      js: `let select = document.querySelector('#select');
console.log(select.selectedIndex);   // 1
select.addEventListener('change', function() {
  console.log('indeks:', this.selectedIndex);
});`
    }],
    tasks: [{
      q: "Hafta kunlari ro'yxati: sahifa ochilganda bugungi kun avtomatik tanlansin.",
      html: `<select id="day">
  <option>Yakshanba</option><option>Dushanba</option><option>Seshanba</option>
  <option>Chorshanba</option><option>Payshanba</option><option>Juma</option><option>Shanba</option>
</select>`,
      js: `document.querySelector('#day').selectedIndex = new Date().getDay();`
    }]
  });

  Sl(411, "items-getting", "Ro'yxat bandlarini olish", {
    theory: `<p><code>select.options</code> — barcha <code>option</code> lar to'plami. Har birida <code>text</code>, <code>value</code>, <code>selected</code> xossalari bor.</p>`,
    examples: [{
      title: "options",
      html: sel,
      js: `let select = document.querySelector('#select');
console.log(select.options.length);         // 3
console.log(select.options[0].text);        // 'Bir'
console.log(select.options[2].value);       // '3'`
    }],
    tasks: [{
      q: "Tanlangan bandning matnini (value emas) chiqaring.",
      html: sel + `
<button id="btn">Matn</button>`,
      js: `let select = document.querySelector('#select');
document.querySelector('#btn').addEventListener('click', function() {
  console.log(select.options[select.selectedIndex].text);
});`
    }]
  });

  Sl(412, "items-as-array", "Bandlar massiv sifatida", {
    theory: `<p><code>select.options</code> ni <code>for-of</code> bilan aylanish yoki <code>Array.from()</code> bilan massivga aylantirib, massiv metodlarini qo'llash mumkin.</p>`,
    examples: [{
      title: "Barcha matnlar",
      html: sel,
      js: `let select = document.querySelector('#select');
let texts = Array.from(select.options).map(opt => opt.text);
console.log(texts);   // ['Bir', 'Ikki', 'Uch']`
    }],
    tasks: [{
      q: "Har bir band matni oxiriga uning value qiymatini qavsda qo'shing.",
      html: sel,
      js: `for (let opt of document.querySelector('#select').options) {
  opt.text += ' (' + opt.value + ')';
}`
    }]
  });

  Sl(413, "options", "Ro'yxat bandlari bilan ishlash", {
    theory: `<p>Yangi band qo'shish: <code>new Option(matn, value)</code> yaratib, <code>select.add(opt)</code>. O'chirish: <code>select.remove(indeks)</code>.</p>`,
    examples: [{
      title: "Band qo'shish",
      html: `<select id="select"><option>Bir</option></select>
<input id="inp" placeholder="yangi band">
<button id="btn">Qo'shish</button>`,
      js: `let select = document.querySelector('#select');
let inp = document.querySelector('#inp');
document.querySelector('#btn').addEventListener('click', function() {
  select.add(new Option(inp.value, inp.value));
  inp.value = '';
});`
    }],
    tasks: [{
      q: "1 dan 12 gacha oylar raqamlarini ro'yxatga sikl bilan qo'shing.",
      html: `<select id="month"></select>`,
      js: `let select = document.querySelector('#month');
for (let i = 1; i <= 12; i++) {
  select.add(new Option(i + '-oy', i));
}`
    }]
  });

  Sl(414, "options-selecting", "Ro'yxat bandini tanlash", {
    theory: `<p>Bandni tanlash uchun uning <code>selected</code> xossasiga <code>true</code> yozish ham mumkin: <code>select.options[2].selected = true</code>.</p>`,
    examples: [{
      title: "selected xossasi",
      html: sel + `
<button id="btn">Oxirgisi</button>`,
      js: `let select = document.querySelector('#select');
document.querySelector('#btn').addEventListener('click', function() {
  select.options[select.options.length - 1].selected = true;
});`
    }],
    tasks: [{
      q: "Tugma har bosilganda keyingi band tanlansin (oxiridan keyin — birinchisi).",
      html: sel + `
<button id="btn">Keyingi</button>`,
      js: `let select = document.querySelector('#select');
document.querySelector('#btn').addEventListener('click', function() {
  select.selectedIndex = (select.selectedIndex + 1) % select.options.length;
});`
    }]
  });

  Sl(415, "selected-options-getting", "Tanlangan bandni olish", {
    theory: `<p><code>multiple</code> atributli ro'yxatda bir nechta band tanlanadi. Ularni topish uchun <code>options</code> ni aylanib, <code>selected</code> ni tekshiramiz yoki <code>select.selectedOptions</code> dan foydalanamiz.</p>`,
    examples: [{
      title: "Ko'p tanlov",
      html: `<select id="select" multiple size="4">
  <option>HTML</option><option>CSS</option><option>JS</option><option>PHP</option>
</select>
<button id="btn">Tanlanganlar</button>`,
      js: `let select = document.querySelector('#select');
document.querySelector('#btn').addEventListener('click', function() {
  let res = [];
  for (let opt of select.options) {
    if (opt.selected) res.push(opt.text);
  }
  console.log(res);
});`
    }],
    tasks: [{
      q: "<code>selectedOptions</code> bilan tanlangan bandlar sonini chiqaring.",
      html: `<select id="select" multiple size="3">
  <option>a</option><option selected>b</option><option selected>c</option>
</select>`,
      js: `console.log(document.querySelector('#select').selectedOptions.length);  // 2`
    }]
  });

  /* ---------- Event obyekti ---------- */

  Ev(416, "intro", "Event obyekti asoslari", {
    theory: `<p>Hodisa yuz berganda brauzer ishlovchi funksiyaga <b>Event obyekti</b>ni birinchi argument sifatida beradi. Unda hodisa haqida barcha ma'lumot bor: turi, elementi, koordinatalari, bosilgan klavish va h.k.</p>`,
    examples: [{
      title: "event parametri",
      html: `<button id="elem">Bosing</button>`,
      js: `document.querySelector('#elem').addEventListener('click', function(event) {
  console.log(event.type);     // 'click'
  console.log(event.target);   // bosilgan element
});`
    }],
    tasks: [{
      q: "Tugma bosilganda Event obyektidagi <code>type</code> va <code>timeStamp</code> ni chiqaring.",
      html: `<button id="btn">Bosing</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function(event) {
  console.log(event.type, Math.round(event.timeStamp));
});`
    }]
  });

  Ev(417, "event-coordinates", "Hodisa koordinatalari", {
    theory: `<p>Sichqoncha hodisalarida: <code>event.clientX/clientY</code> — oyna (ko'rinadigan qism) bo'yicha, <code>event.pageX/pageY</code> — butun sahifa bo'yicha koordinatalar.</p>`,
    examples: [{
      title: "Kursor koordinatalari",
      html: `<div id="area" style="height:120px;background:#eef;border:1px solid #99c">Sichqonchani shu yerda yurgizing</div>
<p id="out"></p>`,
      js: `let out = document.querySelector('#out');
document.querySelector('#area').addEventListener('mousemove', function(event) {
  out.textContent = event.pageX + ':' + event.pageY;
});`
    }],
    tasks: [{
      q: "Sahifa bo'ylab sichqoncha harakatlanganda kursor koordinatalari ko'rsatib turilsin.",
      html: `<p id="elem">0:0</p>
<div style="height:100px"></div>`,
      js: `let elem = document.querySelector('#elem');
window.addEventListener('mousemove', function(event) {
  elem.textContent = event.pageX + ':' + event.pageY;
});`
    }]
  });

  Ev(418, "event-type", "Hodisa turi", {
    theory: `<p><code>event.type</code> hodisa nomini beradi. Bitta funksiya bir nechta hodisaga ulangan bo'lsa, qaysi biri yuz berganini shu orqali bilamiz.</p>`,
    examples: [{
      title: "Bitta ishlovchi — ikki hodisa",
      html: `<button id="elem">Bosing yoki ikki marta bosing</button>`,
      js: `let elem = document.querySelector('#elem');
elem.addEventListener('click', func);
elem.addEventListener('dblclick', func);
function func(event) {
  console.log(event.type);
}`
    }],
    tasks: [{
      q: "Bir marta bosilganda element yashil, ikki marta bosilganda qizil bo'lsin (bitta <code>func</code> bilan).",
      html: `<button id="elem">text</button>`,
      js: `let elem = document.querySelector('#elem');
elem.addEventListener('click', func);
elem.addEventListener('dblclick', func);
function func(event) {
  if (event.type === 'click') {
    this.style.background = 'green';
  } else if (event.type === 'dblclick') {
    this.style.background = 'red';
  }
}`
    }]
  });

  Ev(419, "event-element", "Hodisa elementi", {
    theory: `<p><code>event.target</code> — hodisa aynan qaysi elementda yuz bergani (eng ichkisi). <code>this</code> (yoki <code>event.currentTarget</code>) — ishlovchi ulangan element.</p>`,
    examples: [{
      title: "target va this",
      html: `<ul id="list"><li>bir</li><li>ikki</li></ul>`,
      css: `ul { padding: 20px; border: 1px solid red; } li { border: 1px dashed #333; margin: 5px; }`,
      js: `document.querySelector('#list').addEventListener('click', function(event) {
  console.log('target:', event.target.tagName);   // LI yoki UL
  console.log('this:', this.tagName);             // har doim UL
});`
    }],
    tasks: [{
      q: "<code>ul</code> ga ishlovchi ulang: <code>li</code> bosilsa matniga <code>'!'</code> qo'shilsin, <code>ul</code> ning o'zi bosilsa oxiriga yangi band qo'shilsin.",
      html: `<ul id="list"><li>text</li><li>text</li></ul>`,
      css: `ul { padding: 30px; border: 1px solid red; }
li { list-style-type: none; margin-bottom: 20px; border: 1px dashed black; }`,
      js: `document.querySelector('#list').addEventListener('click', function(event) {
  if (event.target.tagName === 'LI') {
    event.target.textContent += '!';
  } else if (event.target.tagName === 'UL') {
    let li = document.createElement('li');
    li.textContent = 'yangi';
    this.appendChild(li);
  }
});`
    }]
  });

  Ev(420, "pressed-keys-getting", "Bosilgan klavishlarni olish", {
    theory: `<p>Klaviatura hodisalarida (<code>keydown</code>, <code>keyup</code>): <code>event.key</code> — klavish qiymati (<code>'a'</code>, <code>'Enter'</code>), <code>event.code</code> — fizik klavish kodi (<code>'KeyA'</code>, <code>'Enter'</code>).</p>`,
    examples: [{
      title: "key va code",
      html: `<input id="inp" placeholder="biror klavishni bosing">`,
      js: `document.querySelector('#inp').addEventListener('keydown', function(event) {
  console.log(event.key, event.code);
});`
    }],
    tasks: [
      { q: "Inputda klavish bosilganda uning qiymati va kodini chiqaring. Enter va Backspace kodlarini aniqlang.", html: `<input id="inp">`, js: `document.querySelector('#inp').addEventListener('keydown', function(event) {
  console.log(event.key + ' / ' + event.code);   // Enter / Enter, Backspace / Backspace
});` },
      { q: "Inputga matn yozib Enter bosilganda matn pastdagi paragrafga o'tsin, input tozalansin.", html: `<input id="inp">
<p id="out"></p>`, js: `document.querySelector('#inp').addEventListener('keydown', function(event) {
  if (event.key === 'Enter') {
    document.querySelector('#out').textContent = this.value;
    this.value = '';
  }
});` }
    ]
  });

  Ev(421, "keys-modifiers", "Modifikator klavishlarni kuzatish", {
    theory: `<p><code>event.ctrlKey</code>, <code>event.shiftKey</code>, <code>event.altKey</code>, <code>event.metaKey</code> — hodisa paytida shu klavish bosilgan bo'lsa <code>true</code>. Sichqoncha hodisalarida ham ishlaydi.</p>`,
    examples: [{
      title: "Ctrl + klik",
      html: `<button id="btn">Ctrl yoki Shift bilan bosing</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function(event) {
  if (event.ctrlKey) console.log('Ctrl bosilgan');
  if (event.shiftKey) console.log('Shift bosilgan');
});`
    }],
    tasks: [
      { q: "Element faqat Alt bosilgan holda klik qilinsa qizil bo'lsin.", html: `<div id="elem" style="padding:10px;border:1px solid">Alt + klik</div>`, js: `document.querySelector('#elem').addEventListener('click', function(event) {
  if (event.altKey) {
    this.style.background = 'red';
  }
});` },
      { q: "<code>li</code> bosilganda: Ctrl bilan — oxiriga 1, Shift bilan — 2 qo'shilsin.", html: `<ul id="elem">
  <li>text</li><li>text</li><li>text</li>
</ul>`, js: `for (let li of document.querySelectorAll('#elem li')) {
  li.addEventListener('click', function(event) {
    if (event.ctrlKey) this.textContent += '1';
    if (event.shiftKey) this.textContent += '2';
  });
}` }
    ]
  });

  Ev(422, "cancel-default-action", "Standart amalni bekor qilish", {
    theory: `<p><code>event.preventDefault()</code> brauzerning standart amalini bekor qiladi: havolaga o'tish, formani yuborish, checkbox belgilash va h.k.</p>`,
    examples: [{
      title: "Havola ishlamaydi",
      html: `<a href="https://code.mu" id="link">code.mu ga o'tish</a>`,
      js: `document.querySelector('#link').addEventListener('click', function(event) {
  event.preventDefault();        // o'tish bekor qilindi
  console.log("o'tish to'xtatildi: " + this.href);
});`
    }],
    tasks: [{
      q: "Forma yuborilganda sahifa yangilanmasin, input qiymati konsolga chiqsin.",
      html: `<form id="form">
  <input name="name" value="Ali">
  <button>Yuborish</button>
</form>`,
      js: `document.querySelector('#form').addEventListener('submit', function(event) {
  event.preventDefault();
  console.log(this.elements.name.value);
});`
    }]
  });

  Ev(423, "events-bubbling", "Hodisalarning ko'tarilishi", {
    theory: `<p><b>Ko'tarilish</b> (bubbling): ichki elementda yuz bergan hodisa ketma-ket barcha <b>ota</b> elementlarda ham ishga tushadi. Masalan, <code>p</code> ichidagi <code>b</code> bosilsa, avval <code>b</code>, keyin <code>p</code>, keyin <code>div</code> ishlovchilari ishlaydi.</p>`,
    examples: [{
      title: "Ichkaridan tashqariga",
      html: `<div id="d" style="padding:15px;background:#fdd">div
  <p id="p" style="padding:10px;background:#dfd">p
    <b id="b" style="background:#ddf">b ni bosing</b>
  </p>
</div>`,
      js: `for (let id of ['d', 'p', 'b']) {
  document.getElementById(id).addEventListener('click', function() {
    console.log(this.id);      // b, p, d
  });
}`
    }],
    tasks: [{
      q: "Ko'tarilmaydigan hodisaga misol keltiring (masalan, <code>focus</code>) va buni kod bilan ko'rsating.",
      html: `<div id="parent"><input id="inp" placeholder="fokus bering"></div>`,
      js: `document.querySelector('#parent').addEventListener('focus', function() {
  console.log('div: focus');      // chiqmaydi — focus ko'tarilmaydi
});
document.querySelector('#parent').addEventListener('focusin', function() {
  console.log('div: focusin');    // focusin esa ko'tariladi
});`
    }]
  });

  Ev(424, "bubbling-target-element", "Ko'tarilishda nishon element", {
    theory: `<p>Ko'tarilish paytida ota element ishlovchisida <code>event.target</code> hodisa boshlangan <b>eng ichki</b> elementni ko'rsatadi.</p>`,
    examples: [{
      title: "Qayerda bosildi?",
      html: `<div id="div" style="padding:10px;border:1px solid">
  <ul><li>1</li><li>2</li><li>3</li></ul>
</div>`,
      js: `document.querySelector('#div').addEventListener('click', function(event) {
  console.log(event.target.tagName);   // DIV, UL yoki LI
});`
    }],
    tasks: [{
      q: "Div ga ishlovchi: <code>li</code> bosilsa oxiriga <code>'!'</code>, <code>ul</code> bosilsa yangi <code>li</code> qo'shilsin.",
      html: `<div id="div">
  <ul style="padding:15px;border:1px dashed"><li>1</li><li>2</li><li>3</li></ul>
</div>`,
      js: `document.querySelector('#div').addEventListener('click', function(event) {
  let t = event.target;
  if (t.tagName === 'LI') {
    t.textContent += '!';
  } else if (t.tagName === 'UL') {
    let li = document.createElement('li');
    li.textContent = t.children.length + 1;
    t.appendChild(li);
  }
});`
    }]
  });

  Ev(425, "bubbling/intro", "Ko'tarilishni to'xtatish", {
    theory: `<p><code>event.stopPropagation()</code> hodisaning yuqoriga ko'tarilishini to'xtatadi — ota elementlar ishlovchilari ishlamaydi.</p>`,
    examples: [{
      title: "stopPropagation",
      html: `<div id="parent" style="padding:15px;background:#fdd">div
  <button id="btn">tugma</button>
</div>`,
      js: `document.querySelector('#parent').addEventListener('click', () => console.log('div'));
document.querySelector('#btn').addEventListener('click', function(event) {
  event.stopPropagation();       // div gacha yetib bormaydi
  console.log('tugma');
});`
    }],
    tasks: [{
      q: "Modal oyna: fon bosilganda oyna yopilsin, lekin oyna ichi bosilganda yopilmasin.",
      html: `<div id="bg" style="background:rgba(0,0,0,.4);padding:30px">
  <div id="modal" style="background:#fff;padding:20px">Oyna ichi</div>
</div>`,
      js: `let bg = document.querySelector('#bg');
bg.addEventListener('click', function() {
  this.style.display = 'none';
});
document.querySelector('#modal').addEventListener('click', function(event) {
  event.stopPropagation();
});`
    }]
  });

  Ev(426, "bubbling/multiple-handlers", "Elementda bir nechta ishlovchi", {
    theory: `<p>Elementda bir nechta ishlovchi bo'lsa, <code>stopPropagation</code> faqat ko'tarilishni to'xtatadi — shu elementning <b>boshqa</b> ishlovchilari baribir ishlaydi.</p>`,
    examples: [{
      title: "Qo'shni ishlovchilar ishlaydi",
      html: `<div id="parent" style="padding:10px;background:#eee"><button id="btn">tugma</button></div>`,
      js: `let btn = document.querySelector('#btn');
document.querySelector('#parent').addEventListener('click', () => console.log('div'));
btn.addEventListener('click', e => { e.stopPropagation(); console.log('1-ishlovchi'); });
btn.addEventListener('click', () => console.log('2-ishlovchi'));   // ishlaydi`
    }],
    tasks: [{
      q: "Kod nima chiqarishini oldindan ayting, keyin tekshiring.",
      html: `<p id="p"><b id="b">bosing</b></p>`,
      js: `let b = document.querySelector('#b');
document.querySelector('#p').addEventListener('click', () => console.log('p'));
b.addEventListener('click', () => console.log('b1'));
b.addEventListener('click', e => { e.stopPropagation(); console.log('b2'); });
// natija: b1, b2 — p chiqmaydi`
    }]
  });

  Ev(427, "bubbling/immediate-termination", "Darhol to'xtatish", {
    theory: `<p><code>event.stopImmediatePropagation()</code> ko'tarilishni ham, shu elementdagi <b>keyingi</b> ishlovchilarni ham to'xtatadi.</p>`,
    examples: [{
      title: "stopImmediatePropagation",
      html: `<button id="btn">tugma</button>`,
      js: `let btn = document.querySelector('#btn');
btn.addEventListener('click', e => { e.stopImmediatePropagation(); console.log('1'); });
btn.addEventListener('click', () => console.log('2'));    // ishlamaydi`
    }],
    tasks: [{
      q: "Checkbox o'chiq bo'lsa, tugmaning qolgan ishlovchilari ishlamasin.",
      html: `<label><input type="checkbox" id="cb"> Ruxsat</label>
<button id="btn">Amal</button>`,
      js: `let btn = document.querySelector('#btn');
btn.addEventListener('click', function(e) {
  if (!document.querySelector('#cb').checked) {
    e.stopImmediatePropagation();
    console.log('ruxsat yo\\'q');
  }
});
btn.addEventListener('click', () => console.log('amal bajarildi'));`
    }]
  });

  Ev(428, "bubbling/usage", "Ko'tarilishni to'xtatishni qo'llash", {
    theory: `<p>Klassik misol: ochiluvchi menyu. Sahifaning istalgan joyi bosilganda menyu yopiladi, lekin menyuning o'zi bosilganda yopilmasligi uchun ko'tarilish to'xtatiladi.</p>`,
    examples: [{
      title: "Ochiluvchi menyu",
      html: `<button id="btn">Menyu</button>
<div id="menu" style="display:none;border:1px solid;padding:8px;width:120px">Band 1<br>Band 2</div>
<p>Bo'sh joyni bosing — menyu yopiladi</p>`,
      js: `let menu = document.querySelector('#menu');
document.querySelector('#btn').addEventListener('click', function(e) {
  e.stopPropagation();
  menu.style.display = 'block';
});
menu.addEventListener('click', e => e.stopPropagation());
document.addEventListener('click', () => menu.style.display = 'none');`
    }],
    tasks: [{
      q: "Div bosilganda u ko'k rangga kirsin; sahifaning boshqa joyi bosilganda rangi qaytsin.",
      html: `<div id="box" style="width:100px;height:60px;border:1px solid"></div>
<div style="height:60px"></div>`,
      js: `let box = document.querySelector('#box');
box.addEventListener('click', function(e) {
  e.stopPropagation();
  this.style.background = 'lightblue';
});
document.addEventListener('click', () => box.style.background = '');`
    }]
  });

  Ev(429, "events-capturing", "Hodisalarning cho'kishi", {
    theory: `<p>Ko'tarilishdan oldin <b>cho'kish</b> (capturing) bosqichi bor: hodisa yuqoridan pastga, nishon elementgacha tushadi. Ishlovchini shu bosqichga ulash: <code>addEventListener('click', func, true)</code>.</p>`,
    examples: [{
      title: "Cho'kish va ko'tarilish",
      html: `<div id="d" style="padding:15px;background:#fdd">div
  <button id="b">tugma</button>
</div>`,
      js: `let d = document.querySelector('#d');
let b = document.querySelector('#b');
d.addEventListener('click', () => console.log('div: cho\\'kish'), true);
b.addEventListener('click', () => console.log('tugma'));
d.addEventListener('click', () => console.log('div: ko\\'tarilish'));`
    }],
    tasks: [{
      q: "Ichma-ich uchta div uchun cho'kish va ko'tarilish tartibini konsolda ko'rsating.",
      html: `<div id="a" style="padding:10px;background:#fdd">a
  <div id="b" style="padding:10px;background:#dfd">b
    <div id="c" style="padding:10px;background:#ddf">c ni bosing</div>
  </div>
</div>`,
      js: `for (let id of ['a', 'b', 'c']) {
  let el = document.getElementById(id);
  el.addEventListener('click', () => console.log('cho\\'kish: ' + id), true);
  el.addEventListener('click', () => console.log('ko\\'tarilish: ' + id));
}`
    }]
  });

  Ev(430, "new-elements-handlers", "Yangi elementlarga ishlovchilar", {
    theory: `<p>Muammo: <code>querySelectorAll</code> bilan ishlovchi ulangandan keyin qo'shilgan yangi elementlarda ishlovchi <b>bo'lmaydi</b>. Har yangi elementga alohida ulash yoki delegatsiyadan foydalanish kerak.</p>`,
    examples: [{
      title: "Yangi li ishlamaydi",
      html: `<ul id="list"><li>1</li><li>2</li></ul>
<button id="add">Band qo'shish</button>`,
      js: `let list = document.querySelector('#list');
for (let li of list.querySelectorAll('li')) {
  li.addEventListener('click', function() { this.textContent += '!'; });
}
document.querySelector('#add').addEventListener('click', function() {
  let li = document.createElement('li');
  li.textContent = 'yangi (bosilmaydi)';
  list.appendChild(li);
});`
    }],
    tasks: [{
      q: "Yangi qo'shilgan <code>li</code> larga ham ishlovchi ulanadigan qilib tuzating.",
      html: `<ul id="list"><li>1</li><li>2</li></ul>
<button id="add">Band qo'shish</button>`,
      js: `let list = document.querySelector('#list');
function handler() { this.textContent += '!'; }
for (let li of list.querySelectorAll('li')) {
  li.addEventListener('click', handler);
}
document.querySelector('#add').addEventListener('click', function() {
  let li = document.createElement('li');
  li.textContent = 'yangi';
  li.addEventListener('click', handler);   // yangisiga ham ulaymiz
  list.appendChild(li);
});`
    }]
  });

  Ev(431, "events-delegation", "Hodisalarni delegatsiya qilish", {
    theory: `<p><b>Delegatsiya</b>: ishlovchi har bir elementga emas, ularning umumiy <b>otasiga</b> ulanadi. Ko'tarilish tufayli ota barcha bolalardagi (shu jumladan yangi qo'shilganlardagi) hodisalarni ushlaydi, <code>event.target</code> orqali qaysi biri ekanini bilamiz.</p>`,
    examples: [{
      title: "Ota orqali",
      html: `<ul id="list"><li>1</li><li>2</li></ul>
<button id="add">Band qo'shish</button>`,
      js: `let list = document.querySelector('#list');
list.addEventListener('click', function(event) {
  if (event.target.tagName === 'LI') {
    event.target.textContent += '!';
  }
});
document.querySelector('#add').addEventListener('click', function() {
  let li = document.createElement('li');
  li.textContent = 'yangi (ishlaydi!)';
  list.appendChild(li);
});`
    }],
    tasks: [{
      q: "Jadval katakchalari bosilganda rangi sariqqa o'zgarsin — bitta ishlovchi bilan.",
      html: `<table id="table" border="1">
  <tr><td>1</td><td>2</td><td>3</td></tr>
  <tr><td>4</td><td>5</td><td>6</td></tr>
</table>`,
      js: `document.querySelector('#table').addEventListener('click', function(event) {
  if (event.target.tagName === 'TD') {
    event.target.style.background = 'yellow';
  }
});`
    }]
  });

  Ev(432, "universal-events-delegation", "Universal delegatsiya", {
    theory: `<p>Agar <code>li</code> ichida boshqa teglar bo'lsa (<code>&lt;li&gt;&lt;b&gt;..&lt;/b&gt;&lt;/li&gt;</code>), <code>event.target</code> — <code>b</code> bo'lib qoladi. Universal usul: <code>event.target.closest('li')</code>.</p>`,
    examples: [{
      title: "closest bilan",
      html: `<ul id="list">
  <li><b>qalin</b> qism va oddiy matn</li>
  <li><i>kursiv</i> qism</li>
</ul>`,
      js: `document.querySelector('#list').addEventListener('click', function(event) {
  let li = event.target.closest('li');
  if (li && this.contains(li)) {
    li.style.background = '#dfd';
  }
});`
    }],
    tasks: [{
      q: "Kartochkalar ichidagi istalgan joy bosilganda butun kartochka belgilansin.",
      html: `<div id="cards">
  <div class="card"><h4>Olma</h4><p>Narxi: <b>5000</b></p></div>
  <div class="card"><h4>Nok</h4><p>Narxi: <b>7000</b></p></div>
</div>`,
      css: `.card { border: 1px solid #aaa; margin: 5px; padding: 5px; cursor: pointer; }
.active { border-color: green; background: #efe; }`,
      js: `document.querySelector('#cards').addEventListener('click', function(event) {
  let card = event.target.closest('.card');
  if (card) card.classList.toggle('active');
});`
    }]
  });
})();
