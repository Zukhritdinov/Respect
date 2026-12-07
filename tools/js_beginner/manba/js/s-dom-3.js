/* Darslar 433–454: kontekst (this, call, apply, bind) va taymerlar */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const U = "https://code.mu/ru/javascript/book/prime/";
  const Cx = add("Kontekst (this)", U + "context/");
  const Tm = add("Taymerlar", U + "timers/");
  const fix = (q, html, bad, good) => ({ q, html, given: { html, js: bad }, givenTitle: "Xatoli kod", js: good });

  Cx(433, "intro", "Kontekst bilan ishlash asoslari", {
    theory: `
<p><code>this</code> — funksiyaning <b>konteksti</b>: funksiya qaysi obyekt "nomidan" chaqirilgan bo'lsa, o'sha. Hodisa ishlovchisida <code>this</code> — hodisa ulangan element.</p>
<p>Bitta funksiyani bir nechta elementga ulasak, har safar <code>this</code> o'sha elementni bildiradi.</p>`,
    examples: [{
      title: "Bitta funksiya — ko'p element",
      html: `<input value="bir">
<input value="ikki">
<input value="uch">`,
      js: `function func() {
  console.log(this.value);     // fokus ketgan input
}
for (let inp of document.querySelectorAll('input')) {
  inp.addEventListener('blur', func);
}`
    }],
    tasks: [{
      q: "Uchta paragraf: har biri bosilganda <code>this</code> orqali o'z matnini ikki baravar qilsin.",
      html: `<p>a</p><p>b</p><p>c</p>`,
      js: `function func() {
  this.textContent += this.textContent;
}
for (let p of document.querySelectorAll('p')) {
  p.addEventListener('click', func);
}`
    }]
  });

  Cx(434, "unbound-function-context", "Bog'lanmagan funksiya konteksti", {
    theory: `<p>Funksiya oddiygina <code>func()</code> ko'rinishida chaqirilsa, <code>this</code> — <b>"use strict"</b> rejimida <code>undefined</code>, oddiy rejimda — <code>window</code>.</p>`,
    examples: [{
      title: "Oddiy chaqiruv",
      js: `"use strict";
function func() {
  console.log(this);    // undefined
}
func();`
    }],
    tasks: [{
      q: "Kod nima chiqarishini aniqlang.",
      js: `"use strict";
function func() {
  return typeof this;
}
console.log(func());   // 'undefined'`
    }]
  });

  Cx(435, "context-losing", "Kontekstni yo'qotish", {
    theory: `<p>Hodisa ishlovchisi ichida oddiy chaqirilgan <b>ichki</b> funksiyada <code>this</code> endi element emas — kontekst <b>yo'qoladi</b>.</p>`,
    examples: [{
      title: "Ichki funksiyada this",
      html: `<input id="elem" value="matn">`,
      js: `"use strict";
let elem = document.querySelector('#elem');
elem.addEventListener('blur', parent);
function parent() {
  console.log(this.value);           // 'matn'
  function child() {
    console.log(this);               // undefined — kontekst yo'qoldi
  }
  child();
}`
    }],
    tasks: [{
      q: "Input fokusni yo'qotganda belgilangan qatorlar nima chiqaradi?",
      html: `<input id="elem" value="salom">`,
      js: `"use strict";
let elem = document.querySelector('#elem');
elem.addEventListener('blur', parent);
function parent() {
  console.log(this.value);   // 'salom'
  function child() {
    try {
      console.log(this.value);   // xato: this — undefined
    } catch (e) {
      console.log('xato: ' + e.message);
    }
  }
  child();
}`
    }]
  });

  Cx(436, "solving-context-problem", "Kontekst muammosini hal qilish", {
    theory: `<p>Muammoni hal qilishning uchta usuli bor: <b>o'zgaruvchi</b> orqali (<code>let self = this</code>), <b>parametr</b> orqali (<code>child(this)</code>) va <b>strelkali funksiya</b> orqali. Keyingi darslarda har biri ko'rib chiqiladi.</p>`,
    examples: [{
      title: "Muammo",
      html: `<input id="elem" value="3">`,
      js: `"use strict";
let elem = document.querySelector('#elem');
elem.addEventListener('blur', function() {
  function square() {
    return this.value * this.value;   // this — undefined
  }
  try { console.log(square()); } catch (e) { console.log('xato: ' + e.message); }
});`
    }],
    tasks: [fix("Fokus ketganda input qiymatining kvadrati chiqishi kerak, lekin xato chiqadi. Tuzating va sababini tushuntiring.", `<input id="elem" value="3">`, `"use strict";
let elem = document.querySelector('#elem');
elem.addEventListener('blur', func);
function func() {
  console.log(square());
  function square() {
    return this.value * this.value;
  }
}`, `"use strict";
let elem = document.querySelector('#elem');
elem.addEventListener('blur', func);
function func() {
  let self = this;             // elementni saqlab qo'yamiz
  console.log(square());       // 9
  function square() {
    return self.value * self.value;   // ichki funksiyada this yo'q edi
  }
}`)]
  });

  Cx(437, "variable-solution", "O'zgaruvchi orqali hal qilish", {
    theory: `<p>Tashqi funksiyada <code>let self = this;</code> yozib qo'yamiz. Ichki funksiya <code>self</code> ni yopilma orqali ko'radi.</p>`,
    examples: [{
      title: "self",
      html: `<input id="elem" value="4">`,
      js: `let elem = document.querySelector('#elem');
elem.addEventListener('blur', function() {
  let self = this;
  function square() {
    return self.value ** 2;
  }
  console.log(square());   // 16
});`
    }],
    tasks: [{
      q: "Tugma bosilganda ichki funksiya yordamida tugma matniga <code>'!'</code> qo'shing (o'zgaruvchi usuli).",
      html: `<button id="btn">Bosing</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  let self = this;
  function addMark() {
    self.textContent += '!';
  }
  addMark();
});`
    }]
  });

  Cx(438, "passing-parameter-solution", "Parametr orqali hal qilish", {
    theory: `<p>Elementni ichki funksiyaga <b>parametr</b> sifatida uzatamiz: <code>square(this)</code>.</p>`,
    examples: [{
      title: "Parametr",
      html: `<input id="elem" value="5">`,
      js: `let elem = document.querySelector('#elem');
elem.addEventListener('blur', function() {
  function square(el) {
    return el.value ** 2;
  }
  console.log(square(this));   // 25
});`
    }],
    tasks: [{
      q: "Oldingi masalani parametr usuli bilan yeching.",
      html: `<button id="btn">Bosing</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  function addMark(el) {
    el.textContent += '!';
  }
  addMark(this);
});`
    }]
  });

  Cx(439, "arrow-function-solution", "Strelkali funksiya orqali hal qilish", {
    theory: `<p>Strelkali funksiyalarning <b>o'z <code>this</code>i yo'q</b> — ular tashqi funksiyaning <code>this</code>ini oladi. Shuning uchun ichki funksiyani strelkali qilish kifoya.</p>`,
    examples: [{
      title: "Strelkali ichki funksiya",
      html: `<input id="elem" value="6">`,
      js: `let elem = document.querySelector('#elem');
elem.addEventListener('blur', function() {
  let square = () => this.value ** 2;   // tashqi this
  console.log(square());                // 36
});`
    }],
    tasks: [{
      q: "Oldingi masalani strelkali funksiya bilan yeching.",
      html: `<button id="btn">Bosing</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  let addMark = () => {
    this.textContent += '!';
  };
  addMark();
});`
    }]
  });

  const three = `<input id="elem1" value="text1">
<input id="elem2" value="text2">
<input id="elem3" value="text3">`;

  Cx(440, "call-method", "call metodi", {
    theory: `<p><code>func.call(obj)</code> funksiyani <code>this = obj</code> qilib chaqiradi. Shunday qilib istalgan funksiyaga kontekstni qo'lda berish mumkin.</p>`,
    examples: [{
      title: "call",
      html: `<input id="elem" value="salom">`,
      js: `function func() {
  console.log(this.value);
}
let elem = document.querySelector('#elem');
func.call(elem);    // 'salom'`
    }],
    tasks: [{
      q: "<code>func</code> va <code>call</code> yordamida uchta inputning har birining value'sini chiqaring.",
      html: three,
      js: `function func() {
  console.log(this.value);
}
func.call(document.querySelector('#elem1'));
func.call(document.querySelector('#elem2'));
func.call(document.querySelector('#elem3'));`
    }]
  });

  Cx(441, "call-method-parameters", "Parametrli call metodi", {
    theory: `<p>Funksiyaga argumentlar <code>call</code> ning keyingi parametrlarida beriladi: <code>func.call(obj, arg1, arg2)</code>.</p>`,
    examples: [{
      title: "call + argumentlar",
      html: `<input id="elem" value="salom">`,
      js: `function func(surname, name) {
  console.log(this.value + ', ' + surname + ' ' + name);
}
let elem = document.querySelector('#elem');
func.call(elem, 'Valiyev', 'Ali');`
    }],
    tasks: [{
      q: "<code>call</code> bilan <code>'salom, Ivanov Ivan'</code> chiqaring: 'salom' — inputdan, qolganlari — argumentlar.",
      html: `<input id="elem" value="salom">`,
      js: `let elem = document.querySelector('#elem');
function func(surname, name) {
  console.log(this.value + ', ' + surname + ' ' + name);
}
func.call(elem, 'Ivanov', 'Ivan');`
    }]
  });

  Cx(442, "apply-method", "apply metodi", {
    theory: `<p><code>apply</code> — <code>call</code> bilan bir xil, faqat argumentlar <b>massiv</b> ko'rinishida beriladi: <code>func.apply(obj, [arg1, arg2])</code>.</p>`,
    examples: [{
      title: "apply",
      html: `<input id="elem" value="salom">`,
      js: `function func(a, b) {
  console.log(this.value, a, b);
}
func.apply(document.querySelector('#elem'), [1, 2]);`
    }],
    tasks: [{
      q: "Oldingi masalani <code>apply</code> bilan yeching.",
      html: `<input id="elem" value="salom">`,
      js: `let elem = document.querySelector('#elem');
function func(surname, name) {
  console.log(this.value + ', ' + surname + ' ' + name);
}
func.apply(elem, ['Ivanov', 'Ivan']);`
    }]
  });

  Cx(443, "bind-method", "bind metodi", {
    theory: `<p><code>func.bind(obj)</code> funksiyani chaqirmaydi — <code>this</code> doimiy ravishda <code>obj</code> ga bog'langan <b>yangi funksiya</b> qaytaradi. Argumentlarni ham oldindan bog'lash mumkin.</p>`,
    examples: [{
      title: "bind",
      html: `<input id="elem" value="salom">`,
      js: `function func(name) {
  console.log(this.value + ', ' + name);
}
let elem = document.querySelector('#elem');
let bound = func.bind(elem);   // yangi funksiya
bound('Ali');                   // 'salom, Ali'
bound('Vali');`
    }],
    tasks: [{
      q: "<code>bind</code> bilan <code>func</code> ichidagi <code>this</code> doim inputni bildiradigan qiling.",
      html: `<input id="elem" value="salom">`,
      js: `let elem = document.querySelector('#elem');
function func(surname, name) {
  console.log(this.value + ', ' + surname + ' ' + name);
}
func = func.bind(elem);       // shu yerda bog'laymiz
func('Ivanov', 'Ivan');
func('Petrov', 'Petr');`
    }]
  });

  /* ---------- Taymerlar ---------- */

  Tm(444, "launching", "Taymerni ishga tushirish", {
    theory: `<p><code>setInterval(func, ms)</code> — <code>func</code> ni har <code>ms</code> millisekundda takroran chaqiradi (1000 ms = 1 soniya).</p>`,
    examples: [{
      title: "Har soniyada",
      js: `let i = 0;
setInterval(function() {
  console.log(++i);
}, 1000);`
    }],
    tasks: [{
      q: "Har 3 soniyada konsolga biror narsa chiqaradigan taymer ishga tushiring.",
      js: `setInterval(function() {
  console.log('!');
}, 3000);`
    }]
  });

  Tm(445, "counter", "Taymerdagi hisoblagich", {
    theory: `<p>Taymer ichida tashqi o'zgaruvchini o'zgartirib, hisoblagich yasash mumkin.</p>`,
    examples: [{
      title: "Hisoblagich",
      js: `let count = 0;
setInterval(function() {
  count++;
  console.log('o\\'tdi: ' + count + ' s');
}, 1000);`
    }],
    tasks: [{
      q: "Har soniyada 2 ning navbatdagi darajasini chiqaring (2, 4, 8, ...).",
      js: `let num = 1;
setInterval(function() {
  num *= 2;
  console.log(num);
}, 1000);`
    }]
  });

  Tm(446, "timer-stopping", "Taymerni to'xtatish", {
    theory: `<p><code>setInterval</code> taymer <b>raqamini</b> qaytaradi. Uni <code>clearInterval(raqam)</code> ga berib, taymerni to'xtatamiz.</p>`,
    examples: [{
      title: "5 martadan keyin to'xtash",
      js: `let i = 0;
let timerId = setInterval(function() {
  console.log(++i);
  if (i === 5) {
    clearInterval(timerId);
  }
}, 500);`
    }],
    tasks: [{
      q: "O'zgaruvchida 10 soni. Har soniyada uni 1 ga kamaytirib chiqaring; 0 ga yetganda taymerni to'xtating.",
      js: `let num = 10;
let timerId = setInterval(function() {
  num--;
  console.log(num);
  if (num === 0) {
    clearInterval(timerId);
  }
}, 1000);`
    }]
  });

  Tm(447, "launch-button", "Ishga tushirish tugmasi", {
    theory: `<p>Taymerni tugma bosilganda ishga tushirish uchun <code>setInterval</code> ni hodisa ishlovchisi ichida chaqiramiz.</p>`,
    examples: [{
      title: "Tugma bilan",
      html: `<button id="start">Start</button>`,
      js: `document.querySelector('#start').addEventListener('click', function() {
  let i = 0;
  setInterval(() => console.log(++i), 1000);
});`
    }],
    tasks: [{
      q: "Tugma bosilganda har soniyada joriy vaqtni konsolga chiqaruvchi taymer ishga tushsin.",
      html: `<button id="btn">Boshlash</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  setInterval(function() {
    console.log(new Date().toLocaleTimeString());
  }, 1000);
});`
    }]
  });

  Tm(448, "multiple-launch", "Ko'p marta ishga tushirish muammosi", {
    theory: `<p>Tugma qayta-qayta bosilsa, har safar <b>yangi</b> taymer qo'shiladi va hisoblagich tezlashib ketadi. Yechim: taymer ishga tushgach tugmani bloklash yoki ishlayotganini tekshirish.</p>`,
    examples: [{
      title: "Ishlayotganini tekshirish",
      html: `<button id="start">Start</button>`,
      js: `let timerId = null;
let i = 0;
document.querySelector('#start').addEventListener('click', function() {
  if (timerId !== null) return;       // allaqachon ishlayapti
  timerId = setInterval(() => console.log(++i), 1000);
});`
    }],
    tasks: [{
      q: "Tugma bosilganda taymer ishga tushsin va tugma bloklansin.",
      html: `<button id="btn">Start</button>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  this.disabled = true;
  let i = 0;
  setInterval(() => console.log(++i), 1000);
});`
    }]
  });

  Tm(449, "stop-button", "To'xtatish tugmasi", {
    theory: `<p>Taymer raqamini tashqi o'zgaruvchida saqlab, ikkinchi tugmada <code>clearInterval</code> qilamiz.</p>`,
    examples: [{
      title: "Start / Stop",
      html: `<button id="start">Start</button>
<button id="stop">Stop</button>`,
      js: `let timerId;
let i = 0;
document.querySelector('#start').addEventListener('click', function() {
  clearInterval(timerId);              // ikki marta ishga tushmasin
  timerId = setInterval(() => console.log(++i), 1000);
});
document.querySelector('#stop').addEventListener('click', function() {
  clearInterval(timerId);
});`
    }],
    tasks: [{
      q: "Start bosilsa hisob davom etsin, Stop bosilsa to'xtasin, Reset bosilsa 0 dan boshlansin.",
      html: `<button id="start">Start</button>
<button id="stop">Stop</button>
<button id="reset">Reset</button>`,
      js: `let timerId;
let i = 0;
document.querySelector('#start').addEventListener('click', () => {
  clearInterval(timerId);
  timerId = setInterval(() => console.log(++i), 1000);
});
document.querySelector('#stop').addEventListener('click', () => clearInterval(timerId));
document.querySelector('#reset').addEventListener('click', () => { i = 0; console.log(0); });`
    }]
  });

  Tm(450, "dom", "Taymer va DOM", {
    theory: `<p>Taymer ichida DOM elementlarini o'zgartirib, jonli effektlar yaratiladi: hisoblagich, soat, animatsiya.</p>`,
    examples: [{
      title: "Paragrafdagi hisoblagich",
      html: `<p id="elem">0</p>`,
      js: `let elem = document.querySelector('#elem');
setInterval(function() {
  elem.textContent = Number(elem.textContent) + 1;
}, 1000);`
    }],
    tasks: [{
      q: "Inputdagi son har soniyada kvadratga ko'tarilsin.",
      html: `<input id="inp" value="2">`,
      js: `let inp = document.querySelector('#inp');
let timerId = setInterval(function() {
  inp.value = inp.value ** 2;
  if (inp.value > 1e9) clearInterval(timerId);   // juda katta bo'lib ketmasin
}, 1000);`
    }]
  });

  Tm(451, "timers-context-losing", "Taymerlar va kontekst yo'qolishi", {
    theory: `<p><code>setInterval</code> ga oddiy funksiya berilsa, uning ichida <code>this</code> endi element emas. Yechim — strelkali funksiya yoki <code>let self = this</code>.</p>`,
    examples: [{
      title: "Strelkali funksiya bilan",
      html: `<input type="button" id="elem" value="1">`,
      js: `document.querySelector('#elem').addEventListener('click', function() {
  setInterval(() => {
    this.value = Number(this.value) + 1;    // tashqi this — tugma
  }, 1000);
});`
    }],
    tasks: [fix("Tugma bosilganda uning qiymati har soniyada 1 ga oshishi kerak, lekin hech narsa bo'lmaydi. Tuzating va sababini tushuntiring.", `<input type="button" id="elem" value="1">`, `let elem = document.querySelector('#elem');
elem.addEventListener('click', function() {
  setInterval(function() {
    this.value = Number(this.value) + 1;
  }, 1000);
});`, `let elem = document.querySelector('#elem');
elem.addEventListener('click', function() {
  // oddiy funksiyada this — tugma emas edi; strelkali funksiya tashqi this ni oladi
  setInterval(() => {
    this.value = Number(this.value) + 1;
  }, 1000);
});`)]
  });

  Tm(452, "practicum", "Amaliyot: taymerlar va DOM", {
    theory: `<p>Taymerlar va DOM bo'yicha amaliy masalalar.</p>`,
    examples: [{
      title: "Soat",
      html: `<p id="clock" style="font-size:24px;font-family:monospace"></p>`,
      js: `let clock = document.querySelector('#clock');
function addZero(num) {
  return num <= 9 ? '0' + num : num;
}
function show() {
  let d = new Date();
  clock.textContent = addZero(d.getHours()) + ':' + addZero(d.getMinutes()) + ':' + addZero(d.getSeconds());
}
show();
setInterval(show, 1000);`
    }],
    tasks: [
      { q: "Tugma bosilganda paragrafdagi son har soniyada 1 ga kamaysin, 0 da to'xtasin.", html: `<p id="p">10</p>
<button id="btn">Start</button>`, js: `let p = document.querySelector('#p');
document.querySelector('#btn').addEventListener('click', function() {
  let timerId = setInterval(function() {
    p.textContent = Number(p.textContent) - 1;
    if (Number(p.textContent) === 0) clearInterval(timerId);
  }, 1000);
});` },
      { q: "Inputga son kiritib, fokus ketganda pastdagi paragrafda shu sondan teskari sanoq boshlansin.", html: `<input id="inp" type="number" value="5">
<p id="out"></p>`, js: `let out = document.querySelector('#out');
document.querySelector('#inp').addEventListener('blur', function() {
  let n = Number(this.value);
  out.textContent = n;
  let timerId = setInterval(function() {
    n--;
    out.textContent = n;
    if (n <= 0) clearInterval(timerId);
  }, 1000);
});` },
      { q: "Paragraf har soniyada rangini qizildan yashilga va aksincha almashtirsin.", html: `<p id="p" style="color:red">Rangli matn</p>`, js: `let p = document.querySelector('#p');
setInterval(function() {
  p.style.color = p.style.color === 'red' ? 'green' : 'red';
}, 1000);` },
      { q: "Ikki tugma: birinchisi paragrafda 1 dan cheksiz sanoqni boshlasin, ikkinchisi to'xtatsin.", html: `<p id="p">0</p>
<button id="go">Start</button>
<button id="stop">Stop</button>`, js: `let p = document.querySelector('#p');
let timerId;
document.querySelector('#go').addEventListener('click', function() {
  clearInterval(timerId);
  timerId = setInterval(() => p.textContent = Number(p.textContent) + 1, 1000);
});
document.querySelector('#stop').addEventListener('click', () => clearInterval(timerId));` }
    ]
  });

  Tm(453, "delay", "Bajarishdan oldin kechikish", {
    theory: `<p><code>setTimeout(func, ms)</code> — <code>func</code> ni <b>bir marta</b>, <code>ms</code> millisekunddan keyin chaqiradi. Bekor qilish: <code>clearTimeout(raqam)</code>.</p>`,
    examples: [{
      title: "2 soniyadan keyin",
      js: `console.log('boshlandi');
setTimeout(function() {
  console.log('2 soniya o\\'tdi');
}, 2000);
console.log('setTimeout kutmaydi — bu darhol chiqadi');`
    }],
    tasks: [{
      q: "Tugma bosilgandan 3 soniya o'tib paragrafda xabar paydo bo'lsin.",
      html: `<button id="btn">Bosing</button>
<p id="out"></p>`,
      js: `document.querySelector('#btn').addEventListener('click', function() {
  setTimeout(function() {
    document.querySelector('#out').textContent = 'Xabar keldi!';
  }, 3000);
});`
    }]
  });

  Tm(454, "delay-timer", "Kechikish orqali taymer", {
    theory: `<p><code>setTimeout</code> ni funksiya ichida o'zini qayta rejalashtirish uchun ishlatib, <code>setInterval</code> ga o'xshash taymer yasash mumkin. Afzalligi: har qadamda kechikishni o'zgartirish yoki shart bilan to'xtatish oson.</p>`,
    examples: [{
      title: "Rekursiv setTimeout",
      js: `let i = 0;
function tick() {
  console.log(++i);
  if (i < 5) {
    setTimeout(tick, 1000);    // keyingi qadamni rejalashtiramiz
  }
}
tick();`
    }],
    tasks: [{
      q: "<code>setTimeout</code> bilan 10 dan 0 gacha teskari sanoqni yasang.",
      js: `let n = 10;
function tick() {
  console.log(n);
  if (n > 0) {
    n--;
    setTimeout(tick, 1000);
  }
}
tick();`
    }]
  });
})();
