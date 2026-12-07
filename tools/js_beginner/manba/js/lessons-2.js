/* Darslar 348–357: matn, HTML, atributlar, inputlar, fokus, istisnolar, zanjirlar, this */

LESSONS.push({
  n: 348,
  title: "Element matni (textContent)",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/element-text/",
  theory: `
<p><code>textContent</code> xossasi elementning <b>matnini</b> saqlaydi.</p>
<ul>
  <li><b>O'qish:</b> <code>elem.textContent</code> teg ichidagi matnni qaytaradi.</li>
  <li><b>Yozish:</b> <code>elem.textContent = 'yangi'</code> eski matnni o'chirib, o'rniga yangisini qo'yadi.</li>
</ul>
<div class="warn"><code>textContent</code> har doim <b>satr</b> (string) qaytaradi. Abzatsdagi <code>5</code> soni aslida <code>'5'</code> satri. Hisoblashdan oldin uni <code>Number(...)</code> yoki <code>+</code> bilan songa aylantiring, aks holda <code>'5' + 1 = '51'</code> bo'ladi.</div>`,
  examples: [
    {
      title: "Matnni o'qish va yozish",
      html: `<p id="elem">text</p>`,
      js: `let elem = document.querySelector('#elem'); // abzatsni olamiz

console.log(elem.textContent); // o'qish: 'text'
elem.textContent = '!!!';      // yozish: abzats matni endi '!!!'`
    }
  ],
  tasks: [
    {
      q: "Abzats va tugma berilgan. Tugma bosilganda abzats matnini o'qib, konsolga chiqaring.",
      html: `<p id="elem">Men abzats matniman</p>
<button id="button">O'qish</button>`,
      js: `let elem = document.querySelector('#elem');     // abzats
let button = document.querySelector('#button'); // tugma

button.addEventListener('click', function() {   // bosilganda:
  console.log(elem.textContent);                // abzats matnini chiqaramiz
});`
    },
    {
      q: "Abzats va tugma berilgan. Tugma bosilganda abzatsga yangi matn yozing.",
      html: `<p id="elem">Eski matn</p>
<button id="button">Yozish</button>`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  elem.textContent = 'Yangi matn'; // eski matn o'rniga yangisi yoziladi
});`
    },
    {
      q: "Ichida sonlar bo'lgan ikki abzats va tugma berilgan. Tugma bosilganda shu sonlarning yig'indisini ekranga chiqaring.",
      html: `<p id="elem1">12</p>
<p id="elem2">30</p>
<button id="button">Yig'indi</button>
<p id="result"></p>   <!-- natija shu yerga chiqadi -->`,
      js: `let elem1 = document.querySelector('#elem1');
let elem2 = document.querySelector('#elem2');
let button = document.querySelector('#button');
let result = document.querySelector('#result');

button.addEventListener('click', function() {
  let num1 = Number(elem1.textContent); // '12' satrini 12 soniga aylantiramiz
  let num2 = Number(elem2.textContent); // '30' -> 30
  result.textContent = num1 + num2;     // 42 ni sahifaga yozamiz
});`,
      note: "<code>Number</code> ishlatilmasa, <code>'12' + '30'</code> satrlar yopishib, <code>'1230'</code> chiqadi."
    },
    {
      q: "Sonli uchta abzats, div va tugma berilgan. Tugma bosilganda abzatslardagi sonlar yig'indisini div matniga yozing.",
      html: `<p id="elem1">1</p>
<p id="elem2">2</p>
<p id="elem3">3</p>
<div id="div">yig'indi shu yerga yoziladi</div>
<button id="button">Hisoblash</button>`,
      css: `#div {
  border: 1px dashed #94a3b8;   /* div chegarasi ko'rinsin */
  padding: 6px;
  margin: 6px 0;
}`,
      js: `let elem1 = document.querySelector('#elem1');
let elem2 = document.querySelector('#elem2');
let elem3 = document.querySelector('#elem3');
let div = document.querySelector('#div');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  let sum = Number(elem1.textContent)   // 1
          + Number(elem2.textContent)   // + 2
          + Number(elem3.textContent);  // + 3
  div.textContent = sum;                // divga 6 yoziladi
});`
    },
    {
      q: "Ichida son bo'lgan abzats va tugma berilgan. Tugma bosilganda sonni 1 ga oshirib, abzatsga qayta yozing.",
      html: `<p id="elem">1</p>
<button id="button">+1</button>`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  elem.textContent = Number(elem.textContent) + 1; // o'qiymiz, 1 qo'shamiz, qaytarib yozamiz
});`
    },
    {
      q: "Matnli abzats va tugma berilgan. Tugma bosilganda abzats matni oxiriga <code>!</code> qo'shing.",
      html: `<p id="elem">Salom</p>
<button id="button">! qo'shish</button>`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  elem.textContent = elem.textContent + '!'; // eski matn + '!'
  // qisqa yozuvi: elem.textContent += '!';
});`
    }
  ]
});

LESSONS.push({
  n: 349,
  title: "Elementning HTML kodi (innerHTML)",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/element-html/",
  theory: `
<p><code>innerHTML</code> xossasi teg ichidagi <b>HTML kodni</b> saqlaydi, ichki teglari bilan birga.</p>
<table class="tbl">
  <tr><th></th><th><code>textContent</code></th><th><code>innerHTML</code></th></tr>
  <tr><td>O'qiganda</td><td>faqat matn: <code>text</code></td><td>teglari bilan: <code>&lt;b&gt;text&lt;/b&gt;</code></td></tr>
  <tr><td>Yozganda</td><td>teglar <b>oddiy matn</b> bo'lib ko'rinadi</td><td>teglar <b>ishlaydi</b> (brauzer ularni HTML deb o'qiydi)</td></tr>
</table>
<div class="warn">Foydalanuvchi kiritgan matnni <code>innerHTML</code> ga yozmang, chunki u ichiga zararli kod yozib qo'yishi mumkin. Oddiy matn uchun <code>textContent</code> xavfsizroq.</div>`,
  examples: [
    {
      title: "HTML kodni o'qish va yozish",
      html: `<p id="elem"><b>text</b></p>`,
      js: `let elem = document.querySelector('#elem');

console.log(elem.innerHTML);  // '<b>text</b>' — teglari bilan
elem.innerHTML = '<i>!!!</i>'; // <i> tegi ishlaydi — yozuv qiya bo'ladi`
    },
    {
      title: "textContent va innerHTML farqi",
      html: `<p id="a"></p>
<p id="b"></p>`,
      js: `let a = document.querySelector('#a');
let b = document.querySelector('#b');

a.textContent = '<b>qalin?</b>'; // teglar oddiy belgilar bo'lib ko'rinadi
b.innerHTML   = '<b>qalin!</b>'; // teg ishlaydi, matn qalin bo'ladi`
    }
  ],
  tasks: [
    {
      q: "Abzats va tugma berilgan. Tugma bosilganda abzatsning HTML kodini o'qib, konsolga chiqaring.",
      html: `<p id="elem">Oddiy va <b>qalin</b> va <i>qiya</i> matn</p>
<button id="button">HTML ni o'qish</button>`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  console.log(elem.innerHTML); // ichki teglar bilan birga chiqadi
});`
    },
    {
      q: "Abzats va tugma berilgan. Tugma bosilganda abzatsga <b>qalin</b> bo'lib ko'rinadigan yangi matn yozing.",
      html: `<p id="elem">Eski matn</p>
<button id="button">Qalin matn yozish</button>`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  elem.innerHTML = '<b>Yangi qalin matn</b>'; // <b> tegi tufayli qalin
});`
    }
  ]
});

LESSONS.push({
  n: 350,
  title: "Teg atributlari — xossa sifatida",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/attributes-via-properties/",
  theory: `
<p>HTML tegning har bir atributiga DOM elementda <b>xuddi shu nomdagi xossa</b> mos keladi:</p>
<table class="tbl">
  <tr><th>HTML atribut</th><th>JS xossa</th></tr>
  <tr><td><code>id="elem"</code></td><td><code>elem.id</code></td></tr>
  <tr><td><code>type="text"</code></td><td><code>elem.type</code></td></tr>
  <tr><td><code>href="…"</code></td><td><code>link.href</code></td></tr>
  <tr><td><code>src="…"</code></td><td><code>img.src</code></td></tr>
  <tr><td><code>width="300"</code></td><td><code>img.width</code></td></tr>
</table>
<p>Xossani o'qisak, atribut qiymatini olamiz. Xossaga yozsak, atribut o'zgaradi va sahifa ham darhol yangilanadi.</p>
<div class="tip"><code>link.href</code> va <code>img.src</code> doim <b>to'liq manzil</b>ni qaytaradi (masalan <code>file:///D:/.../img/rasm1.svg</code>). HTML da qisqa yozilgan bo'lsa ham shunday.</div>`,
  examples: [
    {
      title: "id va type ni o'qish, type ni o'zgartirish",
      html: `<input id="elem" type="text">`,
      js: `let elem = document.querySelector('#elem');

console.log(elem.id);    // 'elem'
console.log(elem.type);  // 'text'
elem.type = 'submit';    // matn maydoni tugmaga aylanadi!`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;input id=\"elem\" type=\"email\"&gt;</code> va tugma berilgan. Tugma bosilganda input ning <code>type</code> atributini ekranga chiqaring.",
      html: `<input id="elem" type="email">
<button id="button">type ni ko'rsat</button>
<p id="result"></p>`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');
let result = document.querySelector('#result');

button.addEventListener('click', function() {
  result.textContent = elem.type; // 'email'
});`
    },
    {
      q: "<code>&lt;input id=\"elem\" type=\"email\"&gt;</code> va tugma berilgan. Tugma bosilganda <code>type</code> atributiga <code>'submit'</code> yozing.",
      html: `<input id="elem" type="email">
<button id="button">submit ga aylantirish</button>`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  elem.type = 'submit'; // input tugma ko'rinishiga o'tadi
});`
    },
    {
      q: "Havola (<code>a</code> tegi), tugma va abzats berilgan. Tugma bosilganda havolaning <code>href</code> ini abzatsga chiqaring.",
      html: `<a id="link" href="https://code.mu">code.mu sayti</a>
<button id="button">href ni ko'rsat</button>
<p id="result"></p>`,
      js: `let link = document.querySelector('#link');
let button = document.querySelector('#button');
let result = document.querySelector('#result');

button.addEventListener('click', function() {
  result.textContent = link.href; // havola manzili abzatsga yoziladi
});`
    },
    {
      q: "Havola va tugma berilgan. Tugma bosilganda havola matni oxiriga uning <code>href</code> ini qavs ichida qo'shing.",
      html: `<a id="link" href="https://code.mu">code.mu sayti</a>
<button id="button">href ni qo'shish</button>`,
      js: `let link = document.querySelector('#link');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  link.textContent += ' (' + link.href + ')'; // matn + ' (manzil)'
});`
    },
    {
      q: "Rasm (<code>img</code>), tugma va abzats berilgan. Tugma bosilganda rasmning <code>src</code> yo'lini abzatsga yozing.",
      html: `<img id="image" src="img/rasm1.svg">
<br>
<button id="button">src ni ko'rsat</button>
<p id="result"></p>`,
      js: `let image = document.querySelector('#image');
let button = document.querySelector('#button');
let result = document.querySelector('#result');

button.addEventListener('click', function() {
  result.textContent = image.src; // rasmning to'liq manzili
});`
    },
    {
      q: "Rasm va tugma berilgan. Tugma bosilganda <code>width</code> atributiga 300 yozing.",
      html: `<img id="image" src="img/rasm1.svg">
<br>
<button id="button">kenglik = 300</button>`,
      js: `let image = document.querySelector('#image');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  image.width = 300; // rasm kengligi 300px bo'ladi
});`
    },
    {
      q: "Rasm va tugma berilgan, rasmning kengligi oldindan berilgan. Tugma bosilganda kenglikni 2 baravar oshiring.",
      html: `<img id="image" src="img/rasm1.svg" width="80">
<br>
<button id="button">2 baravar kattalashtirish</button>`,
      js: `let image = document.querySelector('#image');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  image.width = image.width * 2; // width son qaytaradi: 80 -> 160 -> 320 ...
});`
    },
    {
      q: "<code>img</code> tegi va ikki tugma berilgan, ikki xil rasm bor. Birinchi tugma <code>src</code> ga birinchi rasmni, ikkinchi tugma ikkinchi rasmni yozsin.",
      html: `<img id="image" src="img/rasm1.svg">
<br>
<button id="button1">1-rasm</button>
<button id="button2">2-rasm</button>`,
      js: `let image = document.querySelector('#image');
let button1 = document.querySelector('#button1');
let button2 = document.querySelector('#button2');

button1.addEventListener('click', function() {
  image.src = 'img/rasm1.svg'; // birinchi rasmni qo'yamiz
});
button2.addEventListener('click', function() {
  image.src = 'img/rasm2.svg'; // ikkinchi rasmni qo'yamiz
});`
    }
  ]
});

LESSONS.push({
  n: 351,
  title: "Matn maydonlari bilan ishlash (value)",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/text-fields/",
  theory: `
<p><code>&lt;input&gt;</code> tegi <b>matn maydoni</b> hosil qiladi. Uning <code>value</code> atributi sahifa ochilgandagi <b>boshlang'ich</b> matnni belgilaydi.</p>
<p>Foydalanuvchi maydondagi matnni o'zgartirishi mumkin. Shuning uchun JS da <code>elem.value</code> xossasi doim maydonning <b>joriy</b> matnini saqlaydi.</p>
<div class="rule">Inputlar uchun <code>value</code> ishlatiladi, <code>textContent</code> emas! <code>textContent</code> input da doim bo'sh bo'ladi.</div>
<div class="warn"><code>value</code> ham doim <b>satr</b> qaytaradi. Hisoblashdan oldin <code>Number(...)</code> qiling.</div>`,
  examples: [
    {
      title: "Input qiymatini o'qish va yozish",
      html: `<input>                       <!-- bo'sh maydon -->
<input value="text">          <!-- boshlang'ich matni bor -->
<input id="elem" value="text">`,
      js: `let elem = document.querySelector('#elem');

console.log(elem.value);  // 'text' — joriy qiymat
elem.value = 'new text';  // maydonga yangi matn yozamiz`
    }
  ],
  tasks: [
    {
      q: "Input va tugma berilgan. Tugma bosilganda input ga biror matn yozing.",
      html: `<input id="elem">
<button id="button">Yozish</button>`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  elem.value = 'Salom!'; // inputga matn yozildi
});`
    },
    {
      q: "Input, abzats va tugma berilgan. Tugma bosilganda input dagi matnni abzatsga yozing.",
      html: `<input id="elem" placeholder="matn yozing">
<button id="button">Ko'chirish</button>
<p id="result"></p>`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');
let result = document.querySelector('#result');

button.addEventListener('click', function() {
  result.textContent = elem.value; // input -> abzats
});`
    },
    {
      q: "Ikki input va tugma berilgan. Foydalanuvchi birinchi input ga son yozadi. Tugma bosilganda uning kvadratini ikkinchi input ga yozing.",
      html: `<input id="elem1" placeholder="son">
<input id="elem2" placeholder="kvadrati">
<button id="button">Kvadrat</button>`,
      js: `let elem1 = document.querySelector('#elem1');
let elem2 = document.querySelector('#elem2');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  let num = Number(elem1.value); // satr -> son
  elem2.value = num * num;       // kvadratni 2-inputga yozamiz
});`
    },
    {
      q: "Ikki input va tugma berilgan. Tugma bosilganda input lardagi qiymatlarni almashtiring. Kod istalgan qiymatlar bilan ishlashi kerak.",
      html: `<input id="elem1" value="olma">
<input id="elem2" value="nok">
<button id="button">Almashtirish</button>`,
      js: `let elem1 = document.querySelector('#elem1');
let elem2 = document.querySelector('#elem2');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  let temp = elem1.value;     // 1-qiymatni vaqtincha saqlab qo'yamiz
  elem1.value = elem2.value;  // 1-ga 2-ning qiymatini yozamiz
  elem2.value = temp;         // 2-ga saqlangan eski 1-qiymatni yozamiz
});`,
      note: "Vaqtinchalik <code>temp</code> o'zgaruvchisi kerak, aks holda birinchi qiymat yo'qolib ketadi."
    },
    {
      q: "Beshta input, abzats va tugma berilgan. Input larga sonlar yoziladi. Tugma bosilganda ularning o'rta arifmetigini abzatsga yozing.",
      html: `<input id="i1" value="2">
<input id="i2" value="4">
<input id="i3" value="6">
<input id="i4" value="8">
<input id="i5" value="10">
<button id="button">O'rtacha</button>
<p id="result"></p>`,
      js: `let i1 = document.querySelector('#i1');
let i2 = document.querySelector('#i2');
let i3 = document.querySelector('#i3');
let i4 = document.querySelector('#i4');
let i5 = document.querySelector('#i5');
let button = document.querySelector('#button');
let result = document.querySelector('#result');

button.addEventListener('click', function() {
  let sum = Number(i1.value) + Number(i2.value) + Number(i3.value)
          + Number(i4.value) + Number(i5.value); // hammasini qo'shamiz
  result.textContent = sum / 5;                  // 5 ga bo'lamiz — o'rtacha
});`
    }
  ]
});

LESSONS.push({
  n: 352,
  title: "Matn maydonlarining fokusi (focus va blur)",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/text-fields-focus/",
  theory: `
<p>Foydalanuvchi input ichiga bosganda unda miltillovchi kursor paydo bo'ladi. Shunda input <b>fokusda</b> deyiladi: klaviaturadan yozilgan harflar shu inputga tushadi. Boshqa joy bosilsa, fokus yo'qoladi.</p>
<table class="tbl">
  <tr><th>Hodisa</th><th>Qachon</th></tr>
  <tr><td><code>focus</code></td><td>input fokusni <b>oldi</b> (ichiga bosildi)</td></tr>
  <tr><td><code>blur</code></td><td>input fokusni <b>yo'qotdi</b> (boshqa joy bosildi)</td></tr>
</table>
<div class="tip"><code>blur</code> "kiritib bo'ldim" degan ma'noni bildiradi. Shuning uchun kiritilgan qiymatni tekshirish va qayta ishlash uchun juda qulay.</div>`,
  examples: [
    {
      title: "Fokus olinganda qiymatni chiqarish",
      html: `<input id="elem" value="text">`,
      js: `let elem = document.querySelector('#elem');

elem.addEventListener('focus', function() { // input ichiga bosilganda
  console.log(elem.value);                  // joriy matnini chiqaramiz
});`
    }
  ],
  tasks: [
    {
      q: "Input berilgan. Fokus olinganda unga <code>1</code>, fokus yo'qolganda <code>2</code> yozilsin.",
      html: `<input id="elem">`,
      js: `let elem = document.querySelector('#elem');

elem.addEventListener('focus', function() { // fokus olindi
  elem.value = 1;
});
elem.addEventListener('blur', function() {  // fokus yo'qoldi
  elem.value = 2;
});`
    },
    {
      q: "Input ga son kiritiladi. Fokus yo'qolganda shu sonning kvadratini ekranga chiqaring.",
      html: `<input id="elem" placeholder="son yozing va tashqariga bosing">
<p id="result"></p>`,
      js: `let elem = document.querySelector('#elem');
let result = document.querySelector('#result');

elem.addEventListener('blur', function() {
  let num = Number(elem.value);   // satr -> son
  result.textContent = num * num; // kvadratini abzatsga
});`
    },
    {
      q: "Input da boshlang'ich matn bor. Fokus olinganda input ichini tozalang.",
      html: `<input id="elem" value="Bu matn o'chadi">`,
      js: `let elem = document.querySelector('#elem');

elem.addEventListener('focus', function() {
  elem.value = ''; // bo'sh satr yozamiz — maydon tozalanadi
});`
    }
  ]
});

LESSONS.push({
  n: 353,
  title: "Istisno atributlar (className, htmlFor)",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/exception-attributes/",
  theory: `
<p>Ba'zi atributlarning xossa nomi atribut nomidan <b>farq qiladi</b>. Sababi: <code>class</code> va <code>for</code> JavaScript da band (zahiralangan) so'zlar.</p>
<table class="tbl">
  <tr><th>HTML atribut</th><th>JS xossa</th></tr>
  <tr><td><code>class</code></td><td><code>elem.className</code></td></tr>
  <tr><td><code>for</code> (label da)</td><td><code>elem.htmlFor</code></td></tr>
</table>
<p><code>className</code> barcha klasslarni bitta <b>satr</b> qilib qaytaradi, masalan <code>'aaa bbb'</code>.</p>`,
  examples: [
    {
      title: "className bilan klasslarni o'qish",
      html: `<input id="elem" class="aaa bbb">`,
      js: `let elem = document.querySelector('#elem');

console.log(elem.className); // 'aaa bbb'
console.log(elem.class);     // undefined — bunday xossa yo'q!`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;div id=\"elem\" class=\"content no-gap\"&gt;&lt;/div&gt;</code> va tugma berilgan. Tugma bosilganda div ning <code>class</code> atributini o'qib, ekranga chiqaring.",
      html: `<div id="elem" class="content no-gap"></div>
<button id="button">class ni o'qish</button>
<p id="result"></p>`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');
let result = document.querySelector('#result');

button.addEventListener('click', function() {
  result.textContent = elem.className; // 'content no-gap'
});`
    },
    {
      q: "<code>&lt;div id=\"elem\"&gt;&lt;/div&gt;</code> va tugma berilgan. Tugma bosilganda div ning <code>class</code> atributiga biror CSS klass yozing.",
      html: `<div id="elem">Men divman</div>
<button id="button">Klass berish</button>`,
      css: `/* JS beradigan klass uchun stil */
.active {
  background: #fde68a;     /* sariq fon */
  padding: 8px;
  font-weight: bold;       /* qalin yozuv */
}`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  elem.className = 'active'; // div ga "active" klassi yoziladi va CSS ishlaydi
});`
    },
    {
      q: "<code>&lt;div id=\"elem\" class=\"aaa bbb ccc\"&gt;&lt;/div&gt;</code> va tugma berilgan. Tugma bosilganda div ning CSS klasslari massivini oling.",
      html: `<div id="elem" class="aaa bbb ccc"></div>
<button id="button">Massiv olish</button>`,
      js: `let elem = document.querySelector('#elem');
let button = document.querySelector('#button');

button.addEventListener('click', function() {
  let classes = elem.className.split(' '); // satrni bo'sh joy bo'yicha bo'lamiz
  console.log(classes);                    // ['aaa', 'bbb', 'ccc']
});`
    }
  ]
});

LESSONS.push({
  n: 354,
  title: "Metod va xossalar zanjiri",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/chaining/",
  theory: `
<p>Elementni avval o'zgaruvchiga yozish shart emas. Nuqtalar orqali <b>zanjir</b> qilib yozish mumkin:</p>
<p><code>document.querySelector('#elem').value</code></p>
<p>Bu yerda <code>querySelector</code> elementni qaytaradi va shu zahoti uning <code>.value</code> xossasiga murojaat qilinadi. Shu yo'l bilan xossaga yozish ham mumkin.</p>`,
  examples: [
    {
      title: "O'zgaruvchi bilan va zanjir bilan",
      html: `<input id="elem" value="text">`,
      js: `// 1-usul: o'zgaruvchi orqali
let elem = document.querySelector('#elem');
console.log(elem.value);                              // 'text'

// 2-usul: zanjir orqali (o'zgaruvchisiz)
console.log(document.querySelector('#elem').value);  // 'text'

// zanjir orqali yozish ham mumkin
document.querySelector('#elem').value = 'www';`
    }
  ],
  tasks: [
    {
      q: "Quyidagi kodni <code>image</code> o'zgaruvchisisiz, zanjir yordamida qayta yozing.",
      given: {
        html: `<img id="image" src="img/rasm1.svg">`,
        js: `let image = document.querySelector('#image');
console.log(image.src);`
      },
      html: `<img id="image" src="img/rasm1.svg">`,
      js: `// o'zgaruvchi kerak emas: element olinadi va darhol .src o'qiladi
console.log(document.querySelector('#image').src);`
    }
  ]
});

LESSONS.push({
  n: 355,
  title: "Zanjirlarning afzallik va kamchiliklari",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/chaining-advantages/",
  theory: `
<p>Zanjir kodni qisqartiradi, lekin ko'pincha <b>o'zgaruvchi qulayroq</b>. Element bilan bir necha marta ishlash kerak bo'lsa, o'zgaruvchi yaxshiroq.</p>
<ul>
  <li><b>Tezlik:</b> <code>querySelector</code> nisbatan sekin amal. Zanjirda brauzer har safar sahifani <b>qaytadan qidiradi</b>, hatto element bir xil bo'lsa ham. O'zgaruvchida havola tayyor turadi, qayta qidirish yo'q.</li>
  <li><b>O'qilishi:</b> takrorlangan uzun zanjirlarni o'qish qiyin.</li>
  <li><b>O'zgartirish:</b> <code>id</code> o'zgarsa, zanjirda uni hamma joyda to'g'rilash kerak. O'zgaruvchida esa faqat bitta joyda.</li>
</ul>
<div class="rule">Element bir martadan ko'p ishlatilsa, uni o'zgaruvchiga oling.</div>`,
  examples: [
    {
      title: "Bir xil natija, lekin o'zgaruvchi yaxshiroq",
      html: `<input id="elem" value="text">`,
      js: `// YAXSHI: querySelector bir marta ishlaydi
let elem = document.querySelector('#elem');
elem.value = 'www';
elem.type = 'submit';

// YOMON: har qatorda sahifa qaytadan qidiriladi
// document.querySelector('#elem').value = 'www';
// document.querySelector('#elem').type = 'submit';`
    }
  ],
  tasks: [
    {
      q: "Quyidagi kodning kamchiliklarini ko'rsating va tuzating.",
      given: {
        html: `<img id="image" src="img/rasm1.svg" width="300" height="500">`,
        js: `console.log(document.querySelector('#image').src);
console.log(document.querySelector('#image').width);
console.log(document.querySelector('#image').height);`
      },
      html: `<img id="image" src="img/rasm1.svg" width="300" height="500">`,
      js: `let image = document.querySelector('#image'); // element BIR marta qidiriladi

console.log(image.src);     // keyin tayyor havoladan
console.log(image.width);   // foydalanamiz —
console.log(image.height);  // qayta qidirish yo'q`,
      note: "<b>Kamchiliklari:</b> 1) <code>querySelector</code> 3 marta chaqirilgan, sahifa 3 marta qidiriladi (sekin). 2) <code>'#image'</code> 3 joyda takrorlangan, id o'zgarsa 3 joyni to'g'rilash kerak. 3) Kod uzun va o'qish qiyin."
    }
  ]
});

LESSONS.push({
  n: 356,
  title: "this obyekti",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/this/",
  theory: `
<p>Hodisa ishlovchisi ichida <code>this</code> maxsus so'zi <b>hodisa sodir bo'lgan elementga</b> havola bo'ladi.</p>
<p>Masalan, ishlovchi input ning <code>blur</code> hodisasiga bog'langan bo'lsa, funksiya ichidagi <code>this</code> aynan shu input bo'ladi.</p>
<div class="tip"><code>this</code> hodisa sodir bo'lgan elementning <b>o'zi</b> bilan biror ish qilish kerak bo'lganda qulay. Masalan: bosilgan tugma matnini o'zgartirish.</div>
<div class="warn"><code>this</code> faqat oddiy <code>function</code> ichida elementni ko'rsatadi. Strelkali funksiya <code>() =&gt; {}</code> ichida esa u elementga teng bo'lmaydi (365-darsdagi 5-mashqqa qarang).</div>`,
  examples: [
    {
      title: "this — hodisa sodir bo'lgan element",
      html: `<input id="elem" value="text">
<p>(input ichiga bosing, keyin tashqariga bosing)</p>`,
      js: `let elem = document.querySelector('#elem');
elem.addEventListener('blur', func);

function func() {
  console.log(this);        // bizning input — this shu elementga havola
  console.log(this.value);  // uning value atributi
  this.value = '!!!';       // this orqali qiymatni o'zgartiramiz
}`
    },
    {
      title: "Anonim funksiya bilan ham xuddi shunday",
      html: `<input id="elem" value="text">`,
      js: `let elem = document.querySelector('#elem');

elem.addEventListener('blur', function() {
  this.value = '!!!'; // this === elem
});`
    }
  ],
  tasks: [
    {
      q: "Input berilgan. Fokus olinganda unga <code>1</code>, fokus yo'qolganda <code>2</code> yozilsin. Input ga ishlovchi ichida <code>this</code> orqali murojaat qiling.",
      html: `<input id="elem">`,
      js: `let elem = document.querySelector('#elem');

elem.addEventListener('focus', function() {
  this.value = 1; // this — fokus olgan input
});
elem.addEventListener('blur', function() {
  this.value = 2; // this — fokusini yo'qotgan input
});`
    },
    {
      q: "Qiymati <code>1</code> bo'lgan tugma berilgan. Har bosishda tugma qiymati bittaga oshsin.",
      html: `<input id="button" type="submit" value="1">`,
      js: `let button = document.querySelector('#button');

button.addEventListener('click', function() {
  this.value = Number(this.value) + 1; // tugmaning o'z value si 1 ga oshadi
});`
    }
  ]
});

LESSONS.push({
  n: 357,
  title: "this ning afzalligi",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/this-advantage/",
  theory: `
<p>Element bitta bo'lsa, <code>this</code> va o'zgaruvchi bir xil narsa: <code>elem === this</code> natijasi <code>true</code>.</p>
<p><code>this</code> ning haqiqiy kuchi <b>bitta funksiya bir nechta elementga</b> bog'langanda ko'rinadi. Funksiya bitta, lekin uning ichidagi <code>this</code> har safar <b>aynan bosilgan</b> elementni ko'rsatadi.</p>`,
  examples: [
    {
      title: "Bitta element: elem === this",
      html: `<input id="elem" type="submit" value="bosing">`,
      js: `let elem = document.querySelector('#elem');
elem.addEventListener('click', func);

function func() {
  console.log(elem === this); // true — ikkalasi bitta elementni ko'rsatadi
}`
    },
    {
      title: "Uch tugma — bitta funksiya",
      html: `<input id="button1" type="submit" value="text1">
<input id="button2" type="submit" value="text2">
<input id="button3" type="submit" value="text3">`,
      js: `let button1 = document.querySelector('#button1');
let button2 = document.querySelector('#button2');
let button3 = document.querySelector('#button3');

button1.addEventListener('click', func); // uchalasiga
button2.addEventListener('click', func); // bitta func
button3.addEventListener('click', func);

function func() {
  console.log(this.value); // qaysi tugma bosilsa, o'shaning value si chiqadi
}`
    }
  ],
  tasks: [
    {
      q: "Matnli 5 ta abzats berilgan. Istalgan abzats bosilganda uning matni oxiriga undov belgisi qo'shilsin.",
      html: `<p id="p1">Birinchi</p>
<p id="p2">Ikkinchi</p>
<p id="p3">Uchinchi</p>
<p id="p4">To'rtinchi</p>
<p id="p5">Beshinchi</p>`,
      css: `p { cursor: pointer; }          /* bosiladigan ko'rinish */
p:hover { color: #2563eb; }     /* ustiga kelganda ko'k */`,
      js: `function func() {
  this.textContent += '!'; // aynan bosilgan abzatsga '!' qo'shiladi
}

document.querySelector('#p1').addEventListener('click', func); // har bir abzatsga
document.querySelector('#p2').addEventListener('click', func); // bitta func
document.querySelector('#p3').addEventListener('click', func);
document.querySelector('#p4').addEventListener('click', func);
document.querySelector('#p5').addEventListener('click', func);`,
      note: "Bu yerda zanjir ishlatildi, chunki har bir element faqat <b>bir marta</b> kerak. Keyingi darsda <code>querySelectorAll</code> va sikl bilan bundan ham qisqa yoziladi."
    },
    {
      q: "Ichida son bo'lgan 3 ta input berilgan. Istalgan input fokusni yo'qotganda undagi son kvadratga ko'tarilsin.",
      html: `<input id="i1" value="2">
<input id="i2" value="3">
<input id="i3" value="4">`,
      js: `function func() {
  this.value = this.value * this.value; // fokus yo'qotgan input dagi son kvadratga
}

document.querySelector('#i1').addEventListener('blur', func);
document.querySelector('#i2').addEventListener('blur', func);
document.querySelector('#i3').addEventListener('blur', func);`,
      note: "<code>*</code> amali satrlarni o'zi songa aylantiradi, shuning uchun bu yerda <code>Number</code> shart emas. <code>+</code> amalida esa shart!"
    }
  ]
});
