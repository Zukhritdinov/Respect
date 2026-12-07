/* Darslar 364–366: kod yozish maslahatlari, xatolarni topish, praktikum */

LESSONS.push({
  n: 364,
  title: "DOM bo'yicha kod yozish maslahatlari",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/coding/",
  theory: `
<p>Masala katta bo'lsa, butun yechimni birdaniga yozib, keyin xatolarni qidirmang. Masalani <b>kichik elementar qadamlarga</b> bo'ling va <b>har bir qadamni darhol tekshiring</b> (<code>console.log</code> bilan). Shunda xato paydo bo'lishi bilan ko'rinadi va uni tuzatish oson bo'ladi.</p>
<p><b>Namuna masala:</b> 1 dan 6 gacha sonli abzatslar berilgan. Soni <b>3 ga bo'linadigan</b> abzatslarni topib, shu sonlarning yig'indisini hisoblang.</p>
<p>Quyidagi 5 ta misol yechimning <b>5 qadami</b>. Har bir qadam oldingisiga bir oz kod qo'shadi. Har birini ishga tushirib, konsolni kuzating.</p>
<div class="tip">Bu yerda yangi narsalar ham bor: unary <code>+</code> satrni songa aylantiradi (<code>+'6'</code> → <code>6</code>), <code>%</code> esa bo'lishdan qolgan qoldiqni beradi (<code>6 % 3</code> → <code>0</code>).</div>`,
  examples: [
    {
      title: "1-qadam: abzatslarni olib, konsolga chiqaramiz",
      html: `<p>1</p> <p>2</p> <p>3</p> <p>4</p> <p>5</p> <p>6</p>`,
      js: `let elems = document.querySelectorAll('p'); // barcha abzatslar
console.log(elems);                         // to'g'ri olindimi? — tekshiramiz`
    },
    {
      title: "2-qadam: sikl bilan har birini alohida chiqaramiz",
      html: `<p>1</p> <p>2</p> <p>3</p> <p>4</p> <p>5</p> <p>6</p>`,
      js: `let elems = document.querySelectorAll('p');

for (let elem of elems) {
  console.log(elem);        // sikl ishlayaptimi? — tekshiramiz
}`
    },
    {
      title: "3-qadam: har birining matnini chiqaramiz",
      html: `<p>1</p> <p>2</p> <p>3</p> <p>4</p> <p>5</p> <p>6</p>`,
      js: `let elems = document.querySelectorAll('p');

for (let elem of elems) {
  console.log(elem.textContent);   // matnlar: '1' ... '6'
}`
    },
    {
      title: "4-qadam: faqat 3 ga bo'linadiganlarini chiqaramiz",
      html: `<p>1</p> <p>2</p> <p>3</p> <p>4</p> <p>5</p> <p>6</p>`,
      js: `let elems = document.querySelectorAll('p');

for (let elem of elems) {
  let text = +elem.textContent;    // + satrni songa aylantiradi
  if (text % 3 === 0) {            // qoldiq 0 — demak 3 ga bo'linadi
    console.log(text);             // 3 va 6
  }
}`
    },
    {
      title: "5-qadam: ularni qo'shib, yig'indini topamiz",
      html: `<p>1</p> <p>2</p> <p>3</p> <p>4</p> <p>5</p> <p>6</p>`,
      js: `let elems = document.querySelectorAll('p');
let sum = 0;                       // yig'indi uchun o'zgaruvchi

for (let elem of elems) {
  let text = +elem.textContent;
  if (text % 3 === 0) {
    sum += text;                   // mos sonni yig'indiga qo'shamiz
  }
}

console.log(sum);                  // 9  (3 + 6)`
    }
  ],
  tasks: [
    {
      q: "Yillar ro'yxati berilgan: <code>&lt;li&gt;2000&lt;/li&gt; … &lt;li&gt;2031&lt;/li&gt;</code>. Raqamlari yig'indisi <code>6</code> ga teng yillarni toping, so'ng shu yillarning yig'indisini hisoblang. Yuqoridagidek qadamma-qadam ishlang.",
      html: `<ul>
  <li>2000</li>
  <li>2004</li>
  <li>2021</li>
  <li>2022</li>
  <li>2025</li>
  <li>2031</li>
</ul>`,
      js: `let items = document.querySelectorAll('li'); // 1-qadam: barcha yillar
let total = 0;                               // topilgan yillar yig'indisi

for (let item of items) {                    // 2-qadam: har bir yil
  let year = item.textContent;               // masalan '2004'

  let digitSum = 0;                          // 3-qadam: raqamlar yig'indisi
  for (let digit of year) {                  // satrni harfma-harf aylanamiz
    digitSum += Number(digit);               // '2','0','0','4' -> 2+0+0+4
  }

  if (digitSum === 6) {                      // 4-qadam: yig'indi 6 mi?
    console.log(year);                       // 2004, 2022, 2031
    total += Number(year);                   // 5-qadam: yilni qo'shamiz
  }
}

console.log('Jami:', total);                 // 6057`
    }
  ]
});

LESSONS.push({
  n: 365,
  title: "Xatolarni topish amaliyoti",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/mistakes/",
  theory: `
<p>Dasturchi kod yozgan, lekin unda xatolar bo'lishi mumkin. Har bir kod tavsifda aytilganini bajarayotganini tekshiring. Bajarmasa, xatoni toping va tuzating.</p>
<p>Har bir mashqda avval <b>xatoli kod</b> (sariq sarlavhali) berilgan. Uni ishga tushirib, nima noto'g'ri ishlashini ko'ring. Keyin o'zingiz tuzatib ko'ring va "Yechim" bilan solishtiring.</p>
<div class="tip">Eng ko'p uchraydigan DOM xatolari:
<ul>
  <li><code>querySelector</code> ishlatilgan, lekin hamma elementlar kerak edi (<code>querySelectorAll</code> bo'lishi kerak);</li>
  <li>satrlar qo'shilib yopishib qoladi (<code>'1' + 1 = '11'</code>), <code>Number()</code> esdan chiqqan;</li>
  <li>selektorda <code>#</code> yoki <code>.</code> yo'q, yoki id da xato bor;</li>
  <li>input uchun <code>textContent</code> ishlatilgan (<code>value</code> kerak);</li>
  <li>qiymat sahifa yuklanganda bir marta olingan, bosilganda emas;</li>
  <li>strelkali funksiyada <code>this</code> ishlatilgan.</li>
</ul></div>`,
  tasks: [
    {
      q: "Kod har bir abzats oxiriga <code>!</code> qo'shishi kerak.",
      given: { html: `<p>1</p> <p>2</p> <p>3</p>`, js: `let elems = document.querySelector('p');
elems.textContent += '!';` },
      givenTitle: "Xatoli kod",
      html: `<p>1</p> <p>2</p> <p>3</p>`,
      js: `let elems = document.querySelectorAll('p'); // XATO edi: querySelector faqat 1-sini oladi
for (let elem of elems) {                   // har bir abzats uchun
  elem.textContent += '!';                  // '!' qo'shamiz
}`
    },
    {
      q: "Abzats bosilganda undagi qiymat bittaga oshishi kerak.",
      given: { html: `<p>1</p> <p>2</p> <p>3</p>`, js: `let elems = document.querySelectorAll('p');
for (let elem of elems) {
  elem.addEventListener('click', function() {
    this.textContent += Number(1);
  });
}` },
      givenTitle: "Xatoli kod",
      html: `<p>1</p> <p>2</p> <p>3</p>`,
      css: `p { cursor: pointer; }`,
      js: `let elems = document.querySelectorAll('p');
for (let elem of elems) {
  elem.addEventListener('click', function() {
    // XATO edi: '1' += 1 satrlarni yopishtiradi ('11')
    this.textContent = Number(this.textContent) + 1; // avval songa aylantiramiz
  });
}`
    },
    {
      q: "Tugma bosilganda abzats matni qalin bo'lishi kerak.",
      given: { html: `<p>text</p> <button>click</button>`, js: `let button = document.querySelector('button');
let elem = document.querySelector('p');
button.addEventListener('click', function() {
  elem.innerHTML = '<b>elem.innerHTML</b>';
});` },
      givenTitle: "Xatoli kod",
      html: `<p>text</p> <button>click</button>`,
      js: `let button = document.querySelector('button');
let elem = document.querySelector('p');
button.addEventListener('click', function() {
  // XATO edi: elem.innerHTML qo'shtirnoq ICHIDA — oddiy matn bo'lib qolgan
  elem.innerHTML = '<b>' + elem.innerHTML + '</b>'; // o'zgaruvchini satrga ulaymiz
});`
    },
    {
      q: "Tugma bosilganda abzatslardagi sonlar yig'indisi chiqishi kerak.",
      given: { html: `<p>1</p> <p>2</p> <p>3</p> <button>click</button>`, js: `let button = document.querySelector('button');
let elems = document.querySelector('p');
button.addEventListener('click', function() {
  let sum = 0;
  for (let elem of elems) {
    sum += Number(elems.textContent);
  }
  console.log(sum);
});` },
      givenTitle: "Xatoli kod",
      html: `<p>1</p> <p>2</p> <p>3</p> <button>click</button>`,
      js: `let button = document.querySelector('button');
let elems = document.querySelectorAll('p');   // XATO 1: querySelectorAll kerak edi
button.addEventListener('click', function() {
  let sum = 0;
  for (let elem of elems) {
    sum += Number(elem.textContent);          // XATO 2: elems emas, elem
  }
  console.log(sum);                           // 6
});`
    },
    {
      q: "Abzats bosilganda uning oxiriga matn qo'shilishi kerak.",
      given: { html: `<p>1</p> <p>2</p> <p>3</p>`, js: `let elems = document.querySelectorAll('p');
for (let elem of elems) {
  elem.addEventListener('click', () => {
    this.textContent += '!';
  });
}` },
      givenTitle: "Xatoli kod",
      html: `<p>1</p> <p>2</p> <p>3</p>`,
      css: `p { cursor: pointer; }`,
      js: `let elems = document.querySelectorAll('p');
for (let elem of elems) {
  // XATO edi: strelkali funksiyada this elementni ko'rsatmaydi
  elem.addEventListener('click', function() { // oddiy function ishlatamiz
    this.textContent += '!';
  });
}`
    },
    {
      q: "Tugma bosilganda har bir abzats matni qalin bo'lishi kerak.",
      given: { html: `<p>text1</p> <p>text2</p> <p>text3</p> <button>click</button>`, js: `let button = document.querySelector('button');
let elems = document.querySelectorAll('p');
button.addEventListener('click', function() {
  for (let elem of elems) {
    elem.innerHTML = '<b>+elem.innerHTML+</b>';
  }
});` },
      givenTitle: "Xatoli kod",
      html: `<p>text1</p> <p>text2</p> <p>text3</p> <button>click</button>`,
      js: `let button = document.querySelector('button');
let elems = document.querySelectorAll('p');
button.addEventListener('click', function() {
  for (let elem of elems) {
    // XATO edi: + belgilari qo'shtirnoq ichida qolgan
    elem.innerHTML = '<b>' + elem.innerHTML + '</b>';
  }
});`
    },
    {
      q: "Tugma bosilganda abzatslardagi sonlar yig'indisi konsolga chiqishi kerak.",
      given: { html: `<p>1</p> <p>2</p> <p>3</p> <button>click</button>`, js: `let button = document.querySelector('button');
let elems = document.querySelectorAll('p');
let sum = 0;
for (let elem of elems) {
  sum = elem.textContent + 1;
  button.addEventListener('click', function() {
    console.log(sum);
  });
}` },
      givenTitle: "Xatoli kod",
      html: `<p>1</p> <p>2</p> <p>3</p> <button>click</button>`,
      js: `let button = document.querySelector('button');
let elems = document.querySelectorAll('p');

button.addEventListener('click', function() { // XATO 3: ishlovchi sikl ichida 3 marta bog'langan edi
  let sum = 0;
  for (let elem of elems) {
    sum += Number(elem.textContent);          // XATO 1-2: = emas +=, va songa aylantirish
  }
  console.log(sum);                           // 6
});`
    },
    {
      q: "Input larga son yoziladi. Tugma bosilganda ularning yig'indisi konsolga chiqishi kerak.",
      given: { html: `<input> <input> <input> <button>click</button>`, js: `let button = document.querySelector('button');
let elems = document.querySelectorAll('input');
let sum = 0;
for (let elem of elems) {
  sum += elem.value;
}
button.addEventListener('click', function() {
  console.log(sum);
});` },
      givenTitle: "Xatoli kod",
      html: `<input value="1"> <input value="2"> <input value="3"> <button>click</button>`,
      js: `let button = document.querySelector('button');
let elems = document.querySelectorAll('input');

button.addEventListener('click', function() {
  let sum = 0;                      // XATO 1: yig'indi bosilganda hisoblanishi kerak
  for (let elem of elems) {
    sum += Number(elem.value);      // XATO 2: satrlar yopishmasin — Number
  }
  console.log(sum);
});`
    },
    {
      q: "Dastlabki ikki input ga son yoziladi. Tugma bosilganda ularning yig'indisi uchinchi input ga yozilishi kerak.",
      given: { html: `<input id="inp1"> <input id="inp2"> <input id="inp3"> <button id="btn">click</button>`, js: `let btn = document.querySelector('#btn');
let inp1 = document.querySelector('#inp1');
let inp2 = document.querySelector('#inp2');
let inp3 = document.querySelector('#inp3');
btn.addEventListener('click', function() {
  inp3.textContent = inp1.textContent + inp2.textContent;
});` },
      givenTitle: "Xatoli kod",
      html: `<input id="inp1" value="2"> <input id="inp2" value="3"> <input id="inp3"> <button id="btn">click</button>`,
      js: `let btn = document.querySelector('#btn');
let inp1 = document.querySelector('#inp1');
let inp2 = document.querySelector('#inp2');
let inp3 = document.querySelector('#inp3');
btn.addEventListener('click', function() {
  // XATO: inputlarda textContent emas, value; va qiymatlar songa aylantirilishi kerak
  inp3.value = Number(inp1.value) + Number(inp2.value);
});`
    },
    {
      q: "Ikki input ga son yoziladi. Tugma bosilganda ularning yig'indisi abzatsga yozilishi kerak.",
      given: { html: `<input id="inp1"> <input id="inp2"> <p id="res"></p> <button id="btn">click</button>`, js: `let btn = document.querySelector('btn');
let res = document.querySelector('res');
let inp1 = document.querySelector('inp1');
let inp2 = document.querySelector('inp2');
button.addEventListener('click', function() {
  res.value = inp1.value + inp2.value;
});` },
      givenTitle: "Xatoli kod",
      html: `<input id="inp1" value="4"> <input id="inp2" value="5"> <p id="res"></p> <button id="btn">click</button>`,
      js: `let btn = document.querySelector('#btn');    // XATO 1: hamma selektorlarda # yo'q edi
let res = document.querySelector('#res');
let inp1 = document.querySelector('#inp1');
let inp2 = document.querySelector('#inp2');
btn.addEventListener('click', function() {      // XATO 2: button degan o'zgaruvchi yo'q, btn
  res.textContent = Number(inp1.value) + Number(inp2.value); // XATO 3-4: p da textContent; sonlar
});`
    },
    {
      q: "Tugma bosilganda har bir input dagi matn uning <code>data-text</code> atributiga mos kelishini tekshirish kerak (mos bo'lsa <code>right</code>, aks holda <code>wrong</code> klassi).",
      given: { html: `<input data-text="text1"> <input data-text="text2"> <input data-text="text3"> <button id="btn">click</button>`, js: `let inputs = document.querySelectorAll('input')
let button = document.querySelector('#button')
button.addEventListener('click',function() {
  for (let input of inputs) {
    if (input.value === input.dataset) {
      input.classList.add('right')
    } else {
      input.classList.add('wrong')
    }
  }
});` },
      givenTitle: "Xatoli kod",
      html: `<input data-text="text1" value="text1"> <input data-text="text2" value="xato"> <input data-text="text3" value="text3"> <button id="btn">click</button>`,
      js: `let inputs = document.querySelectorAll('input');
let button = document.querySelector('#btn');       // XATO 1: id "btn", "button" emas
button.addEventListener('click', function() {
  for (let input of inputs) {
    input.classList.remove('right', 'wrong');      // qayta bosilganda eski klasslarni tozalaymiz
    if (input.value === input.dataset.text) {      // XATO 2: dataset emas, dataset.text
      input.classList.add('right');
    } else {
      input.classList.add('wrong');
    }
  }
});`,
      note: "<code>dataset</code> va <code>classList</code> keyingi bo'limda (Атрибуты) batafsil o'tiladi. Hozircha bilib qo'ying: <code>input.dataset.text</code> qiymati <code>data-text</code> atributidan olinadi."
    },
    {
      q: "Tugma bosilganda har bir input dagi matn massivning <b>mos</b> elementiga teng ekanini tekshirish kerak.",
      given: { html: `<input> <input> <input> <button id="btn">click</button>`, js: `let inputs = document.querySelectorAll('input')
let button = document.querySelector('#button')
let texts = ['text1', 'text2', 'text3'];
button.addEventListener('click',function() {
  for (let input of inputs) {
    for (let text of texts) {
      if (input.value === text) {
        input.classList.add('right')
      } else {
        input.classList.add('wrong')
      }
    }
  }
});` },
      givenTitle: "Xatoli kod",
      html: `<input value="text1"> <input value="text3"> <input value="text3"> <button id="btn">click</button>`,
      js: `let inputs = document.querySelectorAll('input');
let button = document.querySelector('#btn');      // XATO 1: '#btn' bo'lishi kerak
let texts = ['text1', 'text2', 'text3'];

button.addEventListener('click', function() {
  let i = 0;                                      // XATO 2: ichma-ich sikl o'rniga indeks
  for (let input of inputs) {
    input.classList.remove('right', 'wrong');
    if (input.value === texts[i]) {               // input faqat O'Z juftiga solishtiriladi
      input.classList.add('right');
    } else {
      input.classList.add('wrong');
    }
    i++;
  }
});`
    },
    {
      q: "Input larga son yoziladi. Tugma bosilganda ularning yig'indisi konsolga chiqishi kerak.",
      given: { html: `<input> <input> <input> <button id="btn">click</button>`, js: `let inputs = document.querySelectorAll('inputs');
let btn = document.querySelector('#btm');
let sum = 0;
btn.addEventListener('click', function() {
  for (let input of inputs) {
    sum += Number(input);
  }
  console.log(sum);
});` },
      givenTitle: "Xatoli kod",
      html: `<input value="1"> <input value="2"> <input value="3"> <button id="btn">click</button>`,
      js: `let inputs = document.querySelectorAll('input'); // XATO 1: 'inputs' degan teg yo'q
let btn = document.querySelector('#btn');         // XATO 2: '#btm' — imlo xatosi
btn.addEventListener('click', function() {
  let sum = 0;                                    // XATO 3: har bosishda 0 dan boshlash kerak
  for (let input of inputs) {
    sum += Number(input.value);                   // XATO 4: input emas, input.value
  }
  console.log(sum);
});`
    },
    {
      q: "Dastlabki ikki input ga son yoziladi. Tugma bosilganda ularning yig'indisi uchinchi input ga yozilishi kerak.",
      given: { html: `<input id="inp1"> <input id="inp2"> <input id="inp3"> <button id="btn">click</button>`, js: `let btn = document.querySelector('#btn');
let inp1 = document.querySelector('#inp1');
let inp2 = document.querySelector('#inp2');
let inp3 = document.querySelector('#inp3');
let sum = inp1.value + inp2.value;
btn.addEventListener('click', function() {
  inp3.value = sum;
});` },
      givenTitle: "Xatoli kod",
      html: `<input id="inp1"> <input id="inp2"> <input id="inp3"> <button id="btn">click</button>`,
      js: `let btn = document.querySelector('#btn');
let inp1 = document.querySelector('#inp1');
let inp2 = document.querySelector('#inp2');
let inp3 = document.querySelector('#inp3');
btn.addEventListener('click', function() {
  // XATO edi: yig'indi sahifa ochilganda (bo'sh inputlardan) hisoblangan va satr edi
  let sum = Number(inp1.value) + Number(inp2.value); // bosilgan paytdagi qiymatlar
  inp3.value = sum;
});`
    },
    {
      q: "Input ga son yoziladi. Fokus yo'qolganda shu son raqamlarining yig'indisi konsolga chiqishi kerak.",
      given: { html: `<input id="inp">`, js: `let inp = document.querySelector('#inp').value;
inp.addEventListener('blur', function() {
  let digits = +inp.split('');
  let sum = 0;
  for (let digit of digits) {
    sum += digit;
  }
  console.log(sum);
});` },
      givenTitle: "Xatoli kod",
      html: `<input id="inp" placeholder="masalan 123, keyin tashqariga bosing">`,
      css: `#inp { width: 300px; }`,
      js: `let inp = document.querySelector('#inp');   // XATO 1: .value emas — element kerak
inp.addEventListener('blur', function() {
  let digits = inp.value.split('');          // XATO 2: qiymat shu yerda olinadi; + massivni NaN qiladi
  let sum = 0;
  for (let digit of digits) {
    sum += Number(digit);                    // har bir raqamni songa aylantirib qo'shamiz
  }
  console.log(sum);
});`
    }
  ]
});

LESSONS.push({
  n: 366,
  title: "Praktikum (amaliy mashqlar)",
  url: "https://code.mu/ru/javascript/book/prime/dom/basis/practicum/",
  theory: `
<p>Bu darsda yangi nazariya yo'q, faqat <b>23 ta amaliy masala</b> bor. Ular butun bo'limni mustahkamlaydi: hodisalar, <code>value</code>/<code>textContent</code>, <code>querySelectorAll</code> + sikl, <code>this</code>, satr va sonlar bilan ishlash.</p>
<div class="tip">Har bir masalani avval <b>o'zingiz</b> yechib ko'ring (364-darsdagidek qadamma-qadam), keyin yechim bilan solishtiring.</div>`,
  tasks: [
    {
      q: "Input va abzats berilgan. Input fokusni yo'qotganda uning qiymati abzats matni oxiriga yozilsin.",
      html: `<input id="inp" placeholder="yozing va tashqariga bosing">
<p id="elem">Abzats:</p>`,
      js: `let inp = document.querySelector('#inp');
let elem = document.querySelector('#elem');

inp.addEventListener('blur', function() {
  elem.textContent += ' ' + inp.value; // input qiymatini abzats oxiriga qo'shamiz
});`
    },
    {
      q: "Bir nechta input, abzats va tugma berilgan. Tugma bosilganda input lardagi sonlarni o'qib, ularning yig'indisini abzatsga yozing.",
      html: `<input value="3"> <input value="7"> <input value="10">
<button id="btn">Yig'indi</button>
<p id="res"></p>`,
      js: `let inputs = document.querySelectorAll('input');
let btn = document.querySelector('#btn');
let res = document.querySelector('#res');

btn.addEventListener('click', function() {
  let sum = 0;
  for (let input of inputs) {
    sum += Number(input.value);  // har bir sonni qo'shamiz
  }
  res.textContent = sum;         // 20
});`
    },
    {
      q: "Input ga son kiritiladi. Fokus yo'qolganda shu son raqamlarining yig'indisini toping.",
      html: `<input id="inp" value="12345">
<p id="res"></p>`,
      js: `let inp = document.querySelector('#inp');
let res = document.querySelector('#res');

inp.addEventListener('blur', function() {
  let sum = 0;
  for (let digit of inp.value) {   // satrni harfma-harf aylanamiz
    sum += Number(digit);          // '1' -> 1 ...
  }
  res.textContent = sum;           // 15
});`
    },
    {
      q: "Input ga vergul bilan ajratilgan sonlar kiritiladi. Fokus yo'qolganda ularning o'rta arifmetigini toping.",
      html: `<input id="inp" value="2,4,6,8">
<p id="res"></p>`,
      js: `let inp = document.querySelector('#inp');
let res = document.querySelector('#res');

inp.addEventListener('blur', function() {
  let nums = inp.value.split(',');   // '2,4,6,8' -> ['2','4','6','8']
  let sum = 0;
  for (let num of nums) {
    sum += Number(num);              // yig'indi
  }
  res.textContent = sum / nums.length; // yig'indi / soni = 5
});`
    },
    {
      q: "4 ta input berilgan. Birinchisiga bo'sh joy bilan ajratilgan F.I.Sh. (familiya, ism, otasining ismi) kiritiladi. Fokus yo'qolganda ularni qolgan 3 ta input ga alohida yozing.",
      html: `<input id="fio" value="Karimov Aziz Rustamovich" size="30"><br>
<input id="surname" placeholder="familiya">
<input id="name" placeholder="ism">
<input id="patronymic" placeholder="otasining ismi">`,
      js: `let fio = document.querySelector('#fio');
let surname = document.querySelector('#surname');
let name = document.querySelector('#name');
let patronymic = document.querySelector('#patronymic');

fio.addEventListener('blur', function() {
  let parts = fio.value.split(' '); // bo'sh joy bo'yicha 3 qismga bo'lamiz
  surname.value = parts[0];         // 0 — familiya
  name.value = parts[1];            // 1 — ism
  patronymic.value = parts[2];      // 2 — otasining ismi
});`
    },
    {
      q: "Input ga kichik harflarda F.I.Sh. kiritiladi. Fokus yo'qolganda har bir so'zning birinchi harfi o'sha input ning o'zida katta harfga aylansin.",
      html: `<input id="fio" value="karimov aziz rustamovich" size="30">`,
      js: `let fio = document.querySelector('#fio');

fio.addEventListener('blur', function() {
  let words = this.value.split(' ');             // so'zlarga bo'lamiz
  let result = [];
  for (let word of words) {
    // 1-harf katta + qolgan qismi o'zgarmaydi
    result.push(word.slice(0, 1).toUpperCase() + word.slice(1));
  }
  this.value = result.join(' ');                 // qayta bitta satrga yig'amiz
});`
    },
    {
      q: "Input ga matn kiritiladi. Fokus yo'qolganda matndagi so'zlar sonini toping.",
      html: `<input id="inp" value="Men JavaScript ni o'rganyapman" size="35">
<p id="res"></p>`,
      js: `let inp = document.querySelector('#inp');
let res = document.querySelector('#res');

inp.addEventListener('blur', function() {
  let words = inp.value.split(' ');      // bo'sh joy bo'yicha bo'lamiz
  let count = 0;
  for (let word of words) {
    if (word !== '') count++;            // ketma-ket bo'sh joylardan chiqqan '' larni sanamaymiz
  }
  res.textContent = 'So\\'zlar soni: ' + count;
});`
    },
    {
      q: "Input ga <code>31.12.2016</code> formatida sana kiritiladi. Fokus yo'qolganda sana shu input ning o'zida <code>2016-12-31</code> formatiga o'tsin.",
      html: `<input id="inp" value="31.12.2016">`,
      js: `let inp = document.querySelector('#inp');

inp.addEventListener('blur', function() {
  let parts = this.value.split('.');           // ['31', '12', '2016']
  this.value = parts[2] + '-' + parts[1] + '-' + parts[0]; // '2016-12-31'
});`
    },
    {
      q: "Input ga so'z kiritiladi. Tugma bosilganda so'z oldidan ham, orqasidan ham bir xil o'qilishini (palindrom) tekshiring, masalan \"madam\".",
      html: `<input id="inp" value="madam">
<button id="btn">Tekshirish</button>
<p id="res"></p>`,
      js: `let inp = document.querySelector('#inp');
let btn = document.querySelector('#btn');
let res = document.querySelector('#res');

btn.addEventListener('click', function() {
  let word = inp.value;
  let reversed = word.split('').reverse().join(''); // harflarga bo'lib, teskari aylantirib, yopishtiramiz
  if (word === reversed) {
    res.textContent = 'Ha, palindrom';
  } else {
    res.textContent = 'Yo\\'q, palindrom emas';
  }
});`
    },
    {
      q: "Input ga son kiritiladi. Fokus yo'qolganda sonning ichida <code>3</code> raqami borligini tekshiring.",
      html: `<input id="inp" value="12345">
<p id="res"></p>`,
      js: `let inp = document.querySelector('#inp');
let res = document.querySelector('#res');

inp.addEventListener('blur', function() {
  if (inp.value.includes('3')) {        // includes — satr ichida bor-yo'qligini tekshiradi
    res.textContent = '3 raqami bor';
  } else {
    res.textContent = '3 raqami yo\\'q';
  }
});`
    },
    {
      q: "Bir nechta abzats va tugma berilgan. Tugma bosilganda har bir abzats oxiriga uning tartib raqami yozilsin.",
      html: `<p>olma</p> <p>nok</p> <p>uzum</p>
<button id="btn">Raqamlash</button>`,
      js: `let elems = document.querySelectorAll('p');
let btn = document.querySelector('#btn');

btn.addEventListener('click', function() {
  for (let i = 0; i < elems.length; i++) { // indeksli oddiy for sikli
    elems[i].textContent += ' ' + (i + 1); // indeks 0 dan, raqam 1 dan
  }
});`
    },
    {
      q: "Havolalar berilgan. Har bir havola oxiriga uning <code>href</code> i qavs ichida qo'shilsin.",
      html: `<a href="https://code.mu">code.mu</a><br>
<a href="https://developer.mozilla.org">MDN</a><br>
<a href="https://google.com">Google</a>`,
      js: `let links = document.querySelectorAll('a'); // barcha havolalar

for (let link of links) {
  link.textContent += ' (' + link.href + ')';   // matn + (manzil)
}`
    },
    {
      q: "Havolalar berilgan. Havola <code>http://</code> bilan boshlansa, uning oxiriga <code>&amp;rarr;</code> strelkasi qo'shilsin.",
      html: `<a href="http://example.com">birinchi</a><br>
<a href="https://code.mu">ikkinchi</a><br>
<a href="http://site.uz">uchinchi</a>`,
      js: `let links = document.querySelectorAll('a');

for (let link of links) {
  if (link.href.startsWith('http://')) {  // http:// bilan boshlanadimi?
    link.innerHTML += ' &rarr;';          // &rarr; — HTML strelka, shuning uchun innerHTML
  }
}`
    },
    {
      q: "Sonli abzatslar berilgan. Istalgan abzats bosilganda undagi son kvadratga ko'tarilsin.",
      html: `<p>2</p> <p>5</p> <p>9</p>`,
      css: `p { cursor: pointer; }`,
      js: `let elems = document.querySelectorAll('p');

for (let elem of elems) {
  elem.addEventListener('click', function() {
    let num = Number(this.textContent);
    this.textContent = num * num;         // kvadrat
  });
}`
    },
    {
      q: "Input ga <code>31.12.2016</code> formatida sana kiritiladi. Fokus yo'qolganda shu sana haftaning qaysi kuniga to'g'ri kelishini so'z bilan chiqaring.",
      html: `<input id="inp" value="31.12.2016">
<p id="res"></p>`,
      js: `let inp = document.querySelector('#inp');
let res = document.querySelector('#res');
let days = ['yakshanba', 'dushanba', 'seshanba', 'chorshanba',
            'payshanba', 'juma', 'shanba'];        // getDay() 0 = yakshanba

inp.addEventListener('blur', function() {
  let parts = inp.value.split('.');                // ['31','12','2016']
  let date = new Date(parts[2], parts[1] - 1, parts[0]); // oy 0 dan boshlanadi!
  res.textContent = days[date.getDay()];           // 'shanba'
});`
    },
    {
      q: "Input berilgan. <code>+1</code> va <code>-1</code> tugmalarini qiling: ular input qiymatini 1 ga oshirsin yoki kamaytirsin. Qiymat noldan kichik bo'lib qolmasin.",
      html: `<button id="minus">-1</button>
<input id="inp" value="0" size="4">
<button id="plus">+1</button>`,
      js: `let inp = document.querySelector('#inp');
let plus = document.querySelector('#plus');
let minus = document.querySelector('#minus');

plus.addEventListener('click', function() {
  inp.value = Number(inp.value) + 1;     // oshirish
});
minus.addEventListener('click', function() {
  if (Number(inp.value) > 0) {           // faqat 0 dan katta bo'lsa
    inp.value = Number(inp.value) - 1;   // kamaytiramiz
  }
});`
    },
    {
      q: "Input va bir nechta abzats berilgan. Input da shu abzatslarga qilingan bosishlarning umumiy soni ko'rsatilsin.",
      html: `<input id="inp" value="0" size="4">
<p>bir</p> <p>ikki</p> <p>uch</p>`,
      css: `p { cursor: pointer; }`,
      js: `let inp = document.querySelector('#inp');
let elems = document.querySelectorAll('p');

for (let elem of elems) {
  elem.addEventListener('click', function() {
    inp.value = Number(inp.value) + 1;   // har qanday abzats bosilsa, hisoblagich +1
  });
}`
    },
    {
      q: "Sahifada matnli div lar bor. Har bir div dagi matnni 10 ta belgigacha qisqartiring va oxiriga ko'p nuqta (…) qo'ying.",
      html: `<div>Bu juda uzun matn, uni qisqartiramiz</div>
<div>Qisqa</div>
<div>JavaScript DOM darslari</div>`,
      js: `let divs = document.querySelectorAll('div');

for (let div of divs) {
  let text = div.textContent;
  if (text.length > 10) {                       // faqat uzun matnlarni
    div.textContent = text.slice(0, 10) + '...'; // 0-dan 10-gacha belgilar + ...
  }
}`
    },
    {
      q: "Input va tugma berilgan. Tugma bosilganda 8 belgidan iborat tasodifiy satr yaratib, input ga yozing.",
      html: `<input id="inp">
<button id="btn">Tasodifiy satr</button>`,
      js: `let inp = document.querySelector('#inp');
let btn = document.querySelector('#btn');
let chars = 'abcdefghijklmnopqrstuvwxyz0123456789'; // shu belgilardan tanlaymiz

btn.addEventListener('click', function() {
  let str = '';
  for (let i = 0; i < 8; i++) {                           // 8 marta
    let index = Math.floor(Math.random() * chars.length); // tasodifiy indeks
    str += chars[index];                                  // belgini qo'shamiz
  }
  inp.value = str;
});`
    },
    {
      q: "Input va tugma berilgan. Foydalanuvchi input ga satr yozadi. Tugma bosilganda satr belgilarini tasodifiy tartibda aralashtirib, natijani input ga qayta yozing.",
      html: `<input id="inp" value="javascript">
<button id="btn">Aralashtirish</button>`,
      js: `let inp = document.querySelector('#inp');
let btn = document.querySelector('#btn');

btn.addEventListener('click', function() {
  let chars = inp.value.split('');             // belgilar massivi
  let result = '';
  while (chars.length > 0) {                   // massiv bo'shaguncha
    let i = Math.floor(Math.random() * chars.length); // tasodifiy belgi tanlaymiz
    result += chars[i];                        // natijaga qo'shamiz
    chars.splice(i, 1);                        // va massivdan o'chiramiz
  }
  inp.value = result;
});`
    },
    {
      q: "Input, tugma va abzats berilgan. Input ga Farengeyt darajasida harorat kiritiladi. Tugma bosilganda haroratni Selsiy darajasida abzatsga chiqaring.",
      html: `<input id="inp" value="98.6"> °F
<button id="btn">Selsiyga</button>
<p id="res"></p>`,
      js: `let inp = document.querySelector('#inp');
let btn = document.querySelector('#btn');
let res = document.querySelector('#res');

btn.addEventListener('click', function() {
  let f = Number(inp.value);
  let c = (f - 32) * 5 / 9;              // formula: C = (F - 32) * 5/9
  res.textContent = c.toFixed(1) + ' °C'; // toFixed(1) — 1 xona aniqlikda
});`
    },
    {
      q: "Input, tugma va abzats berilgan. Input ga son kiritiladi. Tugma bosilganda shu sonning faktorialini abzatsga chiqaring.",
      html: `<input id="inp" value="5">
<button id="btn">Faktorial</button>
<p id="res"></p>`,
      js: `let inp = document.querySelector('#inp');
let btn = document.querySelector('#btn');
let res = document.querySelector('#res');

btn.addEventListener('click', function() {
  let n = Number(inp.value);
  let fact = 1;
  for (let i = 1; i <= n; i++) {   // 1 * 2 * 3 * ... * n
    fact *= i;
  }
  res.textContent = fact;          // 5! = 120
});`
    },
    {
      q: "3 ta input, tugma va abzats berilgan. Input larga kvadrat tenglama koeffitsientlari (a, b, c) kiritiladi. Tugma bosilganda tenglama ildizlarini topib, abzatsga chiqaring.",
      html: `a: <input id="a" value="1" size="4">
b: <input id="b" value="-3" size="4">
c: <input id="c" value="2" size="4">
<button id="btn">Yechish</button>
<p id="res"></p>`,
      js: `let btn = document.querySelector('#btn');
let res = document.querySelector('#res');

btn.addEventListener('click', function() {
  let a = Number(document.querySelector('#a').value);
  let b = Number(document.querySelector('#b').value);
  let c = Number(document.querySelector('#c').value);

  let d = b * b - 4 * a * c;                // diskriminant D = b² - 4ac
  if (d > 0) {                              // ikki ildiz
    let x1 = (-b + Math.sqrt(d)) / (2 * a);
    let x2 = (-b - Math.sqrt(d)) / (2 * a);
    res.textContent = 'x1 = ' + x1 + ', x2 = ' + x2;
  } else if (d === 0) {                     // bitta ildiz
    res.textContent = 'x = ' + (-b / (2 * a));
  } else {                                  // D < 0
    res.textContent = 'Haqiqiy ildizlar yo\\'q';
  }
});`
    }
  ]
});
