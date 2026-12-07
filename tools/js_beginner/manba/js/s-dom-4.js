/* Darslar 455–486: elementlarni yaratish, qo'shish, o'chirish va DOM amaliyoti */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const U = "https://code.mu/ru/javascript/book/prime/dom/";
  const Mn = add("DOM: Elementlar bilan amallar", U + "manipulation/");
  const Pr = add("DOM: Amaliyot", U + "practice/");

  const div3 = `<div id="elem" style="border: 1px solid red;">
  <p>text</p>
  <p>text</p>
  <p>text</p>
</div>`;

  Mn(455, "creating-and-inserting-elements", "Elementlarni yaratish va qo'shish", {
    theory: `
<p><code>document.createElement('teg')</code> — yangi element yaratadi (hali sahifada yo'q). <code>parent.appendChild(elem)</code> — uni ota elementning <b>oxiriga</b> qo'shadi.</p>`,
    examples: [{
      title: "Yangi paragraf",
      html: `<div id="parent"></div>`,
      js: `let parent = document.querySelector('#parent');
let p = document.createElement('p');    // 1) yaratamiz
p.textContent = 'Men yangi paragrafman'; // 2) to'ldiramiz
parent.appendChild(p);                   // 3) sahifaga qo'shamiz`
    }],
    tasks: [
      { q: "<code>ol</code> oxiriga <code>'band'</code> matnli <code>li</code> qo'shing.", html: `<ol id="elem"></ol>`, js: `let li = document.createElement('li');
li.textContent = 'band';
document.querySelector('#elem').appendChild(li);` },
      { q: "Tugma bosilganda ro'yxat oxiriga <code>'band'</code> matnli <code>li</code> qo'shilsin.", html: `<ol id="elem"></ol>
<button id="button">click me</button>`, js: `let list = document.querySelector('#elem');
document.querySelector('#button').addEventListener('click', function() {
  let li = document.createElement('li');
  li.textContent = 'band';
  list.appendChild(li);
});` }
    ]
  });

  Mn(456, "insertion-binding-events", "Qo'shishda hodisa ulash", {
    theory: `<p>Yangi elementga sahifaga qo'shishdan oldin ham, keyin ham <code>addEventListener</code> bilan ishlovchi ulash mumkin.</p>`,
    examples: [{
      title: "Bosiladigan yangi element",
      html: `<div id="parent"></div>`,
      js: `let p = document.createElement('p');
p.textContent = 'meni bosing';
p.addEventListener('click', function() {
  this.textContent += '!';
});
document.querySelector('#parent').appendChild(p);`
    }],
    tasks: [{
      q: "Tugma bosilganda yangi <code>li</code> qo'shilsin; har bir yangi <code>li</code> bosilganda matni oxiriga <code>'!'</code> qo'shilsin.",
      html: `<ul id="list"></ul>
<button id="btn">Qo'shish</button>`,
      js: `let list = document.querySelector('#list');
document.querySelector('#btn').addEventListener('click', function() {
  let li = document.createElement('li');
  li.textContent = 'band';
  li.addEventListener('click', function() {
    this.textContent += '!';
  });
  list.appendChild(li);
});`
    }]
  });

  Mn(457, "loop-elements-creating", "Siklda elementlar yaratish", {
    theory: `<p>Siklda har iteratsiyada yangi element yaratib qo'shamiz.</p>`,
    examples: [{
      title: "10 ta li",
      html: `<ul id="list"></ul>`,
      js: `let list = document.querySelector('#list');
for (let i = 1; i <= 10; i++) {
  let li = document.createElement('li');
  li.textContent = i;
  list.appendChild(li);
}`
    }],
    tasks: [{
      q: "Ro'yxatga 1 dan 10 gacha sonlarning kvadratlarini <code>li</code> qilib qo'shing.",
      html: `<ul id="list"></ul>`,
      js: `let list = document.querySelector('#list');
for (let i = 1; i <= 10; i++) {
  let li = document.createElement('li');
  li.textContent = i * i;
  list.appendChild(li);
}`
    }]
  });

  Mn(458, "loop-binding-handlers", "Siklda ishlovchi ulash", {
    theory: `<p>Sikl ichida yaratilgan har bir elementga ishlovchi ham ulash mumkin. <code>let</code> tufayli har iteratsiyaning o'z <code>i</code>si bo'ladi.</p>`,
    examples: [{
      title: "Har biri o'z raqamini aytadi",
      html: `<div id="parent"></div>`,
      js: `let parent = document.querySelector('#parent');
for (let i = 1; i <= 5; i++) {
  let btn = document.createElement('button');
  btn.textContent = i;
  btn.addEventListener('click', function() {
    console.log('tugma ' + i);
  });
  parent.appendChild(btn);
}`
    }],
    tasks: [{
      q: "5 ta input yarating; har biri fokusni yo'qotganda qiymatining kvadratini o'ziga yozsin.",
      html: `<div id="parent"></div>`,
      js: `let parent = document.querySelector('#parent');
for (let i = 1; i <= 5; i++) {
  let inp = document.createElement('input');
  inp.value = i;
  inp.addEventListener('blur', function() {
    this.value = this.value ** 2;
  });
  parent.appendChild(inp);
}`
    }]
  });

  Mn(459, "elements-removing", "Elementlarni o'chirish", {
    theory: `<p><code>elem.remove()</code> — elementni sahifadan o'chiradi. Eski usul: <code>parent.removeChild(elem)</code>.</p>`,
    examples: [{
      title: "remove",
      html: `<p id="elem">O'chiriladigan paragraf</p>
<button id="btn">O'chirish</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  document.querySelector('#elem').remove();
});`
    }],
    tasks: [
      { q: "Istalgan <code>li</code> bosilganda o'chirilsin.", html: `<ul>
  <li>1</li>
  <li>2</li>
  <li>3</li>
</ul>`, js: `for (let li of document.querySelectorAll('li')) {
  li.addEventListener('click', function() {
    this.remove();
  });
}` },
      { q: "Tugma har bosilganda <code>#parent</code> ning oxirgi elementi o'chirilsin.", html: `<ul id="parent">
  <li>1</li>
  <li>2</li>
  <li>3</li>
</ul>
<input type="submit" id="button">`, js: `let parent = document.querySelector('#parent');
document.querySelector('#button').addEventListener('click', function() {
  if (parent.lastElementChild) {
    parent.lastElementChild.remove();
  }
});` }
    ]
  });

  Mn(460, "insertion-edge", "Chetga qo'shish: prepend, append", {
    theory: `<p><code>parent.prepend(elem)</code> — <b>boshiga</b>, <code>parent.append(elem)</code> — oxiriga qo'shadi. Ular satrni ham qabul qiladi (matn tuguni sifatida).</p>`,
    examples: [{
      title: "Boshiga va oxiriga",
      html: `<ul id="list"><li>o'rta</li></ul>`,
      js: `let list = document.querySelector('#list');
let first = document.createElement('li');
first.textContent = 'boshi';
list.prepend(first);
let last = document.createElement('li');
last.textContent = 'oxiri';
list.append(last);`
    }],
    tasks: [{
      q: "Tugma bosilganda ro'yxat <b>boshiga</b> navbatdagi raqamli <code>li</code> qo'shilsin.",
      html: `<ul id="list"></ul>
<button id="btn">Qo'shish</button>`,
      js: `let list = document.querySelector('#list');
let n = 0;
document.querySelector('#btn').addEventListener('click', function() {
  let li = document.createElement('li');
  li.textContent = ++n;
  list.prepend(li);
});`
    }]
  });

  Mn(461, "insertion-before", "Oldiga qo'shish: insertBefore", {
    theory: `<p><code>parent.insertBefore(yangi, mavjud)</code> — yangi elementni ota ichidagi <code>mavjud</code> elementdan <b>oldin</b> qo'yadi. Zamonaviy muqobil: <code>mavjud.before(yangi)</code>, <code>mavjud.after(yangi)</code>.</p>`,
    examples: [{
      title: "insertBefore",
      html: `<ul id="list"><li>1</li><li id="third">3</li></ul>`,
      js: `let list = document.querySelector('#list');
let li = document.createElement('li');
li.textContent = '2';
list.insertBefore(li, document.querySelector('#third'));`
    }],
    tasks: [{
      q: "Har bir <code>li</code> dan keyin <code>'---'</code> matnli yangi <code>li</code> qo'shing (<code>after</code> bilan).",
      html: `<ul><li>a</li><li>b</li><li>c</li></ul>`,
      js: `for (let li of document.querySelectorAll('li')) {
  let sep = document.createElement('li');
  sep.textContent = '---';
  li.after(sep);
}`
    }]
  });

  Mn(462, "insertion-adjacently", "Yonma-yon qo'shish: insertAdjacentElement", {
    theory: `
<p><code>elem.insertAdjacentElement(joy, yangi)</code>, bunda <code>joy</code>:</p>
<ul><li><code>'beforeBegin'</code> — elementdan oldin;</li><li><code>'afterBegin'</code> — element ichida, boshiga;</li>
<li><code>'beforeEnd'</code> — element ichida, oxiriga;</li><li><code>'afterEnd'</code> — elementdan keyin.</li></ul>`,
    examples: [{
      title: "To'rt joy",
      html: div3,
      js: `let elem = document.querySelector('#elem');
for (let pos of ['beforeBegin', 'afterBegin', 'beforeEnd', 'afterEnd']) {
  let p = document.createElement('p');
  p.textContent = pos;
  p.style.color = 'blue';
  elem.insertAdjacentElement(pos, p);
}`
    }],
    tasks: [
      { q: "Div dan <b>oldin</b> <code>'!!!'</code> matnli paragraf qo'shing.", html: div3, js: `let p = document.createElement('p');
p.textContent = '!!!';
document.querySelector('#elem').insertAdjacentElement('beforeBegin', p);` },
      { q: "Div dan <b>keyin</b> qo'shing.", html: div3, js: `let p = document.createElement('p');
p.textContent = '!!!';
document.querySelector('#elem').insertAdjacentElement('afterEnd', p);` },
      { q: "Div ichiga, <b>boshiga</b> qo'shing.", html: div3, js: `let p = document.createElement('p');
p.textContent = '!!!';
document.querySelector('#elem').insertAdjacentElement('afterBegin', p);` },
      { q: "Div ichiga, <b>oxiriga</b> qo'shing.", html: div3, js: `let p = document.createElement('p');
p.textContent = '!!!';
document.querySelector('#elem').insertAdjacentElement('beforeEnd', p);` }
    ]
  });

  Mn(463, "insertion-adjacent-tag", "Yonma-yon teg qo'shish: insertAdjacentHTML", {
    theory: `<p><code>elem.insertAdjacentHTML(joy, 'html satr')</code> — element yaratmasdan, tayyor HTML satrni kerakli joyga qo'shadi.</p>`,
    examples: [{
      title: "HTML satr",
      html: `<ul id="list"><li>1</li></ul>`,
      js: `let list = document.querySelector('#list');
list.insertAdjacentHTML('beforeEnd', '<li><b>2</b> — qalin</li>');`
    }],
    tasks: [{
      q: "Div dan oldin <code>&lt;div class=\"www\"&gt;&lt;p&gt;text&lt;/p&gt;&lt;p&gt;text&lt;/p&gt;&lt;input&gt;&lt;/div&gt;</code> tegini qo'shing.",
      html: div3,
      js: `document.querySelector('#elem').insertAdjacentHTML('beforeBegin',
  '<div class="www"><p>text</p><p>text</p><input></div>');`
    }]
  });

  Mn(464, "elements-cloning", "Elementlarni klonlash", {
    theory: `<p><code>elem.cloneNode(true)</code> — elementning ichidagilari bilan to'liq nusxasi. <code>false</code> — faqat elementning o'zi (ichisiz). Ishlovchilar nusxalanmaydi!</p>`,
    examples: [{
      title: "Nusxa olish",
      html: `<div id="card" style="border:1px solid;padding:5px;margin:3px"><b>Kartochka</b> <i>matni</i></div>
<button id="btn">Nusxalash</button>`,
      js: `let card = document.querySelector('#card');
document.querySelector('#btn').addEventListener('click', function() {
  let clone = card.cloneNode(true);
  clone.removeAttribute('id');       // id takrorlanmasin
  this.before(clone);
});`
    }],
    tasks: [{
      q: "Ro'yxatning birinchi <code>li</code> sini 3 marta klonlab, ro'yxat oxiriga qo'shing.",
      html: `<ul id="list"><li><b>namuna</b> band</li></ul>`,
      js: `let list = document.querySelector('#list');
for (let i = 0; i < 3; i++) {
  list.appendChild(list.firstElementChild.cloneNode(true));
}`
    }]
  });

  Mn(465, "elements-checking", "Elementlarni tekshirish", {
    theory: `<p><code>elem.matches('selektor')</code> — element selektorga mosmi. <code>parent.contains(elem)</code> — element ota ichidami.</p>`,
    examples: [{
      title: "matches va contains",
      html: `<div id="parent"><p class="www" id="elem">matn</p></div>`,
      js: `let elem = document.querySelector('#elem');
let parent = document.querySelector('#parent');
console.log(elem.matches('.www'));      // true
console.log(elem.matches('div p'));     // true
console.log(parent.contains(elem));     // true`
    }],
    tasks: [{
      q: "Paragraflardan faqat <code>active</code> klassi borlarini qizil qiling (<code>matches</code> bilan).",
      html: `<p class="active">1</p><p>2</p><p class="active">3</p>`,
      js: `for (let p of document.querySelectorAll('p')) {
  if (p.matches('.active')) {
    p.style.color = 'red';
  }
}`
    }]
  });

  /* ---------- Amaliyot ---------- */

  Pr(466, "elements-creating-via-array", "Massivdan elementlar yaratish", {
    theory: `<p>Ma'lumotlar massivini aylanib, har bir element uchun DOM element yaratish — dinamik sahifalarning asosi.</p>`,
    examples: [{
      title: "Massivdan paragraflar",
      html: `<div id="parent"></div>`,
      js: `let arr = ['olma', 'nok', 'uzum'];
let parent = document.querySelector('#parent');
for (let item of arr) {
  let p = document.createElement('p');
  p.textContent = item;
  parent.appendChild(p);
}`
    }],
    tasks: [{
      q: "Massivdagi har bir son uchun shuncha piksel kenglikdagi rangli div (diagramma ustuni) yarating.",
      html: `<div id="chart"></div>`,
      js: `let data = [120, 60, 200, 90];
let chart = document.querySelector('#chart');
for (let v of data) {
  let bar = document.createElement('div');
  bar.style.cssText = 'height:16px;margin:3px 0;background:steelblue;width:' + v + 'px';
  chart.appendChild(bar);
}`
    }]
  });

  Pr(467, "lists-creating", "ul ro'yxatlarini yaratish", {
    theory: `<p>Butun ro'yxatni JS da yaratish: avval <code>ul</code>, keyin siklda <code>li</code> lar, oxirida <code>ul</code> ni sahifaga qo'shamiz.</p>`,
    examples: [{
      title: "To'liq ro'yxat",
      html: `<div id="parent"></div>`,
      js: `let ul = document.createElement('ul');
for (let i = 1; i <= 5; i++) {
  let li = document.createElement('li');
  li.textContent = 'band ' + i;
  ul.appendChild(li);
}
document.querySelector('#parent').appendChild(ul);`
    }],
    tasks: [{
      q: "Inputga son kiritib tugma bosilganda shuncha bandli yangi <code>ul</code> yaratilsin.",
      html: `<input id="n" type="number" value="3">
<button id="btn">Yaratish</button>
<div id="parent"></div>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  let n = Number(document.querySelector('#n').value);
  let ul = document.createElement('ul');
  for (let i = 1; i <= n; i++) {
    let li = document.createElement('li');
    li.textContent = i;
    ul.appendChild(li);
  }
  document.querySelector('#parent').appendChild(ul);
});`
    }]
  });

  Pr(468, "tables-creating", "Jadvallar yaratish", {
    theory: `<p>Jadval — ichma-ich sikl: tashqi sikl <code>tr</code> (qatorlar), ichki sikl <code>td</code> (katakchalar).</p>`,
    examples: [{
      title: "3x4 jadval",
      html: `<div id="parent"></div>`,
      css: `td { border: 1px solid #999; width: 30px; height: 20px; }`,
      js: `let table = document.createElement('table');
for (let i = 0; i < 3; i++) {
  let tr = document.createElement('tr');
  for (let j = 0; j < 4; j++) {
    let td = document.createElement('td');
    tr.appendChild(td);
  }
  table.appendChild(tr);
}
document.querySelector('#parent').appendChild(table);`
    }],
    tasks: [{
      q: "5x5 jadval yarating; har bir katakchada <code>'x'</code> yozilsin.",
      html: `<div id="parent"></div>`,
      css: `td { border: 1px solid #999; padding: 3px 8px; }`,
      js: `let table = document.createElement('table');
for (let i = 0; i < 5; i++) {
  let tr = document.createElement('tr');
  for (let j = 0; j < 5; j++) {
    let td = document.createElement('td');
    td.textContent = 'x';
    tr.appendChild(td);
  }
  table.appendChild(tr);
}
document.querySelector('#parent').appendChild(table);`
    }]
  });

  Pr(469, "tables-consistent-filling", "Jadvalni ketma-ket to'ldirish", {
    theory: `<p>Katakchalarga ketma-ket sonlar yozish uchun sikllardan tashqarida umumiy hisoblagich ishlatiladi.</p>`,
    examples: [{
      title: "1 dan 12 gacha",
      html: `<div id="parent"></div>`,
      css: `td { border: 1px solid #999; padding: 3px 8px; }`,
      js: `let table = document.createElement('table');
let k = 1;
for (let i = 0; i < 3; i++) {
  let tr = document.createElement('tr');
  for (let j = 0; j < 4; j++) {
    let td = document.createElement('td');
    td.textContent = k++;
    tr.appendChild(td);
  }
  table.appendChild(tr);
}
document.querySelector('#parent').appendChild(table);`
    }],
    tasks: [{
      q: "Ko'paytirish jadvali (1–9) ni yarating: katakchada <code>i * j</code>.",
      html: `<div id="parent"></div>`,
      css: `td { border: 1px solid #ccc; padding: 2px 6px; text-align: right; }`,
      js: `let table = document.createElement('table');
for (let i = 1; i <= 9; i++) {
  let tr = document.createElement('tr');
  for (let j = 1; j <= 9; j++) {
    let td = document.createElement('td');
    td.textContent = i * j;
    tr.appendChild(td);
  }
  table.appendChild(tr);
}
document.querySelector('#parent').appendChild(table);`
    }]
  });

  Pr(470, "table-creating-via-array", "Massivdan jadval yaratish", {
    theory: `<p>Ikki o'lchovli massivdan jadval: har bir ichki massiv — qator, uning elementlari — katakchalar.</p>`,
    examples: [{
      title: "2D massiv → jadval",
      html: `<div id="parent"></div>`,
      css: `td { border: 1px solid #999; padding: 3px 8px; }`,
      js: `let arr = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
let table = document.createElement('table');
for (let row of arr) {
  let tr = document.createElement('tr');
  for (let cell of row) {
    let td = document.createElement('td');
    td.textContent = cell;
    tr.appendChild(td);
  }
  table.appendChild(tr);
}
document.querySelector('#parent').appendChild(table);`
    }],
    tasks: [{
      q: "Oldingi jadvalda katakcha bosilganda uning qiymati kvadratga ko'tarilsin.",
      html: `<div id="parent"></div>`,
      css: `td { border: 1px solid #999; padding: 3px 8px; cursor: pointer; }`,
      js: `let arr = [[1, 2], [3, 4]];
let table = document.createElement('table');
for (let row of arr) {
  let tr = document.createElement('tr');
  for (let cell of row) {
    let td = document.createElement('td');
    td.textContent = cell;
    td.addEventListener('click', function() {
      this.textContent = this.textContent ** 2;
    });
    tr.appendChild(td);
  }
  table.appendChild(tr);
}
document.querySelector('#parent').appendChild(table);`
    }]
  });

  const workers = `let employees = [
  {name: 'Ali', age: 30, salary: 400},
  {name: 'Vali', age: 26, salary: 500},
  {name: 'Gani', age: 32, salary: 600},
];`;

  Pr(471, "table-creating-via-objects-array", "Obyektlar massividan jadval", {
    theory: `<p>Obyektlar massivi — jadvalning tabiiy ko'rinishi: har bir obyekt — qator, xususiyatlari — ustunlar.</p>`,
    examples: [{
      title: "Xodimlar jadvali",
      html: `<table id="table"></table>`,
      css: `td, th { border: 1px solid #999; padding: 3px 8px; }`,
      js: workers + `
let table = document.querySelector('#table');
for (let emp of employees) {
  let tr = document.createElement('tr');
  for (let key of ['name', 'age', 'salary']) {
    let td = document.createElement('td');
    td.textContent = emp[key];
    tr.appendChild(td);
  }
  table.appendChild(tr);
}`
    }],
    tasks: [
      { q: "Xodimlar jadvalini sarlavha qatori (<code>th</code>) bilan chiqaring.", html: `<table id="table"></table>`, css: `td, th { border: 1px solid #999; padding: 3px 8px; }`, js: workers + `
let table = document.querySelector('#table');
table.insertAdjacentHTML('beforeEnd', '<tr><th>Ism</th><th>Yosh</th><th>Maosh</th></tr>');
for (let emp of employees) {
  let tr = document.createElement('tr');
  for (let key of ['name', 'age', 'salary']) {
    let td = document.createElement('td');
    td.textContent = emp[key];
    tr.appendChild(td);
  }
  table.appendChild(tr);
}` },
      { q: "Yosh katakchasi bosilganda 1 ga, maosh katakchasi bosilganda 10% ga oshsin.", html: `<table id="table"></table>`, css: `td { border: 1px solid #999; padding: 3px 8px; cursor: pointer; }`, js: workers + `
let table = document.querySelector('#table');
for (let emp of employees) {
  let tr = document.createElement('tr');
  for (let key of ['name', 'age', 'salary']) {
    let td = document.createElement('td');
    td.textContent = emp[key];
    if (key === 'age') {
      td.addEventListener('click', function() { this.textContent = Number(this.textContent) + 1; });
    } else if (key === 'salary') {
      td.addEventListener('click', function() { this.textContent = Math.round(this.textContent * 1.1); });
    }
    tr.appendChild(td);
  }
  table.appendChild(tr);
}` }
    ]
  });

  Pr(472, "table-rows-cols-adding", "Jadvalga qator va ustun qo'shish", {
    theory: `<p>Yangi qator: <code>tr</code> yaratib, katakchalar sonini birinchi qatordan olamiz. Yangi ustun: har bir <code>tr</code> ga bittadan <code>td</code> qo'shamiz.</p>`,
    examples: [{
      title: "Qator va ustun",
      html: `<table id="table">
  <tr><td>1</td><td>2</td></tr>
  <tr><td>3</td><td>4</td></tr>
</table>
<button id="row">+ qator</button>
<button id="col">+ ustun</button>`,
      css: `td { border: 1px solid #999; width: 30px; height: 20px; }`,
      js: `let table = document.querySelector('#table');
document.querySelector('#row').addEventListener('click', function() {
  let cols = table.rows[0].cells.length;
  let tr = document.createElement('tr');
  for (let i = 0; i < cols; i++) tr.appendChild(document.createElement('td'));
  table.appendChild(tr);
});
document.querySelector('#col').addEventListener('click', function() {
  for (let tr of table.querySelectorAll('tr')) {
    tr.appendChild(document.createElement('td'));
  }
});`
    }],
    tasks: [{
      q: "Jadval oxiriga har bir qatorning yig'indisini ko'rsatuvchi ustun qo'shing.",
      html: `<table id="table">
  <tr><td>1</td><td>2</td><td>3</td></tr>
  <tr><td>4</td><td>5</td><td>6</td></tr>
</table>`,
      css: `td { border: 1px solid #999; padding: 3px 8px; }`,
      js: `for (let tr of document.querySelectorAll('#table tr')) {
  let sum = 0;
  for (let td of tr.querySelectorAll('td')) sum += Number(td.textContent);
  let td = document.createElement('td');
  td.textContent = sum;
  td.style.fontWeight = 'bold';
  tr.appendChild(td);
}`
    }]
  });

  Pr(473, "tables-cells-modification", "Jadval katakchalarini o'zgartirish", {
    theory: `<p>Barcha katakchalarni <code>querySelectorAll('td')</code> bilan olib, ularning qiymati yoki stilini o'zgartiramiz.</p>`,
    examples: [{
      title: "Juft sonlarni belgilash",
      html: `<table id="table">
  <tr><td>1</td><td>2</td><td>3</td></tr>
  <tr><td>4</td><td>5</td><td>6</td></tr>
</table>`,
      css: `td { border: 1px solid #999; padding: 3px 8px; }`,
      js: `for (let td of document.querySelectorAll('#table td')) {
  if (td.textContent % 2 === 0) td.style.background = '#cfc';
}`
    }],
    tasks: [{
      q: "Tugma bosilganda barcha katakchalardagi sonlar ikki baravar oshsin.",
      html: `<table id="table">
  <tr><td>1</td><td>2</td></tr>
  <tr><td>3</td><td>4</td></tr>
</table>
<button id="btn">x2</button>`,
      css: `td { border: 1px solid #999; padding: 3px 8px; }`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  for (let td of document.querySelectorAll('#table td')) {
    td.textContent = td.textContent * 2;
  }
});`
    }]
  });

  Pr(474, "new-elements-removing", "Yangi elementlarni o'chirish", {
    theory: `<p>Mavjud ham, yangi qo'shilgan ham elementlar bosilganda o'chishi uchun — yangi elementga ham ishlovchi ulash yoki delegatsiyadan foydalanish kerak.</p>`,
    examples: [{
      title: "Delegatsiya bilan",
      html: `<ul id="parent"><li>1</li><li>2</li></ul>`,
      js: `document.querySelector('#parent').addEventListener('click', function(e) {
  if (e.target.tagName === 'LI') e.target.remove();
});`
    }],
    tasks: [{
      q: "Tugma bosilganda ro'yxatga yangi element qo'shilsin; har qanday <code>li</code> (eski va yangi) bosilganda o'chirilsin.",
      html: `<ul id="parent">
  <li>1</li>
  <li>2</li>
  <li>3</li>
</ul>
<input type="submit" id="button" value="Qo'shish">`,
      js: `let parent = document.querySelector('#parent');
function remove() { this.remove(); }
for (let li of parent.children) li.addEventListener('click', remove);
document.querySelector('#button').addEventListener('click', function() {
  let li = document.createElement('li');
  li.textContent = 'yangi';
  li.addEventListener('click', remove);
  parent.appendChild(li);
});`
    }]
  });

  Pr(475, "removing-link", "O'chirish havolasi", {
    theory: `<p>Har bir element yoniga "o'chirish" havolasi qo'yiladi; bosilganda havola joylashgan element o'chiriladi (<code>parentElement</code>).</p>`,
    examples: [{
      title: "Havola bilan o'chirish",
      html: `<ul>
  <li>Olma <a href="#">x</a></li>
  <li>Nok <a href="#">x</a></li>
</ul>`,
      js: `for (let a of document.querySelectorAll('a')) {
  a.addEventListener('click', function(e) {
    e.preventDefault();
    this.parentElement.remove();
  });
}`
    }],
    tasks: [{
      q: "Jadvalning har bir qatoridagi o'chirish havolasi bosilganda butun qator (<code>tr</code>) o'chsin.",
      html: `<table>
  <tr><td>Ali</td><td><a href="#">o'chirish</a></td></tr>
  <tr><td>Vali</td><td><a href="#">o'chirish</a></td></tr>
</table>`,
      js: `for (let a of document.querySelectorAll('a')) {
  a.addEventListener('click', function(e) {
    e.preventDefault();
    this.closest('tr').remove();
  });
}`
    }]
  });

  Pr(476, "creating-removing-links", "O'chirish havolalarini yaratish", {
    theory: `<p>O'chirish havolalarini JS bilan yaratib, har bir elementga qo'shamiz.</p>`,
    examples: [{
      title: "Havolalarni qo'shish",
      html: `<ul id="list"><li>a</li><li>b</li><li>c</li></ul>`,
      js: `for (let li of document.querySelectorAll('#list li')) {
  let a = document.createElement('a');
  a.href = '#';
  a.textContent = ' [x]';
  a.addEventListener('click', function(e) {
    e.preventDefault();
    li.remove();
  });
  li.appendChild(a);
}`
    }],
    tasks: [{
      q: "Inputdagi matnni ro'yxatga qo'shuvchi to-do yasang; har bir bandda o'chirish havolasi bo'lsin.",
      html: `<input id="inp" placeholder="vazifa">
<button id="btn">Qo'shish</button>
<ul id="list"></ul>`,
      js: `let list = document.querySelector('#list');
let inp = document.querySelector('#inp');
document.querySelector('#btn').addEventListener('click', function() {
  let li = document.createElement('li');
  li.textContent = inp.value + ' ';
  let a = document.createElement('a');
  a.href = '#';
  a.textContent = "o'chirish";
  a.addEventListener('click', function(e) {
    e.preventDefault();
    li.remove();
  });
  li.appendChild(a);
  list.appendChild(li);
  inp.value = '';
});`
    }]
  });

  Pr(477, "single-element-editing", "Alohida elementni tahrirlash", {
    theory: `<p>Tahrirlash usuli: element bosilganda uning ichiga joriy matnli <code>input</code> qo'yiladi; fokus ketganda input qiymati elementga qaytariladi.</p>`,
    examples: [{
      title: "Bosib tahrirlash",
      html: `<p id="elem">Meni bosib tahrirlang</p>`,
      js: `let elem = document.querySelector('#elem');
elem.addEventListener('click', function func() {
  let input = document.createElement('input');
  input.value = elem.textContent;
  elem.textContent = '';
  elem.appendChild(input);
  input.focus();
  elem.removeEventListener('click', func);      // input ichida bosish qayta ishga tushirmasin
  input.addEventListener('blur', function() {
    elem.textContent = this.value;
    elem.addEventListener('click', func);
  });
});`
    }],
    tasks: [{
      q: "Oldingi misolni Enter bosilganda ham saqlanadigan qiling.",
      html: `<p id="elem">Tahrirlanadigan matn</p>`,
      js: `let elem = document.querySelector('#elem');
elem.addEventListener('click', function func() {
  let input = document.createElement('input');
  input.value = elem.textContent;
  elem.textContent = '';
  elem.appendChild(input);
  input.focus();
  elem.removeEventListener('click', func);
  function save() {
    elem.textContent = input.value;
    elem.addEventListener('click', func);
  }
  input.addEventListener('blur', save);
  input.addEventListener('keydown', e => { if (e.key === 'Enter') input.blur(); });
});`
    }]
  });

  Pr(478, "edit-hiding-text", "Tahrirda matnni yashirish", {
    theory: `<p>Boshqa usul: matn va input oldindan sahifada bo'ladi; tahrir paytida matn <code>display: none</code> bilan yashiriladi, input ko'rsatiladi.</p>`,
    examples: [{
      title: "Ko'rsatish/yashirish",
      html: `<span id="text">Ism Familiya</span>
<input id="inp" style="display:none">`,
      js: `let text = document.querySelector('#text');
let inp = document.querySelector('#inp');
text.addEventListener('click', function() {
  inp.value = this.textContent;
  this.style.display = 'none';
  inp.style.display = '';
  inp.focus();
});
inp.addEventListener('blur', function() {
  text.textContent = this.value;
  this.style.display = 'none';
  text.style.display = '';
});`
    }],
    tasks: [{
      q: "Tahrirlash tugmasi bilan: tugma bosilganda input ko'rinsin, \"Saqlash\" bosilganda matn yangilansin.",
      html: `<span id="text">Salom</span>
<input id="inp" style="display:none">
<button id="btn">Tahrirlash</button>`,
      js: `let text = document.querySelector('#text');
let inp = document.querySelector('#inp');
let btn = document.querySelector('#btn');
btn.addEventListener('click', function() {
  if (inp.style.display === 'none') {
    inp.value = text.textContent;
    text.style.display = 'none';
    inp.style.display = '';
    this.textContent = 'Saqlash';
  } else {
    text.textContent = inp.value;
    inp.style.display = 'none';
    text.style.display = '';
    this.textContent = 'Tahrirlash';
  }
});`
    }]
  });

  Pr(479, "elements-group-editing", "Elementlar guruhini tahrirlash", {
    theory: `<p>Tahrirlash funksiyasini bitta elementga emas, bir nechta elementga ulash uchun uni <code>this</code> orqali umumiy qilamiz.</p>`,
    examples: [{
      title: "Har bir li tahrirlanadi",
      html: `<ul><li>bir</li><li>ikki</li><li>uch</li></ul>`,
      js: `function edit() {
  let li = this;
  let input = document.createElement('input');
  input.value = li.textContent;
  li.textContent = '';
  li.appendChild(input);
  input.focus();
  li.removeEventListener('click', edit);
  input.addEventListener('blur', function() {
    li.textContent = this.value;
    li.addEventListener('click', edit);
  });
}
for (let li of document.querySelectorAll('li')) li.addEventListener('click', edit);`
    }],
    tasks: [{
      q: "Jadval katakchalarini xuddi shunday tahrirlanadigan qiling.",
      html: `<table><tr><td>1</td><td>2</td></tr><tr><td>3</td><td>4</td></tr></table>`,
      css: `td { border: 1px solid #999; padding: 3px 8px; min-width: 40px; }`,
      js: `function edit() {
  let td = this;
  let input = document.createElement('input');
  input.size = 4;
  input.value = td.textContent;
  td.textContent = '';
  td.appendChild(input);
  input.focus();
  td.removeEventListener('click', edit);
  input.addEventListener('blur', function() {
    td.textContent = this.value;
    td.addEventListener('click', edit);
  });
}
for (let td of document.querySelectorAll('td')) td.addEventListener('click', edit);`
    }]
  });

  Pr(480, "removing-and-editing-together", "O'chirish va tahrirlash birga", {
    theory: `<p>Har bir bandda matn (tahrirlanadi) va o'chirish havolasi bo'lishi uchun matnni alohida <code>span</code> ga o'raymiz.</p>`,
    examples: [{
      title: "span + havola",
      html: `<ul id="list"></ul>`,
      js: `let list = document.querySelector('#list');
for (let text of ['olma', 'nok']) {
  let li = document.createElement('li');
  let span = document.createElement('span');
  span.textContent = text;
  span.addEventListener('click', function() {
    let v = prompt('Yangi matn', this.textContent);
    if (v !== null) this.textContent = v;
  });
  let a = document.createElement('a');
  a.href = '#';
  a.textContent = ' [x]';
  a.addEventListener('click', e => { e.preventDefault(); li.remove(); });
  li.append(span, a);
  list.appendChild(li);
}`
    }],
    tasks: [{
      q: "Shu ro'yxatga yangi band qo'shish uchun input va tugma qo'shing (yangi bandlar ham tahrirlanadigan va o'chiriladigan bo'lsin).",
      html: `<input id="inp"> <button id="btn">Qo'shish</button>
<ul id="list"></ul>`,
      js: `let list = document.querySelector('#list');
function addItem(text) {
  let li = document.createElement('li');
  let span = document.createElement('span');
  span.textContent = text;
  span.addEventListener('dblclick', function() {
    let v = prompt('Yangi matn', this.textContent);
    if (v !== null) this.textContent = v;
  });
  let a = document.createElement('a');
  a.href = '#';
  a.textContent = ' [x]';
  a.addEventListener('click', e => { e.preventDefault(); li.remove(); });
  li.append(span, a);
  list.appendChild(li);
}
document.querySelector('#btn').addEventListener('click', function() {
  let inp = document.querySelector('#inp');
  addItem(inp.value);
  inp.value = '';
});`
    }]
  });

  Pr(481, "elements-stylization", "Elementlarni stillash", {
    theory: `<p>Amaliy masala: har bir element yoniga havola qo'yib, bosilganda elementning stilini o'zgartirish (masalan, matnni ustidan chizish).</p>`,
    examples: [{
      title: "Ustidan chizish",
      html: `<p>text1</p>
<p>text2</p>
<p>text3</p>`,
      js: `for (let p of document.querySelectorAll('p')) {
  let span = document.createElement('span');
  span.textContent = p.textContent;
  p.textContent = '';
  let a = document.createElement('a');
  a.href = '#';
  a.textContent = ' [bajarildi]';
  a.addEventListener('click', function(e) {
    e.preventDefault();
    span.style.textDecoration = 'line-through';   // havola emas, faqat matn
  });
  p.append(span, a);
}`
    }],
    tasks: [
      { q: "Oldingi masalani o'zgartiring: havola bosilgach u paragrafdan o'chirilsin.", html: `<p>text1</p>
<p>text2</p>`, js: `for (let p of document.querySelectorAll('p')) {
  let a = document.createElement('a');
  a.href = '#';
  a.textContent = ' [x]';
  a.addEventListener('click', function(e) {
    e.preventDefault();
    this.remove();
    p.style.textDecoration = 'line-through';
  });
  p.appendChild(a);
}` },
      { q: "Jadvalga havolali ustun qo'shing: bosilganda qator yashil bo'lsin, ikkinchi bosishda bekor qilinsin.", html: `<table>
  <tr><td>Ali</td><td>30</td></tr>
  <tr><td>Vali</td><td>25</td></tr>
</table>`, css: `td { border: 1px solid #999; padding: 3px 8px; }`, js: `for (let tr of document.querySelectorAll('tr')) {
  let td = document.createElement('td');
  let a = document.createElement('a');
  a.href = '#';
  a.textContent = 'belgilash';
  a.addEventListener('click', function(e) {
    e.preventDefault();
    tr.style.background = tr.style.background ? '' : 'lightgreen';
  });
  td.appendChild(a);
  tr.appendChild(td);
}` }
    ]
  });

  Pr(482, "hide-show-button", "Yashirish va ko'rsatish tugmalari", {
    theory: `<p>Element ko'rinishini <code>display</code> yoki klass (<code>hidden</code>) bilan boshqaramiz.</p>`,
    examples: [{
      title: "Yashirish/ko'rsatish",
      html: `<p id="elem">Yashirin matn</p>
<button id="hide">Yashirish</button>
<button id="show">Ko'rsatish</button>`,
      js: `let elem = document.querySelector('#elem');
document.querySelector('#hide').addEventListener('click', () => elem.style.display = 'none');
document.querySelector('#show').addEventListener('click', () => elem.style.display = '');`
    }],
    tasks: [{
      q: "Bitta tugma bilan: bosilganda element yashirinsin/ko'rinsin, tugma matni ham mos o'zgarsin.",
      html: `<p id="elem">Matn</p>
<button id="btn">Yashirish</button>`,
      css: `.hidden { display: none; }`,
      js: `let elem = document.querySelector('#elem');
document.querySelector('#btn').addEventListener('click', function() {
  elem.classList.toggle('hidden');
  this.textContent = elem.classList.contains('hidden') ? "Ko'rsatish" : 'Yashirish';
});`
    }]
  });

  Pr(483, "many-elements-with-showing-buttons", "Ko'rsatish tugmali ko'p elementlar", {
    theory: `<p>Har bir element uchun o'z tugmasi: tugma o'ziga tegishli elementni (masalan, keyingi qo'shnini) boshqaradi.</p>`,
    examples: [{
      title: "Akkordeon",
      html: `<div class="item"><button>Savol 1</button><p class="answer hidden">Javob 1</p></div>
<div class="item"><button>Savol 2</button><p class="answer hidden">Javob 2</p></div>`,
      css: `.hidden { display: none; }`,
      js: `for (let btn of document.querySelectorAll('.item button')) {
  btn.addEventListener('click', function() {
    this.nextElementSibling.classList.toggle('hidden');
  });
}`
    }],
    tasks: [{
      q: "Oldingi misolni bir vaqtda faqat bitta javob ochiq turadigan qiling.",
      html: `<div class="item"><button>1</button><p class="answer hidden">A</p></div>
<div class="item"><button>2</button><p class="answer hidden">B</p></div>
<div class="item"><button>3</button><p class="answer hidden">C</p></div>`,
      css: `.hidden { display: none; }`,
      js: `let answers = document.querySelectorAll('.answer');
for (let btn of document.querySelectorAll('.item button')) {
  btn.addEventListener('click', function() {
    let mine = this.nextElementSibling;
    for (let a of answers) {
      if (a !== mine) a.classList.add('hidden');
    }
    mine.classList.toggle('hidden');
  });
}`
    }]
  });

  Pr(484, "elements-activations", "Elementlarni faollashtirish", {
    theory: `<p>Element bosilganda unga <code>active</code> klassi qo'shiladi. Ko'pincha bir guruhda faqat bitta faol element bo'ladi (tablar, menyular).</p>`,
    examples: [{
      title: "Bitta faol element",
      html: `<ul id="menu"><li>Bosh sahifa</li><li>Kurslar</li><li>Aloqa</li></ul>`,
      css: `li { cursor: pointer; } .active { color: white; background: teal; }`,
      js: `let items = document.querySelectorAll('#menu li');
for (let li of items) {
  li.addEventListener('click', function() {
    for (let other of items) other.classList.remove('active');
    this.classList.add('active');
  });
}`
    }],
    tasks: [{
      q: "Paragraflar bosilganda faollashsin (bir nechtasi faol bo'lishi mumkin); faollar sonini pastda ko'rsating.",
      html: `<p>1</p><p>2</p><p>3</p><p>4</p>
<div id="out">Faol: 0</div>`,
      css: `p { cursor: pointer; } .active { background: gold; }`,
      js: `let out = document.querySelector('#out');
for (let p of document.querySelectorAll('p')) {
  p.addEventListener('click', function() {
    this.classList.toggle('active');
    out.textContent = 'Faol: ' + document.querySelectorAll('p.active').length;
  });
}`
    }]
  });

  Pr(485, "activation-styles-alternation", "Faollashtirish stillarini almashtirish", {
    theory: `<p>Har bosishda element bir nechta holat orasida aylanishi mumkin: masalan, oddiy → yashil → qizil → oddiy.</p>`,
    examples: [{
      title: "Uch holat",
      html: `<p>Meni bir necha marta bosing</p>`,
      css: `.green { background: #cfc; } .red { background: #fcc; }`,
      js: `let states = ['', 'green', 'red'];
let p = document.querySelector('p');
let i = 0;
p.addEventListener('click', function() {
  if (states[i]) this.classList.remove(states[i]);
  i = (i + 1) % states.length;
  if (states[i]) this.classList.add(states[i]);
});`
    }],
    tasks: [{
      q: "Jadval katakchalari bosilganda navbat bilan qizil va yashil bo'yalsin (birinchi bosish — qizil, ikkinchisi — yashil, ...).",
      html: `<table><tr><td>1</td><td>2</td><td>3</td></tr><tr><td>4</td><td>5</td><td>6</td></tr></table>`,
      css: `td { border: 1px solid #999; padding: 6px 12px; cursor: pointer; }`,
      js: `let color = 'red';
for (let td of document.querySelectorAll('td')) {
  td.addEventListener('click', function() {
    this.style.background = color;
    color = color === 'red' ? 'green' : 'red';
  });
}`
    }]
  });

  Pr(486, "elements-changing-training", "Amaliyot: elementlarni o'zgartirish", {
    theory: `<p>DOM bo'yicha aralash amaliy masalalar.</p>`,
    examples: [{
      title: "Sonlarni oshirish",
      html: `<p>1</p><p>2</p><p>3</p>`,
      js: `for (let p of document.querySelectorAll('p')) {
  p.addEventListener('click', function() {
    this.textContent = Number(this.textContent) + 1;
  });
}`
    }],
    tasks: [
      { q: "Paragraflar bosilganda ulardagi son kvadratga ko'tarilsin, lekin har biri faqat bir marta.", html: `<p>2</p><p>3</p><p>4</p>`, js: `for (let p of document.querySelectorAll('p')) {
  p.addEventListener('click', function func() {
    this.textContent = this.textContent ** 2;
    this.removeEventListener('click', func);
  });
}` },
      { q: "Input va ro'yxat: Enter bosilganda input matni ro'yxat <b>boshiga</b> qo'shilsin, bo'sh matn qo'shilmasin.", html: `<input id="inp">
<ul id="list"></ul>`, js: `let list = document.querySelector('#list');
document.querySelector('#inp').addEventListener('keydown', function(e) {
  if (e.key === 'Enter' && this.value.trim() !== '') {
    let li = document.createElement('li');
    li.textContent = this.value;
    list.prepend(li);
    this.value = '';
  }
});` }
    ]
  });
})();
