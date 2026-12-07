/* Darslar 379–406: DOM — stillash, elementlarni qidirish, tugunlar, formalar */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const U = "https://code.mu/ru/javascript/book/prime/dom/";
  const St = add("DOM: Stillash", U + "stylization/");
  const Se = add("DOM: Elementlarni qidirish", U + "searching/");
  const No = add("DOM: Tugunlar", U + "nodes/");
  const Fo = add("DOM: Formalar", U + "form/");
  const fix = (q, html, bad, good) => ({ q, html, given: { html, js: bad }, givenTitle: "Xatoli kod", js: good });

  St(379, "style-attribute", "style atributi orqali stillash", {
    theory: `
<p><code>elem.style.xossa = 'qiymat'</code> elementga <b>inline</b> CSS stil beradi (HTML dagi <code>style="..."</code> atributiga yoziladi).</p>
<p>Qiymat har doim <b>satr</b> va o'lchov birligi bilan: <code>'100px'</code>, <code>'2em'</code>.</p>`,
    examples: [{
      title: "Rang va o'lcham",
      html: `<p id="elem">Matn</p>
<button id="btn">Stillash</button>`,
      js: `let elem = document.querySelector('#elem');
let btn = document.querySelector('#btn');

btn.addEventListener('click', function() {
  elem.style.color = 'red';        // matn rangi
  elem.style.border = '2px solid green';
  elem.style.width = '200px';      // birlik majburiy: 'px'
});`
    }],
    tasks: [{
      q: "Paragraf va tugma berilgan. Tugma bosilganda paragraf matnini ko'k, chegarasini qora qiling.",
      html: `<p id="elem">Salom</p>
<button id="btn">Bosing</button>`,
      js: `let elem = document.querySelector('#elem');
document.querySelector('#btn').addEventListener('click', function() {
  elem.style.color = 'blue';
  elem.style.border = '1px solid black';
});`
    }]
  });

  St(380, "hyphenated-properties", "Defisli xossalarni stillash", {
    theory: `<p>CSS da defisli xossalar (<code>font-size</code>, <code>background-color</code>) JS da <b>camelCase</b> bilan yoziladi: <code>fontSize</code>, <code>backgroundColor</code>.</p>`,
    examples: [{
      title: "camelCase",
      html: `<p id="elem">Matn</p>`,
      js: `let elem = document.querySelector('#elem');
elem.style.fontSize = '24px';           // font-size
elem.style.backgroundColor = 'yellow';  // background-color
elem.style.textDecoration = 'underline'; // text-decoration`
    }],
    tasks: [{
      q: "Div ga <code>margin-top: 20px</code>, <code>border-radius: 10px</code> va <code>background-color: lightblue</code> bering.",
      html: `<div id="elem" style="padding: 10px">Blok</div>`,
      js: `let elem = document.querySelector('#elem');
elem.style.marginTop = '20px';
elem.style.borderRadius = '10px';
elem.style.backgroundColor = 'lightblue';`
    }]
  });

  St(381, "exception", "Stillashdagi istisno", {
    theory: `<p>Istisno: <code>float</code> xossasi JS da <code>cssFloat</code> deb yoziladi (eski brauzerlarda <code>float</code> — zahiralangan so'z edi). Zamonaviy brauzerlar <code>elem.style.float</code> ni ham tushunadi.</p>`,
    examples: [{
      title: "cssFloat",
      html: `<div id="elem" style="width:80px;height:50px;background:tomato"></div>
<p>Matn blok yonida oqadi. Matn blok yonida oqadi. Matn blok yonida oqadi.</p>`,
      js: `let elem = document.querySelector('#elem');
elem.style.cssFloat = 'left';      // float: left
elem.style.marginRight = '10px';`
    }],
    tasks: [{
      q: "Rasmni (div) o'ng tomonga suring.",
      html: `<div id="box" style="width:60px;height:60px;background:gold"></div>
<p>Bu matn chap tomonda qoladi, blok esa o'ngga suriladi.</p>`,
      js: `document.querySelector('#box').style.cssFloat = 'right';`
    }]
  });

  St(382, "classes", "CSS klasslari orqali stillash", {
    theory: `<p>Ko'p stillarni bittalab yozish o'rniga, ularni CSS klassga yig'ib, JS da faqat klassni qo'shish/olib tashlash yaxshiroq: <code>elem.classList.add('active')</code>.</p>`,
    examples: [{
      title: "Klass qo'shish",
      html: `<p id="elem">Matn</p>
<button id="btn">Belgilash</button>`,
      css: `.active {
  color: white;
  background: green;
  padding: 5px;
}`,
      js: `let elem = document.querySelector('#elem');
document.querySelector('#btn').addEventListener('click', function() {
  elem.classList.toggle('active');   // bor bo'lsa olib tashlaydi, yo'q bo'lsa qo'shadi
});`
    }],
    tasks: [{
      q: "Tugma bosilganda paragrafga <code>error</code> klassini qo'shing (qizil matn, qalin).",
      html: `<p id="elem">Xatolik!</p>
<button id="btn">Ko'rsatish</button>`,
      css: `.error { color: red; font-weight: bold; }`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  document.querySelector('#elem').classList.add('error');
});`
    }]
  });

  St(383, "classes-advantages", "CSS klasslari afzalligi", {
    theory: `<p>Klasslar afzalligi: dizayn CSS da, mantiq JS da qoladi; stillarni o'zgartirish uchun JS ga tegish shart emas; bitta klassni ko'p elementga qo'llash oson.</p>`,
    examples: [{
      title: "Bitta klass — ko'p element",
      html: `<p class="item">1</p>
<p class="item">2</p>
<p class="item">3</p>
<button id="btn">Hammasini belgilash</button>`,
      css: `.marked { background: #ffe08a; border-left: 4px solid orange; padding-left: 6px; }`,
      js: `let items = document.querySelectorAll('.item');
document.querySelector('#btn').addEventListener('click', function() {
  for (let item of items) {
    item.classList.add('marked');
  }
});`
    }],
    tasks: [{
      q: "Har bir paragraf bosilganda unga <code>done</code> klassi qo'shilib/olib tashlansin (ustidan chizilgan matn).",
      html: `<p class="task">Non olish</p>
<p class="task">Dars qilish</p>
<p class="task">Sport</p>`,
      css: `.task { cursor: pointer; }
.done { text-decoration: line-through; color: gray; }`,
      js: `for (let task of document.querySelectorAll('.task')) {
  task.addEventListener('click', function() {
    this.classList.toggle('done');
  });
}`
    }]
  });

  St(384, "applying", "Stillashni qo'llash", {
    theory: `<p>Amaliy misol: inputga kiritilgan qiymatga qarab elementni stillash.</p>`,
    examples: [{
      title: "Rangni inputdan olish",
      html: `<input id="color" placeholder="rang: red, #0a0 ...">
<div id="box" style="width:100px;height:60px;border:1px solid #999"></div>`,
      js: `let input = document.querySelector('#color');
let box = document.querySelector('#box');
input.addEventListener('input', function() {
  box.style.backgroundColor = this.value;   // kiritilgan rang
});`
    }],
    tasks: [{
      q: "Input va div berilgan. Inputga son kiritilganda div kengligi shuncha piksel bo'lsin.",
      html: `<input id="w" type="number" value="100">
<div id="box" style="width:100px;height:40px;background:teal"></div>`,
      js: `let box = document.querySelector('#box');
document.querySelector('#w').addEventListener('input', function() {
  box.style.width = this.value + 'px';
});`
    }]
  });

  /* ---------- Qidirish ---------- */

  Se(385, "elements-descendants", "Elementlar avlodlarini topish", {
    theory: `
<ul><li><code>elem.children</code> — bola elementlar to'plami;</li>
<li><code>elem.firstElementChild</code>, <code>elem.lastElementChild</code> — birinchi va oxirgi bola.</li></ul>`,
    examples: [{
      title: "children",
      html: `<ul id="list">
  <li>bir</li>
  <li>ikki</li>
  <li>uch</li>
</ul>`,
      js: `let list = document.querySelector('#list');
console.log(list.children.length);             // 3
console.log(list.firstElementChild.textContent); // 'bir'
console.log(list.lastElementChild.textContent);  // 'uch'
for (let li of list.children) {
  li.textContent += '!';
}`
    }],
    tasks: [{
      q: "Ro'yxatning birinchi va oxirgi elementlarini qizil qiling.",
      html: `<ul id="list"><li>1</li><li>2</li><li>3</li><li>4</li></ul>`,
      js: `let list = document.querySelector('#list');
list.firstElementChild.style.color = 'red';
list.lastElementChild.style.color = 'red';`
    }]
  });

  Se(386, "elements-parents", "Elementlar ota-onasini topish", {
    theory: `<p><code>elem.parentElement</code> — bevosita ota element. <code>elem.closest('selektor')</code> — selektorga mos <b>eng yaqin</b> ajdod (elementning o'zi ham tekshiriladi).</p>`,
    examples: [{
      title: "parentElement va closest",
      html: `<div class="card">
  <p><button id="btn">O'chirish</button></p>
</div>`,
      css: `.card { border: 1px solid #aaa; padding: 10px; }`,
      js: `let btn = document.querySelector('#btn');
console.log(btn.parentElement.tagName);      // 'P'
btn.addEventListener('click', function() {
  this.closest('.card').style.background = '#fdd';   // butun kartochka
});`
    }],
    tasks: [{
      q: "Har bir tugma bosilganda o'zi joylashgan <code>li</code> ni yashiring.",
      html: `<ul>
  <li>Olma <button>x</button></li>
  <li>Nok <button>x</button></li>
</ul>`,
      js: `for (let btn of document.querySelectorAll('button')) {
  btn.addEventListener('click', function() {
    this.parentElement.style.display = 'none';
  });
}`
    }]
  });

  Se(387, "all-parents", "Barcha ota-onalarni qidirish", {
    theory: `<p><code>parentElement</code> ni siklda qo'llab, elementning barcha ajdodlarini <code>html</code> gacha aylanib chiqish mumkin.</p>`,
    examples: [{
      title: "Ajdodlar zanjiri",
      html: `<div id="a"><section id="b"><p id="c"><span id="elem">span</span></p></section></div>`,
      js: `let elem = document.querySelector('#elem');
let parent = elem.parentElement;
while (parent) {
  console.log(parent.tagName);    // P, SECTION, DIV, BODY, HTML
  parent = parent.parentElement;
}`
    }],
    tasks: [{
      q: "Elementning nechta ajdodi borligini hisoblang.",
      html: `<div><ul><li><b id="elem">!</b></li></ul></div>`,
      js: `let p = document.querySelector('#elem').parentElement;
let count = 0;
while (p) {
  count++;
  p = p.parentElement;
}
console.log(count);   // li, ul, div, body, html = 5`
    }]
  });

  Se(388, "siblings", "Qo'shni elementlarni qidirish", {
    theory: `<p><code>elem.previousElementSibling</code> — oldingi qo'shni, <code>elem.nextElementSibling</code> — keyingi qo'shni element (bo'lmasa <code>null</code>).</p>`,
    examples: [{
      title: "Qo'shnilar",
      html: `<p>birinchi</p>
<p id="elem">o'rtadagi</p>
<p>uchinchi</p>`,
      js: `let elem = document.querySelector('#elem');
console.log(elem.previousElementSibling.textContent);  // 'birinchi'
console.log(elem.nextElementSibling.textContent);      // 'uchinchi'`
    }],
    tasks: [{
      q: "Har bir tugma bosilganda undan keyingi paragraf matni ko'rinsin/yashirinsin.",
      html: `<button>Javob 1</button>
<p style="display:none">42</p>
<button>Javob 2</button>
<p style="display:none">JavaScript</p>`,
      js: `for (let btn of document.querySelectorAll('button')) {
  btn.addEventListener('click', function() {
    let p = this.nextElementSibling;
    p.style.display = p.style.display === 'none' ? 'block' : 'none';
  });
}`
    }]
  });

  Se(389, "by-id", "id bo'yicha qidirish", {
    theory: `<p><code>document.getElementById('elem')</code> — id bo'yicha element (<code>#</code> belgisisiz!). <code>querySelector('#elem')</code> ning eski, biroz tezroq muqobili.</p>`,
    examples: [{
      title: "getElementById",
      html: `<p id="elem">Matn</p>`,
      js: `let elem = document.getElementById('elem');   // # yozilmaydi
elem.textContent = "id orqali topildi";`
    }],
    tasks: [{
      q: "<code>getElementById</code> bilan inputni topib, uning qiymatini paragrafga yozing.",
      html: `<input id="inp" value="salom">
<p id="out"></p>`,
      js: `let inp = document.getElementById('inp');
document.getElementById('out').textContent = inp.value;`
    }]
  });

  Se(390, "by-tag", "Teg nomi bo'yicha qidirish", {
    theory: `<p><code>document.getElementsByTagName('p')</code> — barcha <code>p</code> teglar to'plami. Bu to'plam <b>"jonli"</b>: yangi element qo'shilsa, avtomatik yangilanadi.</p>`,
    examples: [{
      title: "getElementsByTagName",
      html: `<p>1</p><p>2</p><p>3</p>`,
      js: `let elems = document.getElementsByTagName('p');
console.log(elems.length);    // 3
for (let elem of elems) {
  elem.textContent += '!';
}`
    }],
    tasks: [{
      q: "Sahifadagi barcha <code>li</code> lar sonini paragrafga chiqaring.",
      html: `<ul><li>a</li><li>b</li></ul>
<ol><li>c</li></ol>
<p id="out"></p>`,
      js: `let lis = document.getElementsByTagName('li');
document.getElementById('out').textContent = 'li soni: ' + lis.length;`
    }]
  });

  Se(391, "by-class", "Klass nomi bo'yicha qidirish", {
    theory: `<p><code>document.getElementsByClassName('www')</code> — shu klassli elementlar (nuqtasiz!). U ham "jonli" to'plam.</p>`,
    examples: [{
      title: "getElementsByClassName",
      html: `<p class="www">1</p>
<p class="www">2</p>
<p>3</p>`,
      js: `let elems = document.getElementsByClassName('www');
for (let elem of elems) {
  elem.style.color = 'green';
}`
    }],
    tasks: [{
      q: "<code>price</code> klassli elementlardagi sonlar yig'indisini toping.",
      html: `<span class="price">100</span>
<span class="price">250</span>
<span class="price">50</span>`,
      js: `let sum = 0;
for (let el of document.getElementsByClassName('price')) {
  sum += Number(el.textContent);
}
console.log(sum);   // 400`
    }]
  });

  Se(392, "inside-element", "Element ichida qidirish", {
    theory: `<p>Qidiruv metodlarini faqat <code>document</code> da emas, istalgan <b>element</b>da chaqirish mumkin — shunda qidiruv faqat shu element ichida bo'ladi: <code>parent.querySelectorAll('.www')</code>.</p>`,
    examples: [{
      title: "Ota ichida qidirish",
      html: `<div id="parent">
  <p class="www">ichkarida</p>
</div>
<p class="www">tashqarida</p>`,
      js: `let parent = document.querySelector('#parent');
let elems = parent.querySelectorAll('.www');   // faqat #parent ichida
console.log(elems.length);    // 1`
    }],
    tasks: [{
      q: "<code>#parent</code> ichidan <code>www</code> klassli elementlarni <code>elems1</code> ga, <code>ggg</code> klasslilarni <code>elems2</code> ga yozing.",
      html: `<div id="parent">
  <p class="www">text</p>
  <p class="www">text</p>
  <p class="www">text</p>
  <p class="ggg">text</p>
  <p class="ggg">text</p>
  <p class="ggg">text</p>
</div>`,
      js: `let parent = document.querySelector('#parent');
let elems1 = parent.querySelectorAll('.www');
let elems2 = parent.querySelectorAll('.ggg');
console.log(elems1.length, elems2.length);   // 3 3`
    }]
  });

  /* ---------- Tugunlar ---------- */

  No(393, "intro", "Tugunlarga kirish", {
    theory: `
<p>DOM daraxti <b>tugunlardan</b> (node) iborat: elementlar (teglar), <b>matn tugunlari</b> (teglar orasidagi matn va bo'sh joylar), izohlar.</p>
<p><code>elem.childNodes</code> — barcha bola tugunlar (matnlar bilan); <code>elem.children</code> — faqat elementlar.</p>`,
    examples: [{
      title: "childNodes va children",
      html: `<div id="elem">matn<b>qalin</b><!-- izoh --></div>`,
      js: `let elem = document.querySelector('#elem');
console.log(elem.childNodes.length);   // 3: matn, b, izoh
console.log(elem.children.length);     // 1: faqat b`
    }],
    tasks: [{
      q: "Div ichidagi barcha tugunlar va faqat elementlar sonini solishtiring.",
      html: `<div id="elem">
  <p>1</p>
  <p>2</p>
</div>`,
      js: `let elem = document.querySelector('#elem');
console.log(elem.childNodes.length);  // 5 — p lar orasidagi bo'sh joylar ham tugun
console.log(elem.children.length);    // 2`
    }]
  });

  No(394, "loop-iteration", "Tugunlarni siklda aylanish", {
    theory: `<p><code>childNodes</code> ni <code>for-of</code> bilan aylanish mumkin. Elementlar, matn va izoh tugunlari hammasi chiqadi.</p>`,
    examples: [{
      title: "Tugunlarni aylanish",
      html: `<div id="elem">salom<i>kursiv</i>dunyo</div>`,
      js: `let elem = document.querySelector('#elem');
for (let node of elem.childNodes) {
  console.log(node);
}`
    }],
    tasks: [{
      q: "Div ichidagi faqat <b>matn tugunlarini</b> sanang.",
      html: `<div id="elem">a<b>b</b>c<i>d</i>e</div>`,
      js: `let count = 0;
for (let node of document.querySelector('#elem').childNodes) {
  if (node.nodeType === 3) count++;   // 3 — matn tuguni
}
console.log(count);   // 3`
    }]
  });

  No(395, "name", "Tugunlar nomi", {
    theory: `<p><code>node.nodeName</code> — tugun nomi: elementlar uchun teg nomi katta harfda (<code>'P'</code>), matn uchun <code>'#text'</code>, izoh uchun <code>'#comment'</code>. Elementlarda <code>tagName</code> ham bor.</p>`,
    examples: [{
      title: "nodeName",
      html: `<div id="elem">matn<b>b</b><!-- izoh --></div>`,
      js: `for (let node of document.querySelector('#elem').childNodes) {
  console.log(node.nodeName);   // '#text', 'B', '#comment'
}`
    }],
    tasks: [{
      q: "Div ichidagi barcha elementlarning teg nomlarini kichik harfda chiqaring.",
      html: `<div id="elem"><p>1</p><span>2</span><b>3</b></div>`,
      js: `for (let el of document.querySelector('#elem').children) {
  console.log(el.tagName.toLowerCase());   // p, span, b
}`
    }]
  });

  No(396, "type", "Tugunlar turi", {
    theory: `<p><code>node.nodeType</code> — tugun turi raqami: <b>1</b> — element, <b>3</b> — matn, <b>8</b> — izoh.</p>`,
    examples: [{
      title: "nodeType",
      html: `<div id="elem">matn<b>b</b><!-- izoh --></div>`,
      js: `for (let node of document.querySelector('#elem').childNodes) {
  console.log(node.nodeType);   // 3, 1, 8
}`
    }],
    tasks: [{
      q: "Div ichidagi izoh tugunlarini topib, ularning matnini chiqaring.",
      html: `<div id="elem"><!-- birinchi -->x<!-- ikkinchi --></div>`,
      js: `for (let node of document.querySelector('#elem').childNodes) {
  if (node.nodeType === 8) {
    console.log(node.textContent.trim());
  }
}`
    }]
  });

  No(397, "text", "Tugunlar matni", {
    theory: `<p>Matn tugunining matni <code>node.textContent</code> (yoki <code>node.data</code>) orqali olinadi va o'zgartiriladi.</p>`,
    examples: [{
      title: "Matn tugunini o'zgartirish",
      html: `<p id="elem">salom<b>!</b></p>`,
      js: `let elem = document.querySelector('#elem');
let textNode = elem.firstChild;        // matn tuguni 'salom'
textNode.textContent = 'xayr';          // b tegi saqlanib qoladi
console.log(elem.innerHTML);            // 'xayr<b>!</b>'`
    }],
    tasks: [{
      q: "Div ichidagi har bir matn tuguni oxiriga <code>'!'</code> qo'shing (elementlarga tegmasdan).",
      html: `<div id="elem">bir<b>B</b>ikki</div>`,
      js: `for (let node of document.querySelector('#elem').childNodes) {
  if (node.nodeType === 3) {
    node.textContent += '!';
  }
}`
    }]
  });

  /* ---------- Formalar ---------- */

  Fo(398, "textarea", "textarea bilan ishlash", {
    theory: `<p><code>textarea</code> matni ham <code>value</code> xossasi orqali olinadi va o'zgartiriladi (innerHTML emas!).</p>`,
    examples: [{
      title: "textarea qiymati",
      html: `<textarea id="area">boshlang'ich matn</textarea>
<button id="btn">O'qish</button>
<p id="out"></p>`,
      js: `let area = document.querySelector('#area');
document.querySelector('#btn').addEventListener('click', function() {
  document.querySelector('#out').textContent = area.value;
  area.value = '';     // tozalash
});`
    }],
    tasks: [{
      q: "textarea dan fokus ketganda uning matnini paragrafga yozing.",
      html: `<textarea id="area"></textarea>
<p id="out"></p>`,
      js: `let area = document.querySelector('#area');
area.addEventListener('blur', function() {
  document.querySelector('#out').textContent = this.value;
});`
    }]
  });

  Fo(399, "disabled", "Elementlarni bloklash", {
    theory: `<p><code>elem.disabled = true</code> — inputni yoki tugmani bloklaydi (foydalanuvchi o'zgartira olmaydi), <code>false</code> — ochadi.</p>`,
    examples: [{
      title: "Bloklash",
      html: `<input id="inp" value="matn">
<button id="off">Bloklash</button>
<button id="on">Ochish</button>`,
      js: `let inp = document.querySelector('#inp');
document.querySelector('#off').addEventListener('click', () => inp.disabled = true);
document.querySelector('#on').addEventListener('click', () => inp.disabled = false);`
    }],
    tasks: [{
      q: "Tugma bir marta bosilgandan keyin bloklansin.",
      html: `<button id="btn">Yuborish</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  console.log('yuborildi');
  this.disabled = true;
});`
    }]
  });

  Fo(400, "checkbox", "Checkbox bilan ishlash", {
    theory: `<p><code>checkbox.checked</code> — belgilangan (<code>true</code>) yoki yo'q (<code>false</code>). Unga qiymat yozib, belgini o'zgartirish ham mumkin.</p>`,
    examples: [{
      title: "checked",
      html: `<input type="checkbox" id="cb"> Roziman
<button id="btn">Tekshirish</button>`,
      js: `let cb = document.querySelector('#cb');
document.querySelector('#btn').addEventListener('click', function() {
  console.log(cb.checked ? 'belgilangan' : 'belgilanmagan');
});`
    }],
    tasks: [{
      q: "Checkbox belgilansa tugma ochilsin, aks holda bloklansin.",
      html: `<label><input type="checkbox" id="cb"> Shartlarga roziman</label>
<button id="btn" disabled>Davom etish</button>`,
      js: `let btn = document.querySelector('#btn');
document.querySelector('#cb').addEventListener('change', function() {
  btn.disabled = !this.checked;
});`
    }]
  });

  Fo(401, "attributes-without-values-alternation", "Qiymatsiz atributlarni almashtirish", {
    theory: `<p><code>checked</code>, <code>disabled</code> kabi atributlarni teskarisiga almashtirish: <code>elem.disabled = !elem.disabled</code>.</p>`,
    examples: [{
      title: "Teskarisiga",
      html: `<input id="inp" value="matn">
<button id="btn">Almashtirish</button>`,
      js: `let inp = document.querySelector('#inp');
document.querySelector('#btn').addEventListener('click', function() {
  inp.disabled = !inp.disabled;
});`
    }],
    tasks: [{
      q: "Tugma har bosilganda checkbox holati teskarisiga o'zgarsin.",
      html: `<input type="checkbox" id="cb">
<button id="btn">Almashtirish</button>`,
      js: `let cb = document.querySelector('#cb');
document.querySelector('#btn').addEventListener('click', function() {
  cb.checked = !cb.checked;
});`
    }]
  });

  Fo(402, "radio", "Radio tugmalar bilan ishlash", {
    theory: `<p>Bir guruh radio tugmalarning <code>name</code>i bir xil bo'ladi. Belgilanganini topish: siklda <code>checked</code> ni tekshirish yoki <code>querySelector('input[name="x"]:checked')</code>.</p>`,
    examples: [{
      title: "Tanlanganini topish",
      html: `<label><input type="radio" name="lang" value="uz" checked> O'zbek</label>
<label><input type="radio" name="lang" value="ru"> Rus</label>
<button id="btn">Qaysi?</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  let checked = document.querySelector('input[name="lang"]:checked');
  console.log(checked.value);
});`
    }],
    tasks: [{
      q: "3 ta radio tugma, paragraf va tugma berilgan. Tugma bosilganda belgilangan radio <code>value</code> sini paragrafga chiqaring.",
      html: `<input type="radio" name="r" value="1">
<input type="radio" name="r" value="2">
<input type="radio" name="r" value="3">
<p id="out"></p>
<button id="btn">Ko'rsatish</button>`,
      js: `let radios = document.querySelectorAll('input[name="r"]');
document.querySelector('#btn').addEventListener('click', function() {
  for (let radio of radios) {
    if (radio.checked) {
      document.querySelector('#out').textContent = radio.value;
    }
  }
});`
    }]
  });

  Fo(403, "onchange", "change hodisasi", {
    theory: `<p><code>change</code> hodisasi input qiymati o'zgarib, <b>fokus ketganda</b> (matnli inputda) yoki darhol (checkbox, radio, select) yuz beradi. <code>blur</code> dan farqi: qiymat o'zgarmasa <code>change</code> ishlamaydi.</p>`,
    examples: [{
      title: "change",
      html: `<input id="inp">
<p id="out"></p>`,
      js: `document.querySelector('#inp').addEventListener('change', function() {
  document.querySelector('#out').textContent = 'yangi: ' + this.value;
});`
    }],
    tasks: [
      { q: "Checkbox o'zgarganda uning yangi holatini chiqaring.", html: `<input type="checkbox" id="cb">`, js: `document.querySelector('#cb').addEventListener('change', function() {
  console.log(this.checked);
});` },
      { q: "Input o'zgarganda belgilar soni 5 dan kam bo'lsa chegarasi yashil, aks holda qizil bo'lsin.", html: `<input id="inp">`, js: `document.querySelector('#inp').addEventListener('change', function() {
  if (this.value.length < 5) {
    this.style.border = '2px solid green';
  } else {
    this.style.border = '2px solid red';
  }
});` }
    ]
  });

  Fo(404, "oninput", "input hodisasi", {
    theory: `<p><code>input</code> hodisasi har bir belgi kiritilganda/o'chirilganda <b>darhol</b> yuz beradi.</p>`,
    examples: [{
      title: "Jonli ko'rsatish",
      html: `<input id="inp">
<p id="out"></p>`,
      js: `document.querySelector('#inp').addEventListener('input', function() {
  document.querySelector('#out').textContent = this.value;
});`
    }],
    tasks: [
      { q: "Matn uzunligi 5 ga yetganda xabar chiqaring.", html: `<input id="inp">`, js: `document.querySelector('#inp').addEventListener('input', function() {
  if (this.value.length === 5) {
    console.log('5 ta belgi kiritildi');
  }
});` },
      { q: "5 ta belgi ruxsat etilgan. Paragrafda nechta belgi qolganini, oshib ketsa — qanchaga oshganini yozing.", html: `<input id="inp">
<p id="out">5 ta belgi qoldi</p>`, js: `let out = document.querySelector('#out');
document.querySelector('#inp').addEventListener('input', function() {
  let left = 5 - this.value.length;
  if (left >= 0) {
    out.textContent = left + ' ta belgi qoldi';
  } else {
    out.textContent = -left + ' ta belgiga oshib ketdi';
  }
});` }
    ]
  });

  Fo(405, "focus-blur", "focus va blur metodlari", {
    theory: `<p><code>elem.focus()</code> — elementga fokus beradi (kursor shu yerda bo'ladi), <code>elem.blur()</code> — fokusni olib tashlaydi.</p>`,
    examples: [{
      title: "Fokus berish",
      html: `<input id="inp">
<button id="btn">Fokus</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  document.querySelector('#inp').focus();
});`
    }],
    tasks: [{
      q: "Ikki input: birinchisiga 2 ta belgi kiritilgach fokus ikkinchisiga o'tsin, unga ham 2 ta kiritilgach fokus olib tashlansin.",
      html: `<input id="a" maxlength="2" size="2">
<input id="b" maxlength="2" size="2">`,
      js: `let a = document.querySelector('#a');
let b = document.querySelector('#b');
a.addEventListener('input', function() {
  if (this.value.length === 2) b.focus();
});
b.addEventListener('input', function() {
  if (this.value.length === 2) this.blur();
});`
    }]
  });

  Fo(406, "mistakes", "Amaliyot: xatolarni topish", {
    theory: `<p>Formalardagi tipik xatolar: textarea uchun <code>innerHTML</code>/<code>textContent</code> ishlatish (<code>value</code> kerak), checkbox uchun <code>value</code> o'rniga <code>checked</code> ni tekshirmaslik, hodisa nomini noto'g'ri yozish.</p>`,
    examples: [{
      title: "value va checked",
      html: `<input type="checkbox" id="cb" value="ha">
<button id="btn">Tekshirish</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  let cb = document.querySelector('#cb');
  console.log(cb.value);     // har doim 'ha' — holatni bildirmaydi!
  console.log(cb.checked);   // to'g'ri: true/false
});`
    }],
    tasks: [
      fix("Fokus ketganda textarea matni div ga yozilishi kerak.", `<textarea></textarea>
<div></div>`, `let area = document.querySelector('textarea');
let div = document.querySelector('div');
area.addEventListener('blur', function() {
  div.textContent = area.textContent;
});`, `let area = document.querySelector('textarea');
let div = document.querySelector('div');
area.addEventListener('blur', function() {
  div.textContent = area.value;      // textarea qiymati — value
});`),
      fix("Tugma bosilganda checkbox belgilangan bo'lsa 'ha', aks holda 'yo'q' chiqishi kerak.", `<input type="checkbox">
<div></div>
<button>button</button>`, `let cb = document.querySelector('input');
let div = document.querySelector('div');
document.querySelector('button').addEventListener('click', function() {
  if (cb.value) {
    div.textContent = 'ha';
  } else {
    div.textContent = "yo'q";
  }
});`, `let cb = document.querySelector('input');
let div = document.querySelector('div');
document.querySelector('button').addEventListener('click', function() {
  if (cb.checked) {                  // value emas, checked
    div.textContent = 'ha';
  } else {
    div.textContent = "yo'q";
  }
});`),
      fix("Input o'zgarganda matn paragrafga chiqishi kerak.", `<input>
<p></p>`, `let inp = document.querySelector('input');
inp.addEventListener('onchange', function() {
  document.querySelector('p').textContent = inp.value;
});`, `let inp = document.querySelector('input');
inp.addEventListener('change', function() {   // 'on' prefiksisiz
  document.querySelector('p').textContent = inp.value;
});`)
    ]
  });
})();
