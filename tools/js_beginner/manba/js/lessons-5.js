/* Darslar 367–378: "Атрибуты" bo'limi — atribut metodlari, data-*, classList */

LESSONS.push({
  n: 367,
  section: "DOM: Atributlar",
  title: "Atributni olish (getAttribute)",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/getting-method/",
  theory: `
<p>Atribut qiymatini xossa orqali olish usuli oldin o'tilgan edi (<code>elem.id</code>, <code>elem.value</code>). Buning yana bir usuli bor: <code>getAttribute</code> metodi.</p>
<p><code>elem.getAttribute('atribut_nomi')</code> HTML da yozilgan atribut qiymatini <b>satr</b> qilib qaytaradi. Bunday atribut bo'lmasa, <code>null</code> qaytaradi.</p>
<table class="tbl">
  <tr><th></th><th>Xossa: <code>elem.value</code></th><th>Metod: <code>elem.getAttribute('value')</code></th></tr>
  <tr><td>Nomi</td><td>ba'zan boshqacha (<code>className</code>, <code>htmlFor</code>)</td><td>doim HTML dagidek (<code>'class'</code>, <code>'for'</code>)</td></tr>
  <tr><td>Input qiymati</td><td><b>joriy</b> qiymat (foydalanuvchi yozgani)</td><td>HTML da yozilgan <b>boshlang'ich</b> qiymat</td></tr>
  <tr><td><code>href</code>, <code>src</code></td><td>to'liq manzil</td><td>HTML da qanday yozilgan bo'lsa, xuddi shunday</td></tr>
</table>
<div class="tip"><code>getAttribute</code> da <code>class</code> so'zini bemalol yozish mumkin: <code>elem.getAttribute('class')</code>.</div>`,
  examples: [
    {
      title: "getAttribute bilan o'qish",
      html: `<input id="elem" value="text" class="www zzz">
<a id="link" href="page.html">havola</a>`,
      js: `let elem = document.querySelector('#elem');
let link = document.querySelector('#link');

console.log(elem.getAttribute('value'));  // 'text'
console.log(elem.getAttribute('class'));  // 'www zzz' — class so'zi bilan!
console.log(elem.getAttribute('title'));  // null — bunday atribut yo'q

console.log(link.getAttribute('href'));   // 'page.html' — yozilganidek
console.log(link.href);                   // to'liq manzil: http://.../page.html`
    },
    {
      title: "Farq: getAttribute('value') va .value",
      html: `<input id="elem" value="boshlang'ich">
<button id="btn">Taqqoslash</button>
<p>(inputga boshqa matn yozib, tugmani bosing)</p>`,
      js: `let elem = document.querySelector('#elem');
let btn = document.querySelector('#btn');

btn.addEventListener('click', function() {
  console.log('xossa:', elem.value);                  // foydalanuvchi yozgan joriy matn
  console.log('atribut:', elem.getAttribute('value')); // HTML dagi boshlang'ich matn
});`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;input id=\"elem\" value=\"text\"&gt;</code> elementi berilgan. Uning <code>value</code> atributi qiymatini oling.",
      html: `<input id="elem" value="text">`,
      js: `let elem = document.querySelector('#elem');     // elementni olamiz
let value = elem.getAttribute('value');          // value atributini o'qiymiz
console.log(value);                              // 'text'`
    },
    {
      q: "<code>&lt;input id=\"elem\" class=\"www zzz\"&gt;</code> elementi berilgan. Uning <code>class</code> atributi qiymatini oling.",
      html: `<input id="elem" class="www zzz">`,
      js: `let elem = document.querySelector('#elem');
console.log(elem.getAttribute('class')); // 'www zzz' — metodda className emas, 'class'`
    }
  ]
});

LESSONS.push({
  n: 368,
  section: "DOM: Atributlar",
  title: "Atributni o'rnatish (setAttribute)",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/setting-method/",
  theory: `
<p><code>elem.setAttribute('nomi', 'qiymati')</code> atributga qiymat yozadi. Atribut bo'lmasa, uni <b>yaratadi</b>. Bor bo'lsa, eski qiymatni <b>almashtiradi</b>.</p>
<ul>
  <li><b>1-parametr:</b> atribut nomi (HTML dagidek, masalan <code>'class'</code>);</li>
  <li><b>2-parametr:</b> yangi qiymat (satrga aylantiriladi).</li>
</ul>`,
  examples: [
    {
      title: "Atribut yaratish va o'zgartirish",
      html: `<input id="elem">`,
      css: `.valid { outline: 2px solid #16a34a; }   /* yashil ramka */`,
      js: `let elem = document.querySelector('#elem');

elem.setAttribute('value', 'salom');        // value atributi yaratildi
elem.setAttribute('class', 'valid');        // class atributi — CSS ishlaydi
elem.setAttribute('placeholder', 'yozing'); // istalgan atribut

console.log(elem.outerHTML); // elementning to'liq HTML kodi — yangi atributlar bilan`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;input id=\"elem\"&gt;</code> elementi berilgan. Uning <code>value</code> atributiga <code>'text'</code> yozing.",
      html: `<input id="elem">`,
      js: `let elem = document.querySelector('#elem');
elem.setAttribute('value', 'text'); // nom, qiymat
console.log(elem.outerHTML);        // <input id="elem" value="text">`
    },
    {
      q: "<code>&lt;input id=\"elem\"&gt;</code> elementi berilgan. Uning <code>class</code> atributiga <code>'valid'</code> yozing.",
      html: `<input id="elem">`,
      css: `/* natija ko'rinib turishi uchun */
.valid {
  outline: 2px solid #16a34a;   /* yashil ramka */
  background: #dcfce7;          /* och yashil fon */
}`,
      js: `let elem = document.querySelector('#elem');
elem.setAttribute('class', 'valid'); // input "valid" klassini oldi`
    }
  ]
});

LESSONS.push({
  n: 369,
  section: "DOM: Atributlar",
  title: "Atributni o'chirish (removeAttribute)",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/removing-method/",
  theory: `
<p><code>elem.removeAttribute('nomi')</code> atributni elementdan <b>butunlay</b> olib tashlaydi.</p>
<div class="tip">Bu ayniqsa qiymatsiz atributlar uchun foydali: masalan <code>disabled</code> (o'chirilgan) yoki <code>hidden</code> (yashirin). Ularni olib tashlash elementni "yoqadi" yoki "ko'rsatadi".</div>`,
  examples: [
    {
      title: "disabled atributini olib tashlash",
      html: `<input id="elem" value="text" disabled>  <!-- disabled — maydon bloklangan -->
<button id="btn">Blokdan chiqarish</button>`,
      js: `let elem = document.querySelector('#elem');
let btn = document.querySelector('#btn');

btn.addEventListener('click', function() {
  elem.removeAttribute('disabled'); // atribut o'chdi — endi yozish mumkin
});`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;input id=\"elem\" value=\"text\"&gt;</code> elementi berilgan. Uning <code>value</code> atributini o'chiring.",
      html: `<input id="elem" value="text">`,
      js: `let elem = document.querySelector('#elem');
elem.removeAttribute('value'); // atribut olib tashlandi — maydon bo'sh
console.log(elem.outerHTML);   // <input id="elem">`
    }
  ]
});

LESSONS.push({
  n: 370,
  section: "DOM: Atributlar",
  title: "Atributni tekshirish (hasAttribute)",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/checking-method/",
  theory: `
<p><code>elem.hasAttribute('nomi')</code> elementda shunday atribut bor-yo'qligini tekshiradi. Bor bo'lsa <code>true</code>, yo'q bo'lsa <code>false</code> qaytaradi.</p>
<p>Shuning uchun u <code>if</code> sharti ichida ishlatiladi.</p>`,
  examples: [
    {
      title: "Atribut bormi?",
      html: `<input id="elem" value="text">`,
      js: `let elem = document.querySelector('#elem');

console.log(elem.hasAttribute('value'));    // true
console.log(elem.hasAttribute('disabled')); // false

if (elem.hasAttribute('value')) {           // shartda ishlatish
  console.log('value bor:', elem.getAttribute('value'));
}`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;input id=\"elem\" value=\"text\"&gt;</code> elementi berilgan. Unda <code>value</code> atributi borligini tekshiring.",
      html: `<input id="elem" value="text">`,
      js: `let elem = document.querySelector('#elem');

if (elem.hasAttribute('value')) {   // true yoki false
  console.log('value atributi bor');
} else {
  console.log('value atributi yo\\'q');
}`
    }
  ]
});

LESSONS.push({
  n: 371,
  section: "DOM: Atributlar",
  title: "Foydalanuvchi atributlari (data-*)",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/data/",
  theory: `
<p>HTML teglarga <b>o'zimizning</b> atributlarimizni ham qo'shish mumkin. Ularning nomi <code>data-</code> bilan boshlanishi kerak, keyin istalgan nom yoziladi: <code>data-num</code>, <code>data-text</code>, <code>data-price</code>…</p>
<p>Bunday atributlarga oddiy xossa orqali murojaat qilinmaydi. Buning uchun maxsus <code>dataset</code> xossasi bor: undan keyin nuqta va <code>data-</code> siz nom yoziladi.</p>
<table class="tbl">
  <tr><th>HTML</th><th>JavaScript</th></tr>
  <tr><td><code>data-num="1000"</code></td><td><code>elem.dataset.num</code></td></tr>
  <tr><td><code>data-text="str"</code></td><td><code>elem.dataset.text</code></td></tr>
</table>
<div class="tip">data-atributlar elementning o'zida kerakli ma'lumotni saqlash uchun ishlatiladi (narx, id, tartib raqami va hokazo). Bu ma'lumot ekranda ko'rinmaydi, lekin JS uni o'qiy oladi.</div>
<div class="warn"><code>dataset</code> qiymatlari ham doim <b>satr</b>. Hisoblashdan oldin <code>Number()</code> qiling.</div>`,
  examples: [
    {
      title: "dataset orqali o'qish va yozish",
      html: `<div id="elem" data-num="1000"></div>`,
      js: `let elem = document.querySelector('#elem');

console.log(elem.dataset.num);  // '1000' — data-num atributi
elem.dataset.num = 123;         // yangi qiymat yozamiz
console.log(elem.outerHTML);    // <div id="elem" data-num="123"></div>`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;div id=\"elem\" data-text=\"str\"&gt;text&lt;/div&gt;</code> berilgan. Div bosilganda uning matni oxiriga <code>data-text</code> atributidagi qiymat qo'shilsin.",
      html: `<div id="elem" data-text="str">text</div>`,
      css: `#elem { cursor: pointer; padding: 6px; background: #e0f2fe; }`,
      js: `let elem = document.querySelector('#elem');

elem.addEventListener('click', function() {
  this.textContent += this.dataset.text; // 'text' + 'str'
});`
    },
    {
      q: "Div lar berilgan, har birining <code>data-num</code> atributida tartib raqami saqlangan. Istalgan div bosilganda uning matni oxiriga shu tartib raqami qo'shilsin.",
      html: `<div data-num="1">text</div>
<div data-num="2">text</div>
<div data-num="3">text</div>
<div data-num="4">text</div>
<div data-num="5">text</div>`,
      css: `div { cursor: pointer; padding: 2px 0; }`,
      js: `let divs = document.querySelectorAll('div');

for (let div of divs) {
  div.addEventListener('click', function() {
    this.textContent += this.dataset.num; // bosilgan divning o'z raqami
  });
}`
    },
    {
      q: "Tugma berilgan. U o'ziga bosilganlar sonini qandaydir data-atributda saqlab borsin. Boshqa tugma bosilganda birinchi tugmaga necha marta bosilgani ko'rsatilsin.",
      html: `<button id="counter" data-count="0">Meni bosing</button>
<button id="show">Necha marta bosildi?</button>
<p id="res"></p>`,
      js: `let counter = document.querySelector('#counter');
let show = document.querySelector('#show');
let res = document.querySelector('#res');

counter.addEventListener('click', function() {
  this.dataset.count = Number(this.dataset.count) + 1; // hisob atributda saqlanadi
});

show.addEventListener('click', function() {
  res.textContent = 'Bosildi: ' + counter.dataset.count + ' marta';
});`
    },
    {
      q: "<code>&lt;input id=\"elem\" data-length=\"5\"&gt;</code> berilgan. <code>data-length</code> atributida kiritilishi kerak bo'lgan belgilar soni saqlangan. Fokus yo'qolganda kiritilgan belgilar soni talabga mos kelmasa, bu haqda xabar chiqsin.",
      html: `<input id="elem" data-length="5" placeholder="aynan 5 ta belgi">
<p id="msg"></p>`,
      js: `let elem = document.querySelector('#elem');
let msg = document.querySelector('#msg');

elem.addEventListener('blur', function() {
  let need = Number(this.dataset.length);   // talab: 5
  if (this.value.length !== need) {         // kiritilgan uzunlik mos emasmi?
    msg.textContent = need + ' ta belgi kiriting! Siz ' + this.value.length + ' ta kiritdingiz.';
  } else {
    msg.textContent = 'To\\'g\\'ri!';
  }
});`
    },
    {
      q: "<code>&lt;input id=\"elem\" data-min=\"5\" data-max=\"10\"&gt;</code> berilgan. <code>data-min</code> va <code>data-max</code> atributlarida oraliq saqlangan. Fokus yo'qolganda kiritilgan belgilar soni shu oraliqda bo'lmasa, xabar chiqsin.",
      html: `<input id="elem" data-min="5" data-max="10" placeholder="5 dan 10 gacha belgi">
<p id="msg"></p>`,
      js: `let elem = document.querySelector('#elem');
let msg = document.querySelector('#msg');

elem.addEventListener('blur', function() {
  let min = Number(this.dataset.min);       // 5
  let max = Number(this.dataset.max);       // 10
  let len = this.value.length;              // kiritilgan belgilar soni
  if (len < min || len > max) {             // oraliqdan tashqarida
    msg.textContent = 'Belgilar soni ' + min + ' dan ' + max + ' gacha bo\\'lishi kerak';
  } else {
    msg.textContent = 'To\\'g\\'ri!';
  }
});`
    }
  ]
});

LESSONS.push({
  n: 372,
  section: "DOM: Atributlar",
  title: "Defisli atribut nomlari (camelCase)",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/data-hyphenated-names/",
  theory: `
<p>data-atribut nomida defis bo'lishi mumkin: <code>data-my-test</code>. JS da esa nuqtadan keyin defis yozib bo'lmaydi (<code>dataset.my-test</code> ayirish amali bo'lib qoladi).</p>
<p>Shuning uchun <code>dataset</code> da bunday nomlar <b>camelCase</b> uslubida yoziladi: defis olib tashlanadi, undan keyingi harf <b>katta</b> qilinadi.</p>
<table class="tbl">
  <tr><th>HTML</th><th>JavaScript</th></tr>
  <tr><td><code>data-my-test</code></td><td><code>elem.dataset.myTest</code></td></tr>
  <tr><td><code>data-product-price</code></td><td><code>elem.dataset.productPrice</code></td></tr>
</table>`,
  examples: [
    {
      title: "data-my-test → dataset.myTest",
      html: `<div id="elem" data-my-test="1000"></div>`,
      js: `let elem = document.querySelector('#elem');
console.log(elem.dataset.myTest); // '1000' — defis o'rniga katta harf`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;div id=\"elem\" data-product-price=\"1000\" data-product-amount=\"5\"&gt; mahsulot: olma &lt;/div&gt;</code> berilgan. Div bosilganda uning matni oxiriga xarid narxi (narx × miqdor) qo'shilsin.",
      html: `<div id="elem" data-product-price="1000" data-product-amount="5">mahsulot: olma</div>`,
      css: `#elem { cursor: pointer; padding: 6px; background: #fef3c7; }`,
      js: `let elem = document.querySelector('#elem');

elem.addEventListener('click', function() {
  let price = Number(this.dataset.productPrice);   // data-product-price
  let amount = Number(this.dataset.productAmount); // data-product-amount
  this.textContent += ' — jami: ' + price * amount; // 5000
});`
    }
  ]
});

LESSONS.push({
  n: 373,
  section: "DOM: Atributlar",
  title: "data-atributlarga metodlar orqali murojaat",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/data-methods/",
  theory: `
<p>data-atributlarni <code>getAttribute</code>, <code>setAttribute</code> kabi metodlar bilan ham o'qish va yozish mumkin. Bu holda atribut nomi <b>to'liq</b> yoziladi: <code>data-</code> qo'shimchasi bilan va defislar bilan (camelCase emas).</p>
<table class="tbl">
  <tr><th>dataset orqali</th><th>metod orqali</th></tr>
  <tr><td><code>elem.dataset.num</code></td><td><code>elem.getAttribute('data-num')</code></td></tr>
  <tr><td><code>elem.dataset.myNum</code></td><td><code>elem.getAttribute('data-my-num')</code></td></tr>
</table>`,
  examples: [
    {
      title: "getAttribute bilan data-atributni o'qish",
      html: `<div id="elem" data-num="1000" data-my-num="2000"></div>`,
      js: `let elem = document.querySelector('#elem');

console.log(elem.getAttribute('data-num'));    // '1000'
console.log(elem.getAttribute('data-my-num')); // '2000' — to'liq nom, defis bilan`
    }
  ],
  tasks: [
    {
      q: "Abzatslar berilgan. Ularni sikl bilan aylanib chiqib, har birining <code>data-num</code> atributiga tartib raqamini yozing. <code>setAttribute</code> metodidan foydalaning.",
      html: `<p>bir</p>
<p>ikki</p>
<p>uch</p>`,
      js: `let elems = document.querySelectorAll('p');

for (let i = 0; i < elems.length; i++) {
  elems[i].setAttribute('data-num', i + 1); // to'liq nom: 'data-num'
  console.log(elems[i].outerHTML);          // tekshiramiz: <p data-num="1">bir</p> ...
}`
    }
  ]
});

LESSONS.push({
  n: 374,
  section: "DOM: Atributlar",
  title: "CSS klasslar massivi (classList)",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/classes-array/",
  theory: `
<p><code>className</code> barcha klasslarni bitta satr qilib beradi (<code>'www ggg zzz'</code>). Bitta klassni qo'shish yoki olib tashlash uchun bu noqulay.</p>
<p>Buning uchun <code>classList</code> xossasi bor. U elementning klasslarini <b>massivga o'xshash</b> ro'yxat qilib saqlaydi:</p>
<ul>
  <li><code>elem.classList.length</code> — klasslar soni;</li>
  <li><code>elem.classList[0]</code> — birinchi klass;</li>
  <li><code>for (let cls of elem.classList)</code> — sikl bilan aylanib chiqish.</li>
</ul>
<p>Keyingi darslarda uning metodlari o'tiladi: <code>add</code>, <code>remove</code>, <code>contains</code>, <code>toggle</code>.</p>`,
  examples: [
    {
      title: "classList bilan tanishuv",
      html: `<p id="elem" class="www ggg zzz">text</p>`,
      js: `let elem = document.querySelector('#elem');

console.log(elem.className);        // 'www ggg zzz' — oddiy satr
console.log(elem.classList.length); // 3 — klasslar soni
console.log(elem.classList[0]);     // 'www' — indeks bo'yicha`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;p id=\"elem\" class=\"www ggg zzz\"&gt;&lt;/p&gt;</code> elementi berilgan. Uning klasslari sonini toping.",
      html: `<p id="elem" class="www ggg zzz"></p>`,
      js: `let elem = document.querySelector('#elem');
console.log(elem.classList.length); // 3`
    },
    {
      q: "Shu element klasslarini sikl bilan aylanib chiqing.",
      html: `<p id="elem" class="www ggg zzz"></p>`,
      js: `let elem = document.querySelector('#elem');

for (let cls of elem.classList) { // har bir klass navbat bilan
  console.log(cls);               // 'www', 'ggg', 'zzz'
}`
    }
  ]
});

LESSONS.push({
  n: 375,
  section: "DOM: Atributlar",
  title: "CSS klass qo'shish (classList.add)",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/classes-adding/",
  theory: `
<p><code>elem.classList.add('klass')</code> elementga yangi klass qo'shadi. Mavjud klasslar <b>saqlanib qoladi</b> (<code>className = '...'</code> esa hammasini almashtirib yuborardi).</p>
<p>Bir yo'la bir nechta klass qo'shish mumkin: <code>elem.classList.add('a', 'b')</code>. Klass allaqachon bor bo'lsa, u ikkinchi marta qo'shilmaydi.</p>`,
  examples: [
    {
      title: "Bosilganda klass qo'shish",
      html: `<p id="elem" class="box">Meni bosing</p>`,
      css: `.box {
  padding: 8px;
  border: 1px solid #94a3b8;
  cursor: pointer;
}
.active {
  background: #fde68a;   /* active klassi kelganda sariq fon */
  font-weight: bold;
}`,
      js: `let elem = document.querySelector('#elem');

elem.addEventListener('click', function() {
  this.classList.add('active');   // box saqlanadi, active qo'shiladi
  console.log(this.className);    // 'box active'
});`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;p id=\"elem\" class=\"www ggg zzz\"&gt;&lt;/p&gt;</code> elementi berilgan. Unga <code>xxx</code> klassini qo'shing.",
      html: `<p id="elem" class="www ggg zzz">text</p>`,
      js: `let elem = document.querySelector('#elem');
elem.classList.add('xxx');       // yangi klass qo'shildi
console.log(elem.className);     // 'www ggg zzz xxx'`
    }
  ]
});

LESSONS.push({
  n: 376,
  section: "DOM: Atributlar",
  title: "CSS klassni o'chirish (classList.remove)",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/classes-removing/",
  theory: `
<p><code>elem.classList.remove('klass')</code> elementdan berilgan klassni olib tashlaydi, qolganlari joyida qoladi.</p>
<p>Bir nechtasini birdaniga ham o'chirish mumkin: <code>elem.classList.remove('a', 'b')</code>. Bunday klass bo'lmasa, xato chiqmaydi.</p>`,
  examples: [
    {
      title: "Ogohlantirish klassini olib tashlash",
      html: `<p id="elem" class="msg error">Xato yuz berdi! (bosing)</p>`,
      css: `.msg { padding: 8px; cursor: pointer; }
.error {
  background: #fee2e2;   /* qizg'ish fon */
  color: #b91c1c;
}`,
      js: `let elem = document.querySelector('#elem');

elem.addEventListener('click', function() {
  this.classList.remove('error');    // faqat error o'chadi, msg qoladi
  this.textContent = 'Hammasi joyida';
});`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;p id=\"elem\" class=\"www ggg zzz\"&gt;&lt;/p&gt;</code> elementi berilgan. Undan <code>www</code> va <code>zzz</code> klasslarini o'chiring.",
      html: `<p id="elem" class="www ggg zzz">text</p>`,
      js: `let elem = document.querySelector('#elem');
elem.classList.remove('www', 'zzz'); // ikkalasi bir yo'la o'chiriladi
console.log(elem.className);         // 'ggg'`
    }
  ]
});

LESSONS.push({
  n: 377,
  section: "DOM: Atributlar",
  title: "CSS klassni tekshirish (classList.contains)",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/classes-checking/",
  theory: `
<p><code>elem.classList.contains('klass')</code> elementda shu klass bor-yo'qligini tekshiradi. Bor bo'lsa <code>true</code>, yo'q bo'lsa <code>false</code> qaytaradi.</p>
<p>U ko'pincha <code>if</code> ichida ishlatiladi: element holatiga qarab har xil ish bajariladi.</p>`,
  examples: [
    {
      title: "Klassga qarab qaror qabul qilish",
      html: `<p class="item done">Non olish</p>
<p class="item">Dars qilish</p>`,
      js: `let items = document.querySelectorAll('.item');

for (let item of items) {
  if (item.classList.contains('done')) {      // done klassi bormi?
    console.log(item.textContent + ' — bajarilgan');
  } else {
    console.log(item.textContent + ' — bajarilmagan');
  }
}`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;p id=\"elem\" class=\"www ggg zzz\"&gt;&lt;/p&gt;</code> elementi berilgan. Unda <code>ggg</code> klassi borligini tekshiring.",
      html: `<p id="elem" class="www ggg zzz">text</p>`,
      js: `let elem = document.querySelector('#elem');

if (elem.classList.contains('ggg')) {  // true
  console.log('ggg klassi bor');
} else {
  console.log('ggg klassi yo\\'q');
}`
    }
  ]
});

LESSONS.push({
  n: 378,
  section: "DOM: Atributlar",
  title: "CSS klassni almashtirib turish (classList.toggle)",
  url: "https://code.mu/ru/javascript/book/prime/dom/attributes/classes-toggling/",
  theory: `
<p><code>elem.classList.toggle('klass')</code> klass <b>yo'q</b> bo'lsa uni qo'shadi, <b>bor</b> bo'lsa olib tashlaydi. Ya'ni har chaqirilganda holatni teskarisiga o'zgartiradi ("yoqish/o'chirish" tugmasi kabi).</p>
<p>U <code>contains</code> + <code>add</code> + <code>remove</code> uchligini bitta qatorga almashtiradi:</p>
<p><code>if (elem.classList.contains('a')) { elem.classList.remove('a'); } else { elem.classList.add('a'); }</code><br>
↓ xuddi shu narsa:<br>
<code>elem.classList.toggle('a');</code></p>`,
  examples: [
    {
      title: "Tungi rejim tugmasi",
      html: `<div id="box">
  <p>Bu matn rejimga qarab rangini o'zgartiradi.</p>
  <button id="btn">Rejimni almashtirish</button>
</div>`,
      css: `#box {
  padding: 12px;
  border-radius: 8px;
  transition: .3s;           /* rang silliq o'zgarsin */
}
.dark {
  background: #0f172a;       /* to'q fon */
  color: #f8fafc;            /* oq yozuv */
}`,
      js: `let box = document.querySelector('#box');
let btn = document.querySelector('#btn');

btn.addEventListener('click', function() {
  box.classList.toggle('dark');                   // bor bo'lsa o'chadi, yo'q bo'lsa qo'shiladi
  console.log(box.classList.contains('dark'));    // true / false navbat bilan
});`
    }
  ],
  tasks: [
    {
      q: "Element berilgan. Unda <code>www</code> klassi bo'lmasa, uni qo'shing. Bo'lsa, olib tashlang.",
      html: `<p id="elem" class="ggg zzz">text</p>
<button id="btn">toggle('www')</button>`,
      css: `.www { background: #bbf7d0; }   /* www bor paytda yashil fon */`,
      js: `let elem = document.querySelector('#elem');
let btn = document.querySelector('#btn');

btn.addEventListener('click', function() {
  elem.classList.toggle('www');   // har bosishda qo'shiladi / olib tashlanadi
  console.log(elem.className);    // 'ggg zzz www' / 'ggg zzz'
});`,
      note: "Masalada tugma yo'q. Natijani bir necha marta ko'rish uchun <code>toggle</code> tugma bosilganda chaqiriladi. Asosiy yechim bitta qator: <code>elem.classList.toggle('www');</code>"
    }
  ]
});
