/* Darslar 487–505: DOM uchun funksiyalar va yopilmalar orqali modullar */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const U = "https://code.mu/ru/javascript/book/prime/";
  const Fn = add("DOM: Funksiyalar", U + "dom/functions/");
  const Md = add("Modullar", U + "modules/");

  Fn(487, "dom-element-functions", "DOM element bilan ishlash funksiyalari", {
    theory: `<p>Takrorlanadigan DOM amallarini funksiyaga chiqaramiz. Masalan, selektor va matn qabul qilib, elementga matn yozuvchi funksiya.</p>`,
    examples: [{
      title: "setText funksiyasi",
      html: `<p id="a"></p><p id="b"></p>`,
      js: `function setText(selector, text) {
  document.querySelector(selector).textContent = text;
}
setText('#a', 'birinchi');
setText('#b', 'ikkinchi');`
    }],
    tasks: [{
      q: "Selektor va rang qabul qilib, element fonini shu rangga bo'yaydigan funksiya yozing.",
      html: `<p id="elem">Matn</p>`,
      js: `function setBg(selector, color) {
  document.querySelector(selector).style.background = color;
}
setBg('#elem', 'lightyellow');`
    }]
  });

  Fn(488, "elements-group-functions", "Elementlar guruhi bilan ishlash funksiyalari", {
    theory: `<p>Funksiya selektor bo'yicha <b>barcha</b> elementlarni topib, har biriga amal qo'llashi mumkin.</p>`,
    examples: [{
      title: "Guruhga matn",
      html: `<p class="www"></p><p class="www"></p><p class="www"></p>`,
      js: `function setTextAll(selector, text) {
  for (let elem of document.querySelectorAll(selector)) {
    elem.textContent = text;
  }
}
setTextAll('.www', 'hammasiga bir xil');`
    }],
    tasks: [{
      q: "Selektor bo'yicha topilgan elementlarga klass qo'shuvchi <code>addClassAll(selector, cls)</code> funksiyasini yozing.",
      html: `<li>a</li><li>b</li>`,
      css: `.red { color: red; }`,
      js: `function addClassAll(selector, cls) {
  for (let el of document.querySelectorAll(selector)) {
    el.classList.add(cls);
  }
}
addClassAll('li', 'red');`
    }]
  });

  Fn(489, "callback-passing", "DOM bilan ishlash uchun callback uzatish", {
    theory: `<p>Universal funksiya: elementlarni topadi, lekin ular bilan <b>nima qilishni</b> callback hal qiladi.</p>`,
    examples: [{
      title: "forEach funksiyasi",
      html: `<p>1</p><p>2</p><p>3</p>`,
      js: `function forEach(selector, func) {
  for (let elem of document.querySelectorAll(selector)) {
    func(elem);
  }
}
forEach('p', function(elem) {
  elem.textContent += '!';
});`
    }],
    tasks: [{
      q: "Shu <code>forEach</code> bilan paragraflardagi sonlarni kvadratga ko'taring.",
      html: `<p>2</p><p>3</p><p>4</p>`,
      js: `function forEach(selector, func) {
  for (let elem of document.querySelectorAll(selector)) func(elem);
}
forEach('p', elem => elem.textContent = elem.textContent ** 2);`
    }]
  });

  Fn(490, "callback-sequence-number-passing", "Callback'ga tartib raqamini uzatish", {
    theory: `<p>Callback'ga element bilan birga uning <b>tartib raqami</b>ni ham berish mumkin.</p>`,
    examples: [{
      title: "Element va indeks",
      html: `<p>a</p><p>b</p><p>c</p>`,
      js: `function forEach(selector, func) {
  let elems = document.querySelectorAll(selector);
  for (let i = 0; i < elems.length; i++) {
    func(elems[i], i);
  }
}
forEach('p', (elem, i) => console.log(i, elem.textContent));`
    }],
    tasks: [{
      q: "<code>forEach</code> bilan har bir paragraf boshiga uning tartib raqamini (1 dan) qo'shing.",
      html: `<p>olma</p><p>nok</p><p>uzum</p>`,
      js: `function forEach(selector, func) {
  let elems = document.querySelectorAll(selector);
  for (let i = 0; i < elems.length; i++) func(elems[i], i);
}
forEach('p', function(elem, i) {
  elem.textContent = (i + 1) + '. ' + elem.textContent;
});`
    }]
  });

  Fn(491, "passing-element-as-parameter", "Elementni parametr sifatida uzatish", {
    theory: `<p>Selektor o'rniga tayyor <b>element</b>ni uzatish funksiyani moslashuvchan qiladi: element qanday topilganining ahamiyati yo'q.</p>`,
    examples: [{
      title: "Element parametr",
      html: `<p id="elem">matn</p>`,
      js: `function highlight(elem) {
  elem.style.background = 'yellow';
}
highlight(document.querySelector('#elem'));`
    }],
    tasks: [{
      q: "Element va son qabul qilib, element matnini shuncha marta takrorlaydigan funksiya yozing.",
      html: `<span id="elem">ab</span>`,
      js: `function repeatText(elem, n) {
  elem.textContent = elem.textContent.repeat(n);
}
repeatText(document.querySelector('#elem'), 3);   // 'ababab'`
    }]
  });

  Fn(492, "passing-group-as-parameter", "Elementlar guruhini parametr sifatida uzatish", {
    theory: `<p>Funksiyaga <code>querySelectorAll</code> natijasini (yoki massivni) berib, uni ichida aylanish mumkin.</p>`,
    examples: [{
      title: "Guruh parametr",
      html: `<li>1</li><li>2</li><li>3</li>`,
      js: `function sumTexts(elems) {
  let sum = 0;
  for (let el of elems) sum += Number(el.textContent);
  return sum;
}
console.log(sumTexts(document.querySelectorAll('li')));   // 6`
    }],
    tasks: [{
      q: "Elementlar guruhi va callback qabul qilib, callback <code>true</code> qaytargan elementlarni yashiradigan funksiya yozing.",
      html: `<p>1</p><p>12</p><p>5</p><p>30</p>`,
      js: `function hideIf(elems, cond) {
  for (let el of elems) {
    if (cond(el)) el.style.display = 'none';
  }
}
hideIf(document.querySelectorAll('p'), el => Number(el.textContent) > 10);`
    }]
  });

  Fn(493, "tables-creating-function", "HTML jadval yaratuvchi funksiya", {
    theory: `<p><code>createTable(rows, cols, parent)</code> — berilgan o'lchamdagi jadvalni yaratib, ota elementga qo'shuvchi funksiya.</p>`,
    examples: [{
      title: "createTable",
      html: `<div id="parent"></div>`,
      css: `td { border: 1px solid #999; width: 25px; height: 18px; }`,
      js: `function createTable(rows, cols, parent) {
  let table = document.createElement('table');
  for (let i = 0; i < rows; i++) {
    let tr = document.createElement('tr');
    for (let j = 0; j < cols; j++) {
      tr.appendChild(document.createElement('td'));
    }
    table.appendChild(tr);
  }
  parent.appendChild(table);
}
createTable(3, 5, document.querySelector('#parent'));`
    }],
    tasks: [{
      q: "Funksiyani shunday o'zgartiringki, katakchalarga ketma-ket raqamlar yozilsin; 2x6 jadval bilan sinang.",
      html: `<div id="parent"></div>`,
      css: `td { border: 1px solid #999; padding: 2px 6px; }`,
      js: `function createTable(rows, cols, parent) {
  let table = document.createElement('table');
  let k = 1;
  for (let i = 0; i < rows; i++) {
    let tr = document.createElement('tr');
    for (let j = 0; j < cols; j++) {
      let td = document.createElement('td');
      td.textContent = k++;
      tr.appendChild(td);
    }
    table.appendChild(tr);
  }
  parent.appendChild(table);
}
createTable(2, 6, document.querySelector('#parent'));`
    }]
  });

  Fn(494, "returning-table", "Funksiyadan jadval qaytarish", {
    theory: `<p>Funksiya jadvalni o'zi qo'shmasdan, <b>qaytarsa</b> yaxshiroq — uni qayerga va qanday qo'yishni chaqiruvchi hal qiladi.</p>`,
    examples: [{
      title: "return table",
      html: `<div id="parent"></div>`,
      css: `td { border: 1px solid #999; width: 25px; height: 18px; }`,
      js: `function createTable(rows, cols) {
  let table = document.createElement('table');
  for (let i = 0; i < rows; i++) {
    let tr = document.createElement('tr');
    for (let j = 0; j < cols; j++) tr.appendChild(document.createElement('td'));
    table.appendChild(tr);
  }
  return table;
}
document.querySelector('#parent').appendChild(createTable(2, 3));`
    }],
    tasks: [{
      q: "<code>createTable</code> bilan yangi jadval yaratib, uni div oxiriga (paragraflardan keyin) qo'shing.",
      html: `<div id="elem">
  <p>1</p>
  <p>2</p>
  <p>3</p>
</div>`,
      css: `td { border: 1px solid #999; width: 25px; height: 18px; }`,
      js: `function createTable(rows, cols) {
  let table = document.createElement('table');
  for (let i = 0; i < rows; i++) {
    let tr = document.createElement('tr');
    for (let j = 0; j < cols; j++) tr.appendChild(document.createElement('td'));
    table.appendChild(tr);
  }
  return table;
}
document.querySelector('#elem').append(createTable(3, 3));`
    }]
  });

  Fn(495, "tables-creating-function-array", "Massivdan jadval yaratuvchi funksiya", {
    theory: `<p>Funksiya ikki o'lchovli massiv qabul qilib, undan jadval yasab qaytaradi.</p>`,
    examples: [{
      title: "createTableFromArray",
      html: `<div id="parent"></div>`,
      css: `td { border: 1px solid #999; padding: 2px 8px; }`,
      js: `function createTableFromArray(arr) {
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
  return table;
}
document.querySelector('#parent').appendChild(createTableFromArray([[1, 2], [3, 4], [5, 6]]));`
    }],
    tasks: [{
      q: "Obyektlar massivi va ustun kalitlari massivini qabul qilib jadval yasaydigan funksiya yozing.",
      html: `<div id="parent"></div>`,
      css: `td { border: 1px solid #999; padding: 2px 8px; }`,
      js: `function createTable(objs, keys) {
  let table = document.createElement('table');
  for (let obj of objs) {
    let tr = document.createElement('tr');
    for (let key of keys) {
      let td = document.createElement('td');
      td.textContent = obj[key];
      tr.appendChild(td);
    }
    table.appendChild(tr);
  }
  return table;
}
let users = [{name: 'Ali', age: 20}, {name: 'Vali', age: 25}];
document.querySelector('#parent').appendChild(createTable(users, ['name', 'age']));`
    }]
  });

  /* ---------- Modullar ---------- */

  Md(496, "variables-conflicts", "O'zgaruvchilar to'qnashuvi", {
    theory: `<p>Sahifaga bir nechta skript ulanganda, ular global sohada bir xil nomli o'zgaruvchi yoki funksiya e'lon qilishi mumkin — bittasi ikkinchisini <b>buzadi</b>. Bunga to'qnashuv deyiladi.</p>`,
    examples: [{
      title: "Ikki skript — bitta nom",
      js: `// 1-skript
var counter = 0;
function inc() { counter++; }

// 2-skript (boshqa dasturchi yozgan)
var counter = 'matn';     // 1-skriptning o'zgaruvchisini buzdi!

inc();
console.log(counter);     // NaN — kutilmagan natija ('matn'++ son emas)`
    }],
    tasks: [{
      q: "To'qnashuvning oldini olishning qanday yo'llarini bilasiz? Kod bilan ko'rsating.",
      js: `// Yechim: har bir skript kodini IIFE ichiga olish
;(function() {
  let counter = 0;
  console.log('1-skript:', ++counter);
})();
;(function() {
  let counter = 'matn';
  console.log('2-skript:', counter);
})();`
    }]
  });

  Md(497, "modules-clousures", "Yopilmalar orqali modullar", {
    theory: `<p><b>Modul</b> — o'z o'zgaruvchi va funksiyalarini tashqi koddan yashiradigan kod bo'lagi. Eng oddiy modul — IIFE: ichidagi hamma narsa lokal bo'ladi.</p>`,
    examples: [{
      title: "IIFE moduli",
      js: `;(function() {
  let str = 'modul o\\'zgaruvchisi';    // tashqaridan ko'rinmaydi
  function func() {
    console.log(str);
  }
  func();
})();
console.log(typeof str, typeof func);    // undefined undefined`
    }],
    tasks: [{
      q: "Ikki xil modulda bir xil nomli <code>func</code> funksiyasini e'lon qilib, to'qnashuv yo'qligini ko'rsating.",
      js: `;(function() {
  function func() { return 'A modul'; }
  console.log(func());
})();
;(function() {
  function func() { return 'B modul'; }
  console.log(func());
})();`
    }]
  });

  Md(498, "modules-clousures-usage", "Amaliy qo'llash", {
    theory: `<p>Amalda modul sahifadagi bitta vidjetni (masalan, hisoblagich) boshqaradi; uning o'zgaruvchilari boshqa skriptlar bilan aralashmaydi.</p>`,
    examples: [{
      title: "Hisoblagich vidjeti",
      html: `<button id="btn">0</button>`,
      js: `;(function() {
  let count = 0;
  let btn = document.querySelector('#btn');
  btn.addEventListener('click', function() {
    this.textContent = ++count;
  });
})();`
    }],
    tasks: [{
      q: "Modul ichida input va paragraf bilan ishlovchi \"jonli ko'rsatish\" vidjetini yozing.",
      html: `<input id="inp">
<p id="out"></p>`,
      js: `;(function() {
  let inp = document.querySelector('#inp');
  let out = document.querySelector('#out');
  inp.addEventListener('input', () => out.textContent = inp.value);
})();`
    }]
  });

  Md(499, "passing-parameters", "Parametrlar uzatish", {
    theory: `<p>IIFE moduliga tashqaridan qiymat argument sifatida beriladi: <code>;(function(x) {...})(qiymat);</code>.</p>`,
    examples: [{
      title: "Argumentli modul",
      js: `;(function(start, step) {
  let n = start;
  for (let i = 0; i < 3; i++) {
    console.log(n);
    n += step;
  }
})(10, 5);`
    }],
    tasks: [{
      q: "Hisoblagich moduliga boshlang'ich qiymatni parametr sifatida bering.",
      html: `<button id="btn"></button>`,
      js: `;(function(start) {
  let count = start;
  let btn = document.querySelector('#btn');
  btn.textContent = count;
  btn.addEventListener('click', () => btn.textContent = ++count);
})(100);`
    }]
  });

  Md(500, "passing-parent-elements", "Ota elementni uzatish", {
    theory: `<p>Modul o'zi ishlaydigan <b>ota elementni</b> parametr sifatida olsa, uni sahifaning istalgan joyida (va bir necha marta) qo'llash mumkin.</p>`,
    examples: [{
      title: "Bir modul — ikki joy",
      html: `<div id="a"><button>0</button></div>
<div id="b"><button>0</button></div>`,
      js: `function counter(parent) {
  let count = 0;
  let btn = parent.querySelector('button');
  btn.addEventListener('click', () => btn.textContent = ++count);
}
counter(document.querySelector('#a'));
counter(document.querySelector('#b'));    // mustaqil hisoblagich`
    }],
    tasks: [{
      q: "Ota element ichidagi barcha paragraflarni bosilganda belgilovchi modul yozing va uni ikki xil blokda ishlating.",
      html: `<div id="box1"><p>1</p><p>2</p></div>
<div id="box2"><p>3</p><p>4</p></div>`,
      css: `.on { background: gold; }`,
      js: `function marker(parent) {
  for (let p of parent.querySelectorAll('p')) {
    p.addEventListener('click', () => p.classList.toggle('on'));
  }
}
marker(document.querySelector('#box1'));
marker(document.querySelector('#box2'));`
    }]
  });

  Md(501, "passing-settings", "Modul sozlamalarini uzatish", {
    theory: `<p>Ko'p parametrlarni bitta <b>sozlamalar obyekti</b> sifatida uzatish qulay: <code>module({parent, color, step})</code>.</p>`,
    examples: [{
      title: "Sozlamalar obyekti",
      html: `<button id="btn">0</button>`,
      js: `function counter(options) {
  let count = options.start;
  let btn = document.querySelector(options.selector);
  btn.textContent = count;
  btn.addEventListener('click', function() {
    count += options.step;
    btn.textContent = count;
  });
}
counter({selector: '#btn', start: 0, step: 5});`
    }],
    tasks: [{
      q: "Rang almashtiruvchi modul: sozlamalarda selektor va ranglar massivi beriladi; har bosishda keyingi rang qo'llanadi.",
      html: `<div id="box" style="width:100px;height:50px;border:1px solid"></div>`,
      js: `function colorizer(options) {
  let elem = document.querySelector(options.selector);
  let i = 0;
  elem.addEventListener('click', function() {
    this.style.background = options.colors[i];
    i = (i + 1) % options.colors.length;
  });
}
colorizer({selector: '#box', colors: ['red', 'green', 'blue']});`
    }]
  });

  Md(502, "passing-settings-default-parameters", "Standart parametrlar", {
    theory: `<p>Sozlamalarga standart qiymat berish uchun obyekt destrukturizatsiyasi va standart qiymatlardan foydalanamiz: <code>function m({step = 1, start = 0} = {})</code>.</p>`,
    examples: [{
      title: "Standart sozlamalar",
      html: `<button id="a">a</button> <button id="b">b</button>`,
      js: `function counter({selector, start = 0, step = 1}) {
  let count = start;
  let btn = document.querySelector(selector);
  btn.textContent = count;
  btn.addEventListener('click', () => btn.textContent = count += step);
}
counter({selector: '#a'});                    // 0, 1, 2...
counter({selector: '#b', start: 10, step: 10}); // 10, 20, 30...`
    }],
    tasks: [{
      q: "Oldingi colorizer moduliga standart ranglar (<code>['red', 'green']</code>) qo'shing.",
      html: `<div id="box" style="width:100px;height:50px;border:1px solid"></div>`,
      js: `function colorizer({selector, colors = ['red', 'green']}) {
  let elem = document.querySelector(selector);
  let i = 0;
  elem.addEventListener('click', function() {
    this.style.background = colors[i];
    i = (i + 1) % colors.length;
  });
}
colorizer({selector: '#box'});`
    }]
  });

  Md(503, "variables-functions-export", "O'zgaruvchi va funksiyalarni eksport qilish", {
    theory: `<p>Moduldan tashqariga ba'zi narsalarni chiqarish (eksport) uchun ularni <code>window</code> ga yozish mumkin: <code>window.func = func;</code>. Qolganlari yashirin qoladi.</p>`,
    examples: [{
      title: "window orqali eksport",
      js: `;(function() {
  let secret = 'yashirin';
  function hello() {
    return 'salom';
  }
  window.hello = hello;      // faqat shu tashqariga chiqadi
})();
console.log(hello());              // 'salom'
console.log(typeof secret);        // 'undefined'`
    }],
    tasks: [{
      q: "Moduldan bitta o'zgaruvchi va ikkita funksiyani tashqariga eksport qiling.",
      js: `;(function() {
  let str1 = 'modul o\\'zgaruvchisi 1';
  let str2 = 'modul o\\'zgaruvchisi 2';
  function func1() { return 'func1'; }
  function func2() { return 'func2'; }
  function func3() { return 'func3'; }

  window.str1 = str1;
  window.func1 = func1;
  window.func2 = func2;
})();
console.log(str1, func1(), func2());`
    }]
  });

  Md(504, "variables-functions-export-object", "Modullarda obyektni eksport qilish", {
    theory: `<p>Har bir funksiyani alohida <code>window</code> ga yozish o'rniga, ularni bitta <b>obyektga</b> yig'ib eksport qilamiz — global sohada faqat bitta nom band bo'ladi.</p>`,
    examples: [{
      title: "Bitta obyekt",
      js: `;(function() {
  function sum(a, b) { return a + b; }
  function mul(a, b) { return a * b; }
  window.calc = {sum, mul};     // {sum: sum, mul: mul}
})();
console.log(calc.sum(2, 3), calc.mul(2, 3));`
    }],
    tasks: [{
      q: "Moduldan 4 ta funksiyani <code>utils</code> obyekti sifatida eksport qiling.",
      js: `;(function() {
  function func1() { return 1; }
  function func2() { return 2; }
  function func3() { return 3; }
  function func4() { return 4; }
  window.utils = {func1, func2, func3, func4};
})();
console.log(utils.func1() + utils.func4());   // 5`
    }]
  });

  Md(505, "libraries", "Yopilmalar orqali kutubxonalar", {
    theory: `<p>Kutubxona — foydali funksiyalar to'plami bo'lgan modul. Masalan, jQuery ham shu usulda yozilgan: barcha kod IIFE ichida, tashqariga faqat bitta obyekt (<code>$</code>) chiqariladi.</p>`,
    examples: [{
      title: "Mini kutubxona",
      html: `<p class="x">1</p><p class="x">2</p>`,
      js: `;(function() {
  function $(selector) {
    let elems = document.querySelectorAll(selector);
    return {
      text(value) { for (let e of elems) e.textContent = value; return this; },
      css(prop, value) { for (let e of elems) e.style[prop] = value; return this; },
    };
  }
  window.$ = $;
})();
$('.x').text('kutubxona orqali').css('color', 'purple');`
    }],
    tasks: [{
      q: "Satrlar bilan ishlovchi <code>str</code> kutubxonasini yozing: <code>ucfirst</code>, <code>reverse</code>, <code>count(str, ch)</code> funksiyalari bilan.",
      js: `;(function() {
  function ucfirst(s) { return s[0].toUpperCase() + s.slice(1); }
  function reverse(s) { return s.split('').reverse().join(''); }
  function count(s, ch) { return s.split(ch).length - 1; }
  window.str = {ucfirst, reverse, count};
})();
console.log(str.ucfirst('salom'), str.reverse('abc'), str.count('banana', 'a'));`
    }]
  });
})();
