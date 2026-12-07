/* Darslar 339–347: kirish, DOM elementlari, elementni olish, hodisalar */

LESSONS.push({
  n: 339,
  title: "DOM bilan ishlashga kirish",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/intro/",
  theory: `
<p>Oldingi darslarda JavaScript tilining o'zi o'rganildi: o'zgaruvchilar, shartlar, sikllar, funksiyalar. Endi JavaScript asosan <b>nima uchun ishlatilishini</b> ko'ramiz. U HTML sahifadagi elementlarni o'zgartiradi va foydalanuvchi harakatlariga (bosish, yozish, sichqonchani olib borish) javob beradi.</p>
<p><b>DOM</b> (Document Object Model) shunday ishlaydi: brauzer HTML kodni o'qib, uni JavaScript bilan ishlash mumkin bo'lgan <b>obyektlar daraxtiga</b> aylantiradi. Har bir teg shu daraxtning bitta tuguni bo'ladi.</p>
<div class="rule"><b>Asosiy qoida:</b> JavaScript kodi o'zi murojaat qiladigan HTML teglardan <b>pastda</b> yoziladi, odatda <code>&lt;/body&gt;</code> yopilishidan oldin.</div>
<p>Nega shunday? Brauzer sahifani <b>yuqoridan pastga</b> qatorma-qator o'qiydi. Skript yuqorida tursa, u ishga tushgan paytda pastdagi teglar hali yaratilmagan bo'ladi. Shuning uchun JavaScript ularni topa olmaydi va natija <code>null</code> chiqadi (3-misolga qarang).</p>
<p>JS kodni sahifaga ikki usulda ulash mumkin:</p>
<ul>
  <li>kodni <code>&lt;script&gt; … &lt;/script&gt;</code> tegi ichida yozish;</li>
  <li>kodni alohida <code>index.js</code> faylga yozib, <code>&lt;script src="index.js"&gt;&lt;/script&gt;</code> bilan ulash.</li>
</ul>
<div class="tip">Keyingi darslarda qisqalik uchun to'liq fayl ko'rsatilmaydi, faqat <b>HTML</b>, <b>CSS</b> va <b>JavaScript</b> qismlari beriladi. Ular aynan shu shablon bo'yicha birlashtiriladi. Har bir misoldagi <b>"⧉ To'liq faylni nusxalash"</b> tugmasi ularni o'zi tayyor <code>.html</code> faylga yig'ib beradi.</div>`,
  examples: [
    {
      title: "JS kod <script> tegi ichida",
      html: `<!DOCTYPE html>                  <!-- hujjat HTML5 ekanini bildiradi -->
<html>                           <!-- butun sahifaning ildiz (bosh) tegi -->
<head>                           <!-- sahifa haqida xizmat ma'lumotlari -->
  <meta charset="UTF-8">         <!-- o'zbekcha harflar to'g'ri chiqishi uchun -->
  <title>DOM darsi</title>       <!-- brauzer yorlig'ida ko'rinadigan nom -->
</head>
<body>                           <!-- sahifada ko'rinadigan hamma narsa shu yerda -->
  <p id="elem">Salom, DOM!</p>   <!-- oddiy abzats, id="elem" uning nomi -->

  <!-- Skript HTML teglardan KEYIN, body oxirida turibdi -->
  <script>
    let elem = document.querySelector('#elem'); // id si "elem" bo'lgan tegni topamiz
    console.log(elem.textContent);              // uning matnini konsolga chiqaramiz
  </script>
</body>
</html>`,
      note: "<code>querySelector</code> va <code>textContent</code> keyingi darslarda batafsil o'tiladi. Hozircha asosiy narsa: <code>&lt;script&gt;</code> tegi <code>&lt;p&gt;</code> dan <b>pastda</b> joylashgan."
    },
    {
      title: "JS kod alohida faylda (index.js)",
      run: false,
      labels: { html: "index.html", js: "index.js" },
      html: `<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
</head>
<body>
  <p id="elem">Salom, DOM!</p>   <!-- sahifadagi teglar -->

  <!-- src atributi qaysi JS faylni ulashni ko'rsatadi -->
  <script src="index.js"></script>
</body>
</html>`,
      js: `// Bu index.js fayli — index.html bilan bitta papkada turadi
let elem = document.querySelector('#elem'); // abzatsni topamiz
console.log(elem.textContent);              // matnini konsolga chiqaramiz`,
      note: "Bu ikki fayl bitta papkada turishi kerak. <code>index.html</code> ni brauzerda ochsangiz, <code>index.js</code> ichidagi kod avtomatik ishga tushadi."
    },
    {
      title: "Xato: skript teglardan YUQORIDA tursa",
      html: `<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <script>
    // Bu paytda brauzer hali <body> ni o'qimagan!
    let elem = document.querySelector('#elem'); // teg hali yo'q, shuning uchun null qaytadi
    console.log(elem);                          // null chiqadi
  </script>
</head>
<body>
  <p id="elem">Salom, DOM!</p>   <!-- bu teg skriptdan KEYIN yaratiladi -->
</body>
</html>`,
      note: "Konsolda <code>null</code> chiqdi, ya'ni element topilmadi. Skriptni <code>&lt;/body&gt;</code> oldiga ko'chirsangiz, xato yo'qoladi."
    }
  ],
  tasks: [
    {
      q: "Ko'rsatilgan tuzilma bo'yicha fayl yarating: HTML teglar yuqorida, <code>&lt;script&gt;</code> esa body oxirida tursin.",
      html: `<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">                   <!-- kodlash: UTF-8 -->
  <title>Mening birinchi DOM sahifam</title>
</head>
<body>
  <h3>Salom!</h3>                          <!-- sarlavha -->
  <p>Bu mening birinchi DOM sahifam.</p>   <!-- abzats -->

  <script>
    // JavaScript kodi shu yerda — teglardan pastda
    console.log('Sahifa yuklandi');        // konsolga xabar chiqaramiz
  </script>
</body>
</html>`
    }
  ]
});

LESSONS.push({
  n: 340,
  title: "DOM elementlari",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/dom-elements/",
  theory: `
<p>Sahifadagi <b>har bir teg</b> JavaScript ichida alohida <b>obyekt</b> sifatida yashaydi. Bu obyektda tegning matni, atributlarining qiymatlari va boshqa ko'plab foydali ma'lumotlar saqlanadi. Bunday obyektlar <b>DOM elementlari</b> deyiladi.</p>
<p>Masalan, sahifada quyidagi teg bor:</p>
<p><code>&lt;div id="elem"&gt;text&lt;/div&gt;</code></p>
<p>Faraz qilaylik, <code>elem</code> o'zgaruvchisida shu tegga havola saqlangan. Unda <code>elem</code> obyektida quyidagi xossalar bo'ladi:</p>
<table class="tbl">
  <tr><th>Xossa</th><th>Nima saqlaydi</th><th>Qiymati</th></tr>
  <tr><td><code>elem.id</code></td><td>tegning <code>id</code> atributi</td><td><code>'elem'</code></td></tr>
  <tr><td><code>elem.textContent</code></td><td>teg ichidagi matn</td><td><code>'text'</code></td></tr>
  <tr><td><code>elem.tagName</code></td><td>teg nomi (katta harflarda)</td><td><code>'DIV'</code></td></tr>
</table>
<div class="tip">Haqiqiy brauzerda <b>F12</b> tugmasi bilan dasturchi asboblarini oching va <code>console.dir(elem)</code> yozing. Elementning <b>barcha</b> xossalari (yuzlab) ro'yxat bo'lib chiqadi.</div>
<p>Tegga havolani qanday olish keyingi darsda o'rganiladi.</p>`,
  examples: [
    {
      title: "DOM element — xossalari bor obyekt",
      html: `<!-- Bitta div teg: id atributi va ichida matni bor -->
<div id="elem">text</div>`,
      js: `let elem = document.querySelector('#elem'); // tegga havolani olamiz (keyingi dars)

console.log(typeof elem);       // 'object' — element bu obyekt
console.log(elem.id);           // 'elem'   — id atributining qiymati
console.log(elem.textContent);  // 'text'   — teg ichidagi matn
console.log(elem.tagName);      // 'DIV'    — teg nomi`
    },
    {
      title: "Xossani o'zgartirsak, sahifa ham o'zgaradi",
      html: `<div id="elem">text</div>`,
      css: `/* div ko'rinib turishi uchun ozgina bezak */
#elem {
  padding: 8px;               /* ichki bo'shliq */
  background: #e0f2fe;        /* och ko'k fon */
  border-radius: 6px;         /* burchaklarni yumaloqlash */
}`,
      js: `let elem = document.querySelector('#elem'); // elementni olamiz
console.log(elem.textContent);              // eski matn: 'text'

elem.textContent = 'yangi matn';            // obyekt xossasiga yangi qiymat yozamiz
console.log(elem.textContent);              // 'yangi matn' — sahifada ham o'zgardi!`,
      note: "DOM obyekt sahifaga \"tirik\" bog'langan: xossasi o'zgarsa, ekrandagi teg ham darhol o'zgaradi."
    }
  ]
});

LESSONS.push({
  n: 341,
  title: "DOM elementlarini olish (querySelector)",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/element-getting/",
  theory: `
<p>Element bilan ishlash uchun avval unga <b>havola</b> olish kerak. Buning uchun butun sahifani ifodalovchi <code>document</code> obyektining <code>querySelector</code> metodi ishlatiladi.</p>
<p><code>document.querySelector('selektor')</code> parametr sifatida <b>CSS selektor</b> oladi. U shu selektorga mos keladigan <b>birinchi</b> elementni qaytaradi.</p>
<table class="tbl">
  <tr><th>Selektor</th><th>Nimani topadi</th></tr>
  <tr><td><code>'#button'</code></td><td>id="button" bo'lgan tegni</td></tr>
  <tr><td><code>'.www'</code></td><td>class="www" bo'lgan birinchi tegni</td></tr>
  <tr><td><code>'p'</code></td><td>birinchi &lt;p&gt; tegini</td></tr>
</table>
<div class="warn">Selektorga mos element topilmasa, <code>querySelector</code> <code>null</code> qaytaradi. Keyin <code>null.textContent</code> ga murojaat qilinsa, xato chiqadi.</div>`,
  examples: [
    {
      title: "Elementni id bo'yicha olish",
      html: `<!-- type="submit" bo'lgan input tugma ko'rinishida chiqadi -->
<input id="button" type="submit">`,
      js: `// '#button' — CSS dagi kabi: # belgisi id bo'yicha qidirishni bildiradi
let button = document.querySelector('#button');

console.log(button); // topilgan elementning o'zi konsolga chiqadi`
    },
    {
      title: "Element topilmasa — null",
      html: `<p id="elem">text</p>`,
      js: `let a = document.querySelector('#elem');  // bunday id bor, element topiladi
let b = document.querySelector('#yoq');   // bunday id yo'q, natija null

console.log(a); // <p id="elem">text</p>
console.log(b); // null`
    }
  ],
  tasks: [
    {
      q: "Uchta abzats berilgan: <code>&lt;p id=\"elem1\"&gt;1&lt;/p&gt; &lt;p id=\"elem2\"&gt;2&lt;/p&gt; &lt;p id=\"elem3\"&gt;3&lt;/p&gt;</code>. Har bir abzatsga havolani alohida o'zgaruvchiga yozing va har bir o'zgaruvchini konsolga chiqaring.",
      html: `<p id="elem1">1</p>   <!-- birinchi abzats -->
<p id="elem2">2</p>   <!-- ikkinchi abzats -->
<p id="elem3">3</p>   <!-- uchinchi abzats -->`,
      js: `let elem1 = document.querySelector('#elem1'); // 1-abzatsni olamiz
let elem2 = document.querySelector('#elem2'); // 2-abzatsni olamiz
let elem3 = document.querySelector('#elem3'); // 3-abzatsni olamiz

console.log(elem1); // <p id="elem1">1</p>
console.log(elem2); // <p id="elem2">2</p>
console.log(elem3); // <p id="elem3">3</p>`
    }
  ]
});

LESSONS.push({
  n: 342,
  title: "Murakkab selektorlar",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/element-getting-advanced-selectors/",
  theory: `
<p><code>querySelector</code> ga <b>istalgan</b> CSS selektorni berish mumkin, faqat <code>#id</code> emas. Masalan, <code>'#parent input'</code> selektori <code>#parent</code> ichidagi input ni topadi (avlod selektori).</p>
<div class="rule">CSS da <code>#parent input</code> selektori <b>barcha</b> mos inputlarga ta'sir qiladi. <code>querySelector</code> esa har doim faqat <b>birinchi</b> mos elementni qaytaradi.</div>
<p>Selektor klass bo'yicha ham bo'lishi mumkin: <code>'.elem'</code>, <code>'.block p'</code>, <code>'p.www'</code> va hokazo.</p>`,
  examples: [
    {
      title: "Ota element ichidagi input",
      html: `<div id="parent">   <!-- ota element -->
  <input>           <!-- uning ichidagi input -->
</div>`,
      js: `// "#parent ichidagi input" — bo'sh joy "ichida" degani
let elem = document.querySelector('#parent input');
console.log(elem); // <input>`
    },
    {
      title: "CSS ikkalasiga, querySelector faqat birinchisiga ta'sir qiladi",
      html: `<div id="parent">
  <input value="1">   <!-- 1-input -->
  <input value="2">   <!-- 2-input -->
</div>`,
      css: `/* CSS selektori IKKALA inputni ham qizil qiladi */
#parent input {
  color: red;
}`,
      js: `let elem = document.querySelector('#parent input'); // faqat BIRINCHI input olinadi
console.log(elem.value);                            // '1'
elem.style.background = 'yellow';                   // faqat birinchisi sariq bo'ladi`
    },
    {
      title: "Klass bo'yicha olish",
      html: `<input class="elem" value="birinchi">
<input class="elem" value="ikkinchi">`,
      js: `let elem = document.querySelector('.elem'); // nuqta (.) klass bo'yicha qidiradi
console.log(elem);                          // bu yerda BIRINCHI input bo'ladi`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;div id=\"block\"&gt; &lt;p&gt;1&lt;/p&gt; &lt;p&gt;2&lt;/p&gt; &lt;/div&gt;</code> berilgan. id si <code>block</code> bo'lgan div ichidagi birinchi abzatsga havola oling.",
      html: `<div id="block">
  <p>1</p>
  <p>2</p>
</div>`,
      js: `// #block ichidagi p — birinchisi qaytadi
let elem = document.querySelector('#block p');
console.log(elem); // <p>1</p>`
    },
    {
      q: "<code>&lt;div class=\"block\"&gt; &lt;p&gt;1&lt;/p&gt; &lt;p&gt;2&lt;/p&gt; &lt;/div&gt;</code> berilgan. Klassi <code>block</code> bo'lgan div ichidagi birinchi abzatsga havola oling.",
      html: `<div class="block">
  <p>1</p>
  <p>2</p>
</div>`,
      js: `// .block — klass bo'yicha, keyin bo'sh joy va p — uning ichidagi abzats
let elem = document.querySelector('.block p');
console.log(elem); // <p>1</p>`
    },
    {
      q: "<code>&lt;p class=\"www\"&gt;text&lt;/p&gt; &lt;p class=\"www\"&gt;text&lt;/p&gt;</code> berilgan. Klassi <code>www</code> bo'lgan birinchi abzatsga havola oling.",
      html: `<p class="www">text</p>
<p class="www">text</p>`,
      js: `let elem = document.querySelector('.www'); // birinchi .www qaytadi
elem.textContent = 'aynan menman!';         // tekshirish: qaysi biri ekani ko'rinsin
console.log(elem);`
    }
  ]
});

LESSONS.push({
  n: 343,
  title: "Hodisa ishlovchilarini bog'lash (addEventListener)",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/events-handlers-binding/",
  theory: `
<p>JavaScript kuzata oladigan harakatlar <b>hodisalar</b> (events) deyiladi. Masalan: sichqoncha bilan bosish, element ustiga sichqonchani olib kelish yoki undan olib ketish. Ba'zi hodisalar foydalanuvchiga bog'liq emas, masalan sahifa yuklanib bo'lishi.</p>
<p>Hodisaga javob beradigan funksiyani elementga <code>addEventListener</code> metodi bilan bog'laymiz:</p>
<p><code>element.addEventListener('hodisa_nomi', funksiya);</code></p>
<ul>
  <li><b>1-parametr</b>: hodisa nomi. Sichqoncha bilan bosish <code>'click'</code> deyiladi.</li>
  <li><b>2-parametr</b>: <b>callback</b> funksiya. Hodisa sodir bo'lganda shu funksiya chaqiriladi. Bunday funksiya <b>ishlovchi</b> (handler) deyiladi.</li>
</ul>
<div class="tip">Funksiya darhol emas, faqat <b>bosilganda</b> ishlaydi. Har bosishda u yana qayta chaqiriladi.</div>`,
  examples: [
    {
      title: "Tugma bosilganda konsolga yozish",
      html: `<input id="button" type="submit">  <!-- tugma -->`,
      js: `let button = document.querySelector('#button'); // 1) tugmani olamiz

// 2) unga "click" hodisasining ishlovchisini bog'laymiz
button.addEventListener('click', function() {
  console.log('!!!');                           // 3) har bosishda shu qator ishlaydi
});`,
      note: "Natija oynasidagi tugmani bir necha marta bosib ko'ring: har bosishda konsolda yangi <code>!!!</code> qatori paydo bo'ladi."
    }
  ],
  tasks: [
    {
      q: "Uchta tugma berilgan (<code>#button1</code>, <code>#button2</code>, <code>#button3</code>). Birinchi tugma bosilganda konsolga <code>1</code>, ikkinchisida <code>2</code>, uchinchisida <code>3</code> chiqsin.",
      html: `<input id="button1" type="submit" value="1-tugma">
<input id="button2" type="submit" value="2-tugma">
<input id="button3" type="submit" value="3-tugma">`,
      js: `let button1 = document.querySelector('#button1'); // har bir tugmani
let button2 = document.querySelector('#button2'); // alohida o'zgaruvchiga
let button3 = document.querySelector('#button3'); // olib qo'yamiz

button1.addEventListener('click', function() {     // 1-tugma bosilsa
  console.log(1);                                   // 1 chiqaramiz
});
button2.addEventListener('click', function() {     // 2-tugma bosilsa
  console.log(2);                                   // 2 chiqaramiz
});
button3.addEventListener('click', function() {     // 3-tugma bosilsa
  console.log(3);                                   // 3 chiqaramiz
});`
    }
  ]
});

LESSONS.push({
  n: 344,
  title: "Nomli ishlovchilar",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/named-event-handlers/",
  theory: `
<p>Ishlovchi faqat anonim funksiya bo'lishi shart emas, oddiy <b>nomli funksiya</b> ham bo'ladi. Unda <code>addEventListener</code> ga funksiyaning <b>nomi</b> beriladi, <b>qavslarsiz</b>:</p>
<p><code>button.addEventListener('click', func);</code> ✅ to'g'ri<br>
<code>button.addEventListener('click', func());</code> ❌ xato</p>
<div class="warn">Qavs qo'yilsa, funksiya <b>shu zahoti</b> bir marta chaqiriladi. Ishlovchiga esa funksiyaning o'zi emas, uning <b>natijasi</b> (<code>undefined</code>) beriladi. Natijada tugmani bosganda hech narsa bo'lmaydi.</div>
<p><code>function func() {}</code> ko'rinishida e'lon qilingan funksiyani u e'lon qilingan joydan <b>yuqorida</b> ham ishlatish mumkin (bu "hoisting" deyiladi).</p>`,
  examples: [
    {
      title: "Nomli funksiyani ishlovchi qilish",
      html: `<input id="button" type="submit">`,
      js: `let button = document.querySelector('#button'); // tugmani olamiz
button.addEventListener('click', func);         // func ni qavssiz beramiz!

function func() {                               // funksiya pastda e'lon qilingan —
  console.log('!!!');                           // bu mumkin (hoisting)
}`
    },
    {
      title: "Ko'p uchraydigan xato: func() qavs bilan",
      html: `<input id="button" type="submit">`,
      js: `let button = document.querySelector('#button');
button.addEventListener('click', func());  // XATO: func darhol chaqirildi

function func() {
  console.log('!!!'); // sahifa ochilganda 1 marta chiqadi, bosganda esa chiqmaydi
}`,
      note: "Konsolda <code>!!!</code> darhol chiqdi, lekin tugmani bossangiz yangi qator qo'shilmaydi. Qavslarni olib tashlab, \"▶ Ishga tushirish\" ni bosing va farqni ko'ring."
    }
  ],
  tasks: [
    {
      q: "Ikki tugma va ikki funksiya berilgan: <code>func1</code> konsolga 1, <code>func2</code> esa 2 chiqaradi. Birinchi tugma bosilganda <code>func1</code>, ikkinchisida <code>func2</code> ishlasin.",
      html: `<input id="button1" type="submit" value="button1">
<input id="button2" type="submit" value="button2">`,
      js: `function func1() {        // berilgan 1-funksiya
  console.log(1);
}
function func2() {        // berilgan 2-funksiya
  console.log(2);
}

let button1 = document.querySelector('#button1'); // tugmalarni olamiz
let button2 = document.querySelector('#button2');

button1.addEventListener('click', func1); // 1-tugmaga func1 (qavssiz)
button2.addEventListener('click', func2); // 2-tugmaga func2 (qavssiz)`
    }
  ]
});

LESSONS.push({
  n: 345,
  title: "Bitta ishlovchini bir nechta elementga bog'lash",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/many-elements-handler/",
  theory: `
<p>Bitta funksiyani bir nechta elementga ishlovchi qilib bog'lash mumkin. Shunda kod takrorlanmaydi: funksiya <b>bir marta</b> yoziladi va xohlagancha elementga ulanadi.</p>
<div class="tip">Keyinroq (356–357-darslar) <code>this</code> o'rganiladi. U orqali funksiya qaysi element bosilganini aniqlay oladi.</div>`,
  examples: [
    {
      title: "Bitta func — ikki tugma",
      html: `<input id="button1" type="submit" value="button1">
<input id="button2" type="submit" value="button2">`,
      js: `function func() {                      // umumiy ishlovchi funksiya
  console.log('!!!');
}

let button1 = document.querySelector('#button1');
let button2 = document.querySelector('#button2');

button1.addEventListener('click', func); // ikkala tugmaga ham
button2.addEventListener('click', func); // bitta funksiya bog'landi`
    }
  ],
  tasks: [
    {
      q: "5 ta abzats (<code>#elem1</code> … <code>#elem5</code>) va <code>func</code> funksiyasi berilgan: u konsolga <code>'message'</code> chiqaradi. Shu funksiyani 5 ta abzatsning hammasiga bog'lang.",
      html: `<p id="elem1">text</p>
<p id="elem2">text</p>
<p id="elem3">text</p>
<p id="elem4">text</p>
<p id="elem5">text</p>`,
      css: `/* abzatslar bosiladigan ekanini ko'rsatish uchun */
p {
  cursor: pointer;           /* sichqoncha "qo'l" ko'rinishiga o'tadi */
}
p:hover {
  background: #fef3c7;       /* ustiga kelganda och sariq fon */
}`,
      js: `function func() {                      // berilgan funksiya
  console.log('message');
}

let elem1 = document.querySelector('#elem1'); // har bir abzatsni olamiz
let elem2 = document.querySelector('#elem2');
let elem3 = document.querySelector('#elem3');
let elem4 = document.querySelector('#elem4');
let elem5 = document.querySelector('#elem5');

elem1.addEventListener('click', func); // har biriga bitta func
elem2.addEventListener('click', func);
elem3.addEventListener('click', func);
elem4.addEventListener('click', func);
elem5.addEventListener('click', func);`,
      note: "5 marta takrorlanish noqulay. 358–359-darslarda <code>querySelectorAll</code> va sikl bilan buni 3 qatorda qilishni o'rganamiz."
    }
  ]
});

LESSONS.push({
  n: 346,
  title: "Bitta hodisaga bir nechta ishlovchi",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/several-handlers/",
  theory: `
<p>Bitta elementning <b>bitta hodisasiga</b> bir nechta funksiya bog'lash mumkin. Har bir <code>addEventListener</code> chaqiruvi eskisini o'chirmaydi, yana bitta <b>qo'shimcha</b> ishlovchi qo'shadi.</p>
<p>Hodisa sodir bo'lganda ishlovchilar <b>bog'langan tartibida</b> ketma-ket chaqiriladi.</p>`,
  examples: [
    {
      title: "Bitta tugma — ikki funksiya",
      html: `<input id="button" type="submit">`,
      js: `function func1() { console.log('1'); } // 1-ishlovchi
function func2() { console.log('2'); } // 2-ishlovchi

let button = document.querySelector('#button');

button.addEventListener('click', func1); // birinchi bog'landi
button.addEventListener('click', func2); // ikkinchisi QO'SHILDI (birinchisi qoladi)
// bosilganda: avval 1, keyin 2 chiqadi`
    }
  ],
  tasks: [
    {
      q: "<code>&lt;p id=\"elem\"&gt;text&lt;/p&gt;</code> abzatsi va uchta funksiya (1, 2, 3 chiqaradi) berilgan. Uchala funksiyani ham abzatsga bog'lang.",
      html: `<p id="elem">text (meni bosing)</p>`,
      js: `function func1() { console.log('1'); }
function func2() { console.log('2'); }
function func3() { console.log('3'); }

let elem = document.querySelector('#elem'); // abzatsni olamiz

elem.addEventListener('click', func1); // uchalasi bitta click hodisasiga
elem.addEventListener('click', func2); // bog'lanadi va bosilganda
elem.addEventListener('click', func3); // 1, 2, 3 tartibida ishlaydi`
    }
  ]
});

LESSONS.push({
  n: 347,
  title: "Turli hodisalarning ishlovchilari",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/different-events-handlers/",
  theory: `
<p><code>click</code> dan tashqari boshqa hodisalar ham bor:</p>
<table class="tbl">
  <tr><th>Hodisa</th><th>Qachon sodir bo'ladi</th></tr>
  <tr><td><code>click</code></td><td>bir marta bosilganda</td></tr>
  <tr><td><code>dblclick</code></td><td>ikki marta tez bosilganda</td></tr>
  <tr><td><code>mouseover</code></td><td>sichqoncha element ustiga kelganda</td></tr>
  <tr><td><code>mouseout</code></td><td>sichqoncha elementdan chiqib ketganda</td></tr>
</table>
<p>Bitta elementga turli hodisalarning ishlovchilarini bog'lash mumkin.</p>`,
  examples: [
    {
      title: "mouseover va mouseout",
      html: `<input id="button" type="submit" value="Ustimga sichqonchani olib keling">`,
      css: `#button {
  padding: 10px 18px;          /* tugmani kattaroq qilamiz */
}`,
      js: `let button = document.querySelector('#button');

button.addEventListener('mouseover', function() { // sichqoncha ustiga keldi
  console.log('1');
});
button.addEventListener('mouseout', function() {  // sichqoncha chiqib ketdi
  console.log('2');
});`
    }
  ],
  tasks: [
    {
      q: "Tugma berilgan. Unga <b>ikki marta</b> bosilganda biror xabar chiqsin.",
      html: `<button id="button">Ikki marta bosing</button>`,
      js: `let button = document.querySelector('#button');

button.addEventListener('dblclick', function() { // dblclick — ikki marta bosish
  console.log('Ikki marta bosildi!');
});`
    },
    {
      q: "Tugma berilgan. Sichqoncha uning <b>ustiga kelganda</b> biror xabar chiqsin.",
      html: `<button id="button">Ustimga keling</button>`,
      js: `let button = document.querySelector('#button');

button.addEventListener('mouseover', function() { // sichqoncha ustiga keldi
  console.log('Sichqoncha tugma ustida');
});`
    },
    {
      q: "Tugma berilgan. Sichqoncha undan <b>chiqib ketganda</b> biror xabar chiqsin.",
      html: `<button id="button">Ustimdan chiqib keting</button>`,
      js: `let button = document.querySelector('#button');

button.addEventListener('mouseout', function() { // sichqoncha chiqib ketdi
  console.log('Sichqoncha tugmadan chiqdi');
});`
    },
    {
      q: "Tugma berilgan. Sichqoncha ustiga kelganda bir xabar, chiqib ketganda esa boshqa xabar chiqsin.",
      html: `<button id="button">Sichqonchani olib keling va olib keting</button>`,
      css: `/* faqat CSS bilan ham hover effekti — taqqoslash uchun */
#button:hover {
  background: #bbf7d0;    /* ustida turganda yashil fon */
}`,
      js: `let button = document.querySelector('#button');

button.addEventListener('mouseover', function() { // 1-hodisa
  console.log('Keldi');
});
button.addEventListener('mouseout', function() {  // 2-hodisa
  console.log('Ketdi');
});`
    }
  ]
});
