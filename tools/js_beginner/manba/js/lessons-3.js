/* Darslar 358–363: elementlar guruhi, sikldagi ishlovchilar, ishlovchilarni uzish */

LESSONS.push({
  n: 358,
  title: "Elementlar guruhini olish (querySelectorAll)",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/elements-group-getting/",
  theory: `
<p><code>querySelector</code> faqat <b>bitta</b> (birinchi) elementni oladi. <code>querySelectorAll</code> esa selektorga mos keladigan <b>barcha</b> elementlarni massivga o'xshash to'plam (<code>NodeList</code>) qilib qaytaradi.</p>
<div class="rule">To'plamning o'ziga <code>.textContent</code> yozib bo'lmaydi! Uni <b>sikl</b> bilan aylanib chiqib, har bir element bilan <b>alohida</b> ishlash kerak.</div>
<p>Buning uchun eng qulay sikl <code>for...of</code>:</p>
<p><code>for (let elem of elems) { … }</code>. Har aylanishda <code>elem</code> navbatdagi element bo'ladi.</p>`,
  examples: [
    {
      title: "Barcha .www abzatslar matnini chiqarish",
      html: `<p class="www">text1</p>
<p class="www">text2</p>
<p class="www">text3</p>`,
      js: `let elems = document.querySelectorAll('.www'); // BARCHA .www elementlar
console.log(elems);                             // NodeList(3) [...]

for (let elem of elems) {          // har bir elementni navbat bilan olamiz
  console.log(elem.textContent);   // text1, text2, text3
}`
    },
    {
      title: "Har bir abzatsga ! qo'shish",
      html: `<p class="www">text1</p>
<p class="www">text2</p>
<p class="www">text3</p>`,
      js: `let elems = document.querySelectorAll('.www');

for (let elem of elems) {
  elem.textContent = elem.textContent + '!'; // har biriga alohida '!' qo'shiladi
}`
    }
  ],
  tasks: [
    {
      q: "Abzatslar va tugma berilgan. Tugma bosilganda barcha abzatslarni topib, sikl bilan har birining matniga <code>'text'</code> yozing.",
      html: `<p>bir</p>
<p>ikki</p>
<p>uch</p>
<button id="button">Hammasiga 'text'</button>`,
      js: `let button = document.querySelector('#button');

button.addEventListener('click', function() {
  let elems = document.querySelectorAll('p'); // barcha abzatslar
  for (let elem of elems) {                   // har biri uchun
    elem.textContent = 'text';                // matnni almashtiramiz
  }
});`
    },
    {
      q: "Matnli abzatslar va tugma berilgan. Tugma bosilganda har bir abzats matni oxiriga uning tartib raqami qo'shilsin.",
      html: `<p>olma</p>
<p>nok</p>
<p>uzum</p>
<button id="button">Raqam qo'shish</button>`,
      js: `let button = document.querySelector('#button');
let elems = document.querySelectorAll('p');

button.addEventListener('click', function() {
  let i = 1;                          // hisoblagich 1 dan boshlanadi
  for (let elem of elems) {
    elem.textContent += ' ' + i;      // matn oxiriga raqam
    i++;                              // keyingi abzats uchun +1
  }
});`
    },
    {
      q: "Sonli input lar, abzats va tugma berilgan. Tugma bosilganda input lardagi sonlarni qo'shib, yig'indini abzatsga yozing.",
      html: `<input value="5">
<input value="10">
<input value="15">
<button id="button">Yig'indi</button>
<p id="result"></p>`,
      js: `let button = document.querySelector('#button');
let result = document.querySelector('#result');
let inputs = document.querySelectorAll('input');

button.addEventListener('click', function() {
  let sum = 0;                       // yig'indi 0 dan boshlanadi
  for (let input of inputs) {
    sum += Number(input.value);      // har bir input qiymatini songa aylantirib qo'shamiz
  }
  result.textContent = sum;          // 30
});`
    }
  ]
});

LESSONS.push({
  n: 359,
  title: "Sikl ichida nomli ishlovchilar",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/loop-named-handlers/",
  theory: `
<p><code>querySelectorAll</code> va sikl yordamida bitta ishlovchini <b>ko'p elementga</b> bir necha qatorda bog'lash mumkin.</p>
<p>Ishlovchi qaysi element bosilganini bilishi kerak. Buning uchun funksiya ichida <code>this</code> ishlatiladi (356–357-darslar).</p>`,
  examples: [
    {
      title: "Har bir abzatsga ishlovchi",
      html: `<p>text1</p>
<p>text2</p>
<p>text3</p>`,
      css: `p { cursor: pointer; }`,
      js: `let elems = document.querySelectorAll('p'); // barcha abzatslar

for (let elem of elems) {                   // har biriga
  elem.addEventListener('click', func);     // bitta func ni bog'laymiz
}

function func() {
  console.log(this.textContent); // bosilgan abzats matni
}`
    }
  ],
  tasks: [
    {
      q: "<code>function func() { this.value = Number(this.value) + 1; }</code> funksiyasi va input lar berilgan. Istalgan input fokusni yo'qotganda shu funksiya ishlasin.",
      html: `<input value="1">
<input value="10">
<input value="100">`,
      js: `function func() {                    // berilgan funksiya
  this.value = Number(this.value) + 1; // this — fokus yo'qotgan input
}

let inputs = document.querySelectorAll('input');
for (let input of inputs) {
  input.addEventListener('blur', func); // har bir inputga blur ishlovchisi
}`
    },
    {
      q: "Sonli abzatslar berilgan. Istalgan abzats bosilganda undagi son kvadratga ko'tarilsin.",
      html: `<p>2</p>
<p>3</p>
<p>4</p>`,
      css: `p { cursor: pointer; }`,
      js: `function square() {
  this.textContent = this.textContent ** 2; // ** — darajaga ko'tarish
}

let elems = document.querySelectorAll('p');
for (let elem of elems) {
  elem.addEventListener('click', square);
}`
    }
  ]
});

LESSONS.push({
  n: 360,
  title: "Sikl ichida anonim ishlovchilar",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/loop-anonymous-handlers/",
  theory: `
<p>Sikl ichida ishlovchi sifatida <b>anonim funksiya</b> ham ishlatish mumkin. Bu ixchamroq va funksiya faqat bitta joyda kerak bo'lsa, unga nom o'ylab topish shart emas.</p>`,
  examples: [
    {
      title: "Anonim ishlovchi sikl ichida",
      html: `<p>text1</p>
<p>text2</p>
<p>text3</p>`,
      css: `p { cursor: pointer; }`,
      js: `let elems = document.querySelectorAll('p');

for (let elem of elems) {
  elem.addEventListener('click', function() { // nomsiz funksiya
    console.log(this.textContent);            // this — bosilgan abzats
  });
}`
    }
  ],
  tasks: [
    {
      q: "Quyidagi koddagi ishlovchi funksiyani anonim qiling.",
      given: {
        html: `<div>1</div> <div>2</div> <div>3</div> <div>4</div> <div>5</div>`,
        js: `let divs = document.querySelectorAll('div');
for (let div of divs) {
  div.addEventListener('click', func);
}
function func() {
  this.textContent++;
}`
      },
      html: `<div>1</div>
<div>2</div>
<div>3</div>
<div>4</div>
<div>5</div>`,
      css: `div {
  display: inline-block;   /* divlar bir qatorda tursin */
  padding: 8px 14px;
  margin: 3px;
  background: #e0e7ff;
  cursor: pointer;
}`,
      js: `let divs = document.querySelectorAll('div');

for (let div of divs) {
  div.addEventListener('click', function() { // func o'rniga anonim funksiya
    this.textContent++;                      // ++ satrni songa aylantirib, 1 qo'shadi
  });
}`
    }
  ]
});

LESSONS.push({
  n: 361,
  title: "Hodisa ishlovchilarini uzish (removeEventListener)",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/handlers-unbinding/",
  theory: `
<p>Bog'langan ishlovchini <code>removeEventListener</code> metodi bilan <b>uzish</b> mumkin. U bog'lashdagi <b>aynan o'sha</b> parametrlarni oladi:</p>
<p><code>elem.addEventListener('click', func);</code> — bog'lash<br>
<code>elem.removeEventListener('click', func);</code> — uzish</p>
<p>Ishlovchi o'zini o'zi ham uza oladi: ichida <code>this.removeEventListener('click', func)</code> yoziladi. Shunda u faqat <b>bir marta</b> ishlaydi.</p>`,
  examples: [
    {
      title: "Oddiy ishlovchi — har bosishda ishlaydi",
      html: `<input id="button" type="submit">`,
      js: `let button = document.querySelector('#button');
button.addEventListener('click', func);

function func() {
  console.log('!!!'); // har bosishda chiqadi
}`
    },
    {
      title: "Faqat birinchi bosishda ishlaydi",
      html: `<input id="button" type="submit">`,
      js: `let button = document.querySelector('#button');
button.addEventListener('click', func);

function func() {
  console.log('!!!');                     // birinchi bosishda chiqadi
  this.removeEventListener('click', func); // so'ng o'zini uzib qo'yadi
}`,
      note: "Tugmani bir necha marta bosing: <code>!!!</code> faqat bir marta chiqadi."
    }
  ],
  tasks: [
    {
      q: "Havola va tugma berilgan. Tugma bosilganda havola matni oxiriga <code>href</code> qavs ichida qo'shilsin, lekin <b>faqat birinchi bosishda</b>.",
      html: `<a id="link" href="https://code.mu">code.mu</a>
<button id="button">href qo'shish</button>`,
      js: `let link = document.querySelector('#link');
let button = document.querySelector('#button');

button.addEventListener('click', func);

function func() {
  link.textContent += ' (' + link.href + ')'; // href ni qo'shamiz
  this.removeEventListener('click', func);    // va ishlovchini uzamiz
}`
    },
    {
      q: "Qiymati <code>1</code> bo'lgan tugma berilgan. Har bosishda qiymat 1 ga oshadi. Qiymat <code>10</code> ga yetganda ishlovchini uzing, shunda tugma boshqa javob bermaydi.",
      html: `<input id="button" type="submit" value="1">`,
      js: `let button = document.querySelector('#button');
button.addEventListener('click', func);

function func() {
  this.value = Number(this.value) + 1;        // 1 ga oshiramiz
  if (Number(this.value) === 10) {            // 10 ga yetdimi?
    this.removeEventListener('click', func);  // ha — uzamiz
  }
}`
    }
  ]
});

LESSONS.push({
  n: 362,
  title: "Sikl ichida ishlovchilarni uzish",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/loop-handlers-unbinding/",
  theory: `
<p>Har bir abzats faqat <b>o'zining birinchi</b> bosilishiga javob berishi kerak bo'lsin. Ishlovchi barcha elementlarga bog'langan, lekin uzish faqat <b>bosilgan</b> elementga tegishi kerak.</p>
<p>Buning uchun ishlovchi ichida <code>this.removeEventListener(...)</code> ishlatiladi. <code>this</code> aynan bosilgan elementni ko'rsatgani uchun boshqa elementlar ta'sirlanmaydi.</p>`,
  examples: [
    {
      title: "Har bir abzats — faqat bir marta",
      html: `<p>text1</p>
<p>text2</p>
<p>text3</p>`,
      css: `p { cursor: pointer; }`,
      js: `let elems = document.querySelectorAll('p');

for (let elem of elems) {
  elem.addEventListener('click', func);
}

function func() {
  console.log(this.textContent);          // matnni chiqaramiz
  this.removeEventListener('click', func); // faqat SHU abzatsdan uzamiz
}`
    }
  ],
  tasks: [
    {
      q: "Abzatslar berilgan. Istalganiga bosilganda uning oxiriga undov belgisi qo'shilsin. Har bir abzats uchun faqat birinchi bosishda.",
      html: `<p>Salom</p>
<p>Xayr</p>
<p>Rahmat</p>`,
      css: `p { cursor: pointer; }`,
      js: `let elems = document.querySelectorAll('p');

for (let elem of elems) {
  elem.addEventListener('click', func);
}

function func() {
  this.textContent += '!';                 // '!' qo'shamiz
  this.removeEventListener('click', func); // bu abzats endi javob bermaydi
}`
    }
  ]
});

LESSONS.push({
  n: 363,
  title: "Anonim ishlovchilarni uzish",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/anonymous-handlers-unbinding/",
  theory: `
<p>Anonim funksiyaning nomi yo'q, shuning uchun uni <code>removeEventListener</code> ga berib bo'lmaydi.</p>
<p>Yechim: funksiyaga <b>nom berish</b>, ya'ni <b>nomli funksional ifoda</b> yozish: <code>function func() { … }</code> to'g'ridan-to'g'ri <code>addEventListener</code> ichida. Bu nom faqat funksiyaning <b>ichida</b> ko'rinadi, shuning uchun funksiya o'zini o'zi uza oladi.</p>`,
  examples: [
    {
      title: "Anonim funksiya — uzib bo'lmaydi",
      html: `<p>text1</p>
<p>text2</p>`,
      css: `p { cursor: pointer; }`,
      js: `let elems = document.querySelectorAll('p');

for (let elem of elems) {
  elem.addEventListener('click', function() { // nomi yo'q
    console.log(this.textContent);
  });
}`
    },
    {
      title: "Nom berilgan funksiya o'zini uzadi",
      html: `<p>text1</p>
<p>text2</p>`,
      css: `p { cursor: pointer; }`,
      js: `let elems = document.querySelectorAll('p');

for (let elem of elems) {
  elem.addEventListener('click', function func() { // funksiyaga nom berdik
    console.log(this.textContent);
    this.removeEventListener('click', func);       // nomi orqali uzamiz
  });
}`
    }
  ],
  tasks: [
    {
      q: "<code>ul</code> ro'yxati berilgan, har bir <code>li</code> ichida son bor. Istalgan <code>li</code> bosilganda undagi son bittaga oshsin.",
      html: `<ul>
  <li>1</li>
  <li>5</li>
  <li>8</li>
</ul>`,
      css: `li { cursor: pointer; padding: 2px 0; }`,
      js: `let items = document.querySelectorAll('li'); // barcha li lar

for (let item of items) {
  item.addEventListener('click', function() {
    this.textContent = Number(this.textContent) + 1; // son +1
  });
}`
    },
    {
      q: "1-mashqni o'zgartiring: har bir <code>li</code> qiymatini faqat <b>birinchi</b> bosishda oshirsin.",
      html: `<ul>
  <li>1</li>
  <li>5</li>
  <li>8</li>
</ul>`,
      css: `li { cursor: pointer; padding: 2px 0; }`,
      js: `let items = document.querySelectorAll('li');

for (let item of items) {
  item.addEventListener('click', function func() {   // nomli funksional ifoda
    this.textContent = Number(this.textContent) + 1;
    this.removeEventListener('click', func);         // birinchi bosishdan keyin uzamiz
  });
}`
    },
    {
      q: "2-mashqni o'zgartiring: har bir <code>li</code> qiymatini faqat u <code>10</code> dan kichik bo'lsa oshirsin.",
      html: `<ul>
  <li>1</li>
  <li>9</li>
  <li>10</li>
  <li>15</li>
</ul>`,
      css: `li { cursor: pointer; padding: 2px 0; }`,
      js: `let items = document.querySelectorAll('li');

for (let item of items) {
  item.addEventListener('click', function func() {
    let num = Number(this.textContent);   // joriy son
    if (num < 10) {                       // faqat 10 dan kichik bo'lsa
      this.textContent = num + 1;         // oshiramiz
    }
    this.removeEventListener('click', func); // 2-mashqdagidek: faqat birinchi bosish
  });
}`,
      note: "Natijada 1 → 2 va 9 → 10 bo'ladi, 10 va 15 esa o'zgarmaydi. Har bir <code>li</code> faqat bir marta javob beradi."
    }
  ]
});
