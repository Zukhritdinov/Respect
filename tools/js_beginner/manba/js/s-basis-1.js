/* Darslar 0–33: JavaScript asoslari (ishga tushirish, o'zgaruvchilar, amallar, satrlar) */
(function () {
  const S = "JS asoslari";
  const U = "https://code.mu/ru/javascript/book/prime/basis/";
  const add = (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));

  add(0, "intro", "JavaScript ga kirish", {
    theory: `
<p><b>JavaScript</b> brauzerda HTML va CSS bilan birga ishlaydigan dasturlash tili. HTML sahifa <b>tuzilishini</b>, CSS esa <b>ko'rinishini</b> beradi. JavaScript sahifani <b>"jonlantiradi"</b>: foydalanuvchi harakatlariga javob beradi, rasmlarni almashtiradi, menyularni ochadi, hisob-kitob qiladi.</p>
<p>Bu kursda avval tilning o'zi o'rganiladi (o'zgaruvchilar, shartlar, sikllar, funksiyalar), keyin DOM (sahifa elementlari bilan ishlash).</p>
<div class="tip">Har bir misoldagi kodni o'zgartirib, <b>"▶ Ishga tushirish"</b> tugmasini bosishingiz mumkin. <code>alert</code> chiqargan xabarlar o'ng tomondagi konsol oynasida <code>alert: …</code> ko'rinishida chiqadi.</div>`,
    examples: [{
      title: "Birinchi dastur",
      js: `alert('Salom, dunyo!'); // ekranga xabar oynasini chiqaradi`
    }],
    tasks: [{
      q: "Birinchi dasturingizni yozing: u ekranga biror matn chiqarsin.",
      js: `alert('Men JavaScript o\\'rganyapman!'); // ' belgisini \\' qilib yozamiz`
    }]
  });

  add(1, "run", "JavaScript ni ishga tushirish", {
    theory: `
<p>JavaScript kodi HTML sahifa ichida <code>&lt;script&gt;</code> tegiga yoziladi. Bu tegni sahifaning istalgan joyiga qo'yish mumkin: <code>&lt;head&gt;</code> ichiga ham, <code>&lt;body&gt;</code> ichiga ham.</p>
<p>Brauzer sahifani o'qiyotganda <code>&lt;script&gt;</code> ga yetib kelsa, ichidagi kodni darhol bajaradi.</p>`,
    examples: [{
      title: "script tegi qayerda turadi",
      html: `<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">               <!-- harflar to'g'ri chiqishi uchun -->
    <title>Sahifa nomi</title>
    <script>
      alert('Bu kod head ichida');       // JS kodi shu yerga yoziladi
    </script>
  </head>
  <body>
    Sahifaning asosiy matni.             <!-- ko'rinadigan qism -->
  </body>
</html>`
    }]
  });

  add(2, "first-program", "Birinchi dastur", {
    theory: `
<p>Birinchi dasturimiz ekranga xabar chiqaradi. Buning uchun <code>alert</code> funksiyasi ishlatiladi.</p>
<p>Kodni HTML faylga joylang, faylni brauzerda oching va matnli dialog oynasini ko'rasiz.</p>`,
    examples: [{
      title: "To'liq fayl",
      html: `<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Mening birinchi dasturim</title>
    <script>
      alert('Salom, dunyo!');   // dialog oynasida matn chiqadi
    </script>
  </head>
  <body>
    mening birinchi dasturim
  </body>
</html>`
    }],
    tasks: [{
      q: "Birinchi dasturingiz bilan fayl yarating. U ekranga biror matn chiqarsin.",
      js: `alert('Bu mening birinchi dasturim'); // istalgan matnni qo'shtirnoq ichida yozamiz`
    }]
  });

  add(3, "first-program-analysis", "Dastur kodini tahlil qilish", {
    theory: `
<p>Dasturni qismlarga ajratamiz: <code>alert('Salom, dunyo!');</code></p>
<ul>
  <li><code>alert</code> — <b>funksiya</b> nomi. Funksiya biror ishni bajaradi, <code>alert</code> ekranga dialog oynasini chiqaradi.</li>
  <li><code>( )</code> — qavslar ichiga funksiyaning <b>parametrlari</b> yoziladi. Bu yerda parametr bitta: chiqariladigan matn.</li>
  <li><code>'Salom, dunyo!'</code> — <b>satr</b> (matn). Satrlar qo'shtirnoq ichida yoziladi.</li>
  <li><code>;</code> — buyruq tugaganini bildiradi.</li>
</ul>
<p>Ba'zi funksiyalar bir nechta parametr oladi, ular vergul bilan ajratiladi.</p>`,
    examples: [{
      title: "Funksiya, parametr, satr",
      js: `alert('Birinchi xabar');   // alert — funksiya, 'Birinchi xabar' — parametr
alert('Ikkinchi xabar');   // buyruqlar ketma-ket, yuqoridan pastga bajariladi`
    }]
  });

  add(4, "next-examples", "Keyingi misollar", {
    theory: `
<p>Bundan buyon JavaScript ni qanday ulash har safar ko'rsatilmaydi. Faqat JS kodning o'zi yoziladi. U <code>&lt;script&gt;</code> tegi ichida turadi deb hisoblanadi.</p>`,
    examples: [{
      title: "Qisqa ko'rinish",
      js: `alert('Salom, dunyo!'); // bu qator <script> ichida turibdi deb hisoblaymiz`
    }],
    tasks: [{
      q: "Dastur yozing: u ekranga ketma-ket ikkita turli matn chiqarsin.",
      js: `alert('Birinchi matn');  // avval shu chiqadi
alert('Ikkinchi matn');  // birinchi oyna yopilgach shu chiqadi`
    }]
  });

  add(5, "files-script", "Skriptli fayllar", {
    theory: `
<p>JS kodni alohida <code>.js</code> faylga yozib, HTML ga ulash mumkin. Buning uchun <code>&lt;script&gt;</code> tegining <code>src</code> atributiga fayl yo'li yoziladi.</p>
<div class="tip">Katta loyihalarda kod doim alohida fayllarda saqlanadi: shunday qilganda HTML toza qoladi va bitta skriptni ko'p sahifada ishlatish mumkin bo'ladi.</div>`,
    examples: [{
      title: "script.js faylini ulash",
      run: false,
      labels: { html: "index.html", js: "script.js" },
      html: `<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <script src="script.js"></script>  <!-- src — ulanadigan fayl yo'li -->
  </head>
  <body>
  </body>
</html>`,
      js: `alert('text'); // script.js fayli ichidagi kod`
    }],
    tasks: [{
      q: "Skript fayli yarating va uni HTML faylingizga ulang. Ishlashini tekshiring.",
      run: false,
      labels: { html: "index.html", js: "script.js" },
      html: `<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Skript ulash</title>
    <script src="script.js"></script>  <!-- index.html bilan bitta papkada -->
  </head>
  <body></body>
</html>`,
      js: `alert('script.js ulandi!'); // sahifa ochilganda shu xabar chiqsa — hammasi to'g'ri`
    }]
  });

  add(6, "files-script-multiple", "Bir nechta skript fayli", {
    theory: `
<p>Bir nechta <code>&lt;script&gt;</code> tegi bilan bir nechta faylni ulash mumkin. Ular <b>yozilgan tartibda</b> ketma-ket bajariladi.</p>`,
    examples: [{
      title: "Ikki faylni ulash",
      run: false,
      labels: { html: "index.html" },
      html: `<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <script src="script1.js"></script>  <!-- avval shu bajariladi -->
    <script src="script2.js"></script>  <!-- keyin shu -->
  </head>
  <body></body>
</html>`
    }],
    tasks: [{
      q: "Uchta skript fayli yarating va ularni HTML faylga ulang. Ishlashini tekshiring.",
      run: false,
      labels: { html: "index.html", js: "script1.js / script2.js / script3.js" },
      html: `<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <script src="script1.js"></script>
    <script src="script2.js"></script>
    <script src="script3.js"></script>
  </head>
  <body></body>
</html>`,
      js: `// script1.js:
alert(1);
// script2.js:
alert(2);
// script3.js:
alert(3);
// Sahifa ochilganda 1, 2, 3 ketma-ket chiqadi`
    }]
  });

  add(7, "files-script-note", "script tegi haqida eslatma", {
    theory: `
<p>Bitta <code>&lt;script&gt;</code> tegida <b>yoki</b> kod yoziladi, <b>yoki</b> fayl ulanadi. Ikkalasini birga qilib bo'lmaydi: <code>src</code> berilsa, teg ichidagi kod <b>e'tiborga olinmaydi</b>.</p>`,
    examples: [{
      title: "Bu kod ishlamaydi",
      run: false,
      html: `<script src="script.js">
  alert('text');      <!-- bu qator BAJARILMAYDI, chunki src berilgan -->
</script>

<!-- To'g'risi: ikki alohida teg -->
<script src="script.js"></script>
<script>
  alert('text');
</script>`
    }]
  });

  add(8, "files-caching", "Fayllarni keshlash", {
    theory: `
<p>Brauzer ulangan JS fayllarni <b>keshlashi</b> mumkin, ya'ni sayt tezroq ochilishi uchun ularni o'zida saqlab qo'yadi. Natijada siz kodni o'zgartirsangiz ham, brauzer <b>eski</b> nusxani ishlatishi mumkin.</p>
<p>Yechimlari: brauzer keshini tozalash (<b>Ctrl+F5</b>) yoki fayl nomidan keyin versiya raqamini qo'shish: <code>script.js?v=1</code>. Kod o'zgarganda raqamni oshirasiz (<code>?v=2</code>) va brauzer faylni qayta yuklaydi.</p>`,
    tasks: [{
      q: "Faylingizni shunday ulangki, nomidan keyin versiya raqami tursin.",
      run: false,
      html: `<script src="script.js?v=1"></script>  <!-- ?v=1 — versiya; o'zgartirganda 2, 3 ... qiling -->`
    }]
  });

  add(9, "strict-mode", "Qat'iy rejim (use strict)", {
    theory: `
<p>Zamonaviy JavaScript da skriptning birinchi qatoriga <code>"use strict";</code> yoziladi. Bu <b>qat'iy rejim</b>ni yoqadi: brauzer zamonaviy qoidalarni qo'llaydi va ko'p xatolarni e'tiborsiz qoldirmasdan ko'rsatadi.</p>
<p>Keyingi misollarda u yozilmaydi, lekin o'z loyihalaringizda doim yoqing.</p>`,
    examples: [{
      title: "Qat'iy rejim xatoni ko'rsatadi",
      js: `"use strict";       // birinchi qator — qat'iy rejim yoqildi
alert('text!');     // oddiy kod

x = 5;              // XATO: x e'lon qilinmagan (let yo'q) — konsolda xato chiqadi`
    }],
    tasks: [{
      q: "Skriptingizda qat'iy rejimni yoqing.",
      js: `"use strict";              // doim eng birinchi qatorda
alert('Qat\\'iy rejim yoqildi');`
    }]
  });

  add(10, "comments", "Izohlar", {
    theory: `
<p><b>Izoh</b> — kod ichidagi tushuntirish matni. Brauzer uni bajarmaydi. Bu kursdagi barcha kodlar izohlar bilan tushuntirilgan.</p>
<ul>
  <li><code>// matn</code> — bir qatorli izoh (qator oxirigacha);</li>
  <li><code>/* matn */</code> — ko'p qatorli izoh.</li>
</ul>
<p>Izoh bilan kodning bir qismini vaqtincha "o'chirib" qo'yish ham mumkin.</p>`,
    examples: [{
      title: "Ikki xil izoh",
      js: `// Bu bir qatorli izoh — bajarilmaydi
alert('1'); // qator oxirida ham bo'ladi

/*
  Bu ko'p qatorli izoh.
  alert('2');  <- bu qator ham bajarilmaydi
*/

alert('3');`
    }],
    tasks: [{
      q: "Kodga ikki xil izoh yozing va ikkinchi <code>alert</code> ni izoh orqali o'chirib qo'ying.",
      js: `alert('ko\\'rinadi');   // bu ishlaydi
// alert('ko\\'rinmaydi'); — izohga olindi
/* bu yerga uzun
   tushuntirish yozish mumkin */`
    }]
  });

  add(11, "variables", "O'zgaruvchilar", {
    theory: `
<p><b>O'zgaruvchi</b> — ma'lumot (son, satr va h.k.) saqlanadigan "quti". Har bir o'zgaruvchining <b>nomi</b> bor.</p>
<p>Nom lotin harflari, raqamlar, <code>$</code> va <code>_</code> belgilaridan tuziladi, lekin <b>raqam bilan boshlanmaydi</b>. Misollar: <code>str</code>, <code>my_str</code>, <code>myStr</code>, <code>a1</code>, <code>$a</code>.</p>
<p>O'zgaruvchi <code>let</code> kalit so'zi bilan <b>e'lon qilinadi</b>. Unga qiymat <code>=</code> (tenglash, ya'ni "yozish") amali bilan beriladi.</p>
<div class="rule"><code>let</code> faqat bir marta, e'lon qilishda yoziladi. Keyin o'zgaruvchidan faqat nomi orqali foydalaniladi.</div>`,
    examples: [{
      title: "E'lon qilish va qiymat berish",
      js: `let a = 3;   // a o'zgaruvchisini e'lon qildik va 3 ni yozdik
alert(a);    // 3 — o'zgaruvchi ichidagi qiymat chiqadi`
    }, {
      title: "Avval e'lon, keyin qiymat",
      js: `let a;       // e'lon qildik (hozircha bo'sh)
a = 3;       // endi qiymat yozdik — let yozilmaydi!
alert(a);    // 3`
    }],
    tasks: [{
      q: "<code>num</code> o'zgaruvchisini yarating va unga 123 ni yozing. Uning qiymatini <code>alert</code> bilan ekranga chiqaring.",
      js: `let num = 123;   // o'zgaruvchi yaratildi
alert(num);      // 123`
    }]
  });

  add(12, "variables-using", "O'zgaruvchilardan foydalanish", {
    theory: `
<p>O'zgaruvchi e'lon qilingach, uni nomi bilan istalgan joyda ishlatish mumkin: ekranga chiqarish, boshqa o'zgaruvchiga yozish, hisoblashda qatnashtirish.</p>
<div class="warn">O'zgaruvchi nomi qo'shtirnoqsiz yoziladi! <code>alert(a)</code> o'zgaruvchi qiymatini chiqaradi, <code>alert('a')</code> esa "a" harfini.</div>`,
    examples: [{
      title: "Nom va satr farqi",
      js: `let a = 10;
alert(a);     // 10 — o'zgaruvchi qiymati
alert('a');   // a  — oddiy satr (harf)

let b = a;    // b ga a ning qiymatini yozdik
alert(b);     // 10`
    }],
    tasks: [{
      q: "<code>a</code> o'zgaruvchisiga 5 yozing, keyin <code>b</code> o'zgaruvchisiga <code>a</code> ning qiymatini yozing va <code>b</code> ni chiqaring.",
      js: `let a = 5;   // 1-o'zgaruvchi
let b = a;   // a dagi qiymat b ga nusxalanadi
alert(b);    // 5`
    }]
  });

  add(13, "variables-multiple", "Bir nechta o'zgaruvchini e'lon qilish", {
    theory: `
<p>Bir nechta o'zgaruvchini bitta <code>let</code> bilan, vergul orqali e'lon qilish mumkin: <code>let a = 1, b = 2, c = 3;</code></p>
<p>Avval hammasini e'lon qilib, keyin qiymat berish ham mumkin.</p>`,
    examples: [{
      title: "Uch xil usul",
      js: `let a = 1;            // 1-usul: har biri alohida
let b = 2;

let c = 3, d = 4;     // 2-usul: bitta let, vergul bilan

let e, f;             // 3-usul: avval e'lon,
e = 5;                // keyin qiymat
f = 6;

alert(a + b + c + d + e + f); // 21`
    }],
    tasks: [{
      q: "O'zgaruvchilarni e'lon qilishning barcha usullarini o'zingiz sinab ko'ring.",
      js: `let x = 10;          // alohida
let y = 20, z = 30;  // bitta let bilan
let p, q;            // avval e'lon
p = 40;
q = 50;
alert(x);  alert(y);  alert(z);  alert(p);  alert(q);`
    }]
  });

  add(14, "variables-changes", "O'zgaruvchi qiymatini o'zgartirish", {
    theory: `
<p>O'zgaruvchiga qayta-qayta yangi qiymat yozish mumkin. Yangi qiymat yozilganda <b>eskisi o'chib ketadi</b>.</p>`,
    examples: [{
      title: "Qiymat ustidan yozish",
      js: `let a;      // e'lon qildik
a = 1;      // 1 ni yozdik
alert(a);   // 1
a = 2;      // 2 ni yozdik — 1 o'chdi
alert(a);   // 2`
    }],
    tasks: [{
      q: "<code>a</code> o'zgaruvchisini yarating. Unga 10 yozib, ekranga chiqaring. Keyin unga 20 yozib, yana chiqaring.",
      js: `let a = 10;  // boshlang'ich qiymat
alert(a);    // 10
a = 20;      // yangi qiymat (let yozilmaydi!)
alert(a);    // 20`
    }]
  });

  add(15, "variables-multiple-let", "Bitta o'zgaruvchiga bir necha let", {
    theory: `
<p>Bitta o'zgaruvchini <code>let</code> bilan <b>ikki marta</b> e'lon qilib bo'lmaydi, bu xatoga olib keladi.</p>
<p>Yechimlari: ikki xil nomli o'zgaruvchi ishlating yoki o'zgaruvchini bir marta e'lon qilib, keyin unga faqat qiymat yozing.</p>`,
    examples: [{
      title: "Xato: let ikki marta",
      js: `let a = 1;
alert(a);
let a = 2;   // XATO: a allaqachon e'lon qilingan
alert(a);`
    }, {
      title: "To'g'risi",
      js: `let a = 1;   // bir marta e'lon
alert(a);
a = 2;       // keyin faqat qiymat yozamiz
alert(a);`
    }]
  });

  add(16, "math-operations-numbers", "Sonlar bilan matematik amallar", {
    theory: `
<p>JavaScript da to'rt asosiy amal bor: <code>+</code> qo'shish, <code>-</code> ayirish, <code>*</code> ko'paytirish, <code>/</code> bo'lish. Natijani o'zgaruvchiga yozib, keyin chiqarish mumkin.</p>`,
    examples: [{
      title: "To'rt amal",
      js: `let a = 1 + 2;  alert(a);  // 3
let b = 3 - 2;  alert(b);  // 1
let c = 3 * 2;  alert(c);  // 6
let d = 4 / 2;  alert(d);  // 2`
    }],
    tasks: [{
      q: "<code>a</code> o'zgaruvchisini yarating va unga 1, 2 va 3 sonlarining yig'indisini yozing. <code>a</code> ning qiymatini <code>alert</code> bilan chiqaring.",
      js: `let a = 1 + 2 + 3;  // yig'indi hisoblanib, a ga yoziladi
alert(a);           // 6`
    }]
  });

  add(17, "math-operations-variables", "O'zgaruvchilar bilan matematik amallar", {
    theory: `
<p>Amallarni faqat sonlar bilan emas, sonli <b>o'zgaruvchilar</b> bilan ham bajarish mumkin. Bunda o'zgaruvchilar ichidagi qiymatlar ishlatiladi.</p>`,
    examples: [{
      title: "O'zgaruvchilarni qo'shish",
      js: `let a = 1;
let b = 2;
alert(a + b);    // 3 — natijani darhol chiqarish

let c = a + b;   // yoki avval yangi o'zgaruvchiga yozish
alert(c);        // 3`
    }],
    tasks: [{
      q: "<code>a</code> o'zgaruvchisiga 10, <code>b</code> ga 2 yozing. Ularning yig'indisi, ayirmasi, ko'paytmasi va bo'linmasini chiqaring.",
      js: `let a = 10;
let b = 2;
alert(a + b);  // 12
alert(a - b);  // 8
alert(a * b);  // 20
alert(a / b);  // 5`
    }, {
      q: "<code>c</code> ga 15, <code>d</code> ga 2 yozing. Ularning yig'indisini <code>res</code> o'zgaruvchisiga yozib, chiqaring.",
      js: `let c = 15;
let d = 2;
let res = c + d;   // yig'indini yangi o'zgaruvchiga yozamiz
alert(res);        // 17`
    }]
  });

  add(18, "math-operations-priority", "Matematik amallar ustuvorligi", {
    theory: `
<p>JavaScript da amallarning ustuvorligi matematikadagidek: avval <b>ko'paytirish va bo'lish</b>, keyin <b>qo'shish va ayirish</b> bajariladi.</p>
<p>Masalan, <code>2 * 2 + 3</code> da avval 2·2 = 4 hisoblanadi, keyin 3 qo'shiladi va natija 7 bo'ladi.</p>`,
    examples: [{
      title: "Avval ko'paytirish",
      js: `let a = 2 * 2 + 3;
alert(a);   // 7  (4 + 3)`
    }],
    tasks: [
      { q: "Kodni ishga tushirmasdan, nima chiqishini aniqlang: <code>let a = 5 + 5 * 3;</code>", js: `let a = 5 + 5 * 3;  // avval 5*3=15, keyin 5+15
alert(a);           // 20` },
      { q: "Ishga tushirmasdan aniqlang: <code>let a = 5 + 5 * 3 + 3;</code>", js: `let a = 5 + 5 * 3 + 3;  // 5 + 15 + 3
alert(a);               // 23` },
      { q: "Ishga tushirmasdan aniqlang: <code>let a = 8 / 2 + 2;</code>", js: `let a = 8 / 2 + 2;  // avval 8/2=4, keyin 4+2
alert(a);           // 6` },
      { q: "Ishga tushirmasdan aniqlang: <code>let a = 8 + 2 / 2;</code>", js: `let a = 8 + 2 / 2;  // avval 2/2=1, keyin 8+1
alert(a);           // 9` }
    ]
  });

  add(19, "math-operations-equal", "Teng ustuvorlik", {
    theory: `
<p>Ko'paytirish va bo'lishning ustuvorligi <b>teng</b>. Ular <b>chapdan o'ngga</b> navbat bilan bajariladi. Qo'shish va ayirish ham shunday.</p>`,
    examples: [{
      title: "Chapdan o'ngga",
      js: `alert(8 / 2 * 4);       // 16  (avval 8/2=4, keyin 4*4)
alert(8 * 2 / 4);       // 4   (avval 8*2=16, keyin 16/4)
alert(16 / 2 / 2 / 2);  // 2   (har bir bo'lish oldingisiga qo'llanadi)`
    }],
    tasks: [
      { q: "Ishga tushirmasdan aniqlang: <code>let a = 8 / 2 * 2;</code>", js: `let a = 8 / 2 * 2;  // 8/2=4, 4*2=8
alert(a);           // 8` },
      { q: "Ishga tushirmasdan aniqlang: <code>let a = 8 * 4 / 2 / 2;</code>", js: `let a = 8 * 4 / 2 / 2;  // 32 / 2 / 2
alert(a);               // 8` }
    ]
  });

  add(20, "math-operations-parentheses", "Guruhlovchi qavslar", {
    theory: `
<p>Amallar tartibini <b>qavslar</b> bilan o'zgartirish mumkin: qavs ichidagi amal birinchi bajariladi. Qavslar ichma-ich ham bo'lishi mumkin.</p>
<p>Ba'zan qavslar ortiqcha bo'lsa ham qo'yiladi. Masalan, <code>(2 * 2) + 3</code> natijani o'zgartirmaydi, lekin kodni o'qishni osonlashtiradi.</p>`,
    examples: [{
      title: "Qavs ustuvorlikni o'zgartiradi",
      js: `alert(2 * (2 + 3));            // 10  (avval 2+3=5)
alert(2 * (2 + 4 * (3 + 1)));  // 36  (3+1=4, 4*4=16, 2+16=18, 2*18)
alert((2 * 2) + 3);            // 7   (qavs ortiqcha, lekin xato emas)`
    }],
    tasks: [
      { q: "Ishga tushirmasdan aniqlang: <code>let a = (2 + 3) * (2 + 3);</code>", js: `let a = (2 + 3) * (2 + 3);  // 5 * 5
alert(a);                   // 25` },
      { q: "Ishga tushirmasdan aniqlang: <code>let a = (2 + 3) * 2 + 3;</code>", js: `let a = (2 + 3) * 2 + 3;  // 5*2=10, 10+3
alert(a);                 // 13` },
      { q: "Ishga tushirmasdan aniqlang: <code>let a = 2 * (2 + 4 * (3 + 1));</code>", js: `let a = 2 * (2 + 4 * (3 + 1));  // 2 * (2 + 16)
alert(a);                       // 36` },
      { q: "Ishga tushirmasdan aniqlang: <code>2 * 8 / 4</code>, <code>(2 * 8) / 4</code> va <code>2 * (8 / 4)</code>.", js: `alert(2 * 8 / 4);    // 4
alert((2 * 8) / 4);  // 4
alert(2 * (8 / 4));  // 4 — uchalasida natija bir xil` }
    ]
  });

  add(21, "fractions", "Kasr sonlar", {
    theory: `
<p>JavaScript da kasr sonlar <b>nuqta</b> bilan yoziladi (vergul emas!): <code>0.5</code>, <code>2.75</code>. Bo'lish natijasi ham kasr bo'lishi mumkin.</p>`,
    examples: [{
      title: "Kasr sonlar",
      js: `let a = 0.5 + 0.5;
alert(a);        // 1
alert(5 / 2);    // 2.5
alert(1.5 * 2);  // 3`
    }],
    tasks: [{
      q: "<code>a</code> ga 1.5, <code>b</code> ga 0.75 yozing va ularning yig'indisini chiqaring.",
      js: `let a = 1.5;     // kasr — nuqta bilan
let b = 0.75;
alert(a + b);    // 2.25`
    }]
  });

  add(22, "negative-numbers", "Manfiy sonlar", {
    theory: `
<p>Manfiy son oldiga <code>-</code> qo'yiladi: <code>-5</code>. O'zgaruvchi oldiga minus qo'yilsa, uning qiymati <b>teskari ishorali</b> bo'ladi.</p>`,
    examples: [{
      title: "Minus belgisi",
      js: `let a = -5;
alert(a);       // -5
let b = 3;
alert(-b);      // -3 — ishorasi teskari
alert(-a);      // 5  — minusning minusi plyus`
    }],
    tasks: [{
      q: "<code>a</code> ga 10 yozing. <code>-a</code> va <code>a - 15</code> ni chiqaring.",
      js: `let a = 10;
alert(-a);      // -10
alert(a - 15);  // -5`
    }]
  });

  add(23, "numbers-plus", "O'zgaruvchi oldidagi plyus", {
    theory: `
<p>O'zgaruvchi oldiga <code>+</code> qo'yish ham mumkin: <code>+a</code>. Son bilan ishlaganda bu hech narsani o'zgartirmaydi.</p>
<p>Lekin satr oldidagi plyus uni <b>songa aylantiradi</b>: <code>+'5'</code> natijasi <code>5</code> bo'ladi. Bu keyinchalik juda kerak bo'ladi.</p>`,
    examples: [{
      title: "Unary plyus",
      js: `let a = 5;
alert(+a);        // 5 — son o'zgarmadi
let s = '5';      // bu satr
alert(+s + 1);    // 6 — + satrni songa aylantirdi
alert(s + 1);     // 51 — plyussiz satrlar yopishadi`
    }]
  });

  add(24, "division-remainder", "Bo'lishdan qoldiq", {
    theory: `
<p><code>%</code> amali bo'lishdan qolgan <b>qoldiq</b>ni beradi. Masalan, <code>10 % 3</code> natijasi 1, chunki 10 = 3·3 + <b>1</b>.</p>
<p>Agar <code>a % b === 0</code> bo'lsa, <code>a</code> soni <code>b</code> ga <b>qoldiqsiz bo'linadi</b>. Bu juda ko'p ishlatiladi.</p>`,
    examples: [{
      title: "Qoldiqni topish",
      js: `alert(10 % 3);  // 1
alert(10 % 2);  // 0 — 10 juft son
alert(7 % 10);  // 7 — bo'linuvchi kichik bo'lsa, o'zi qoladi`
    }],
    tasks: [{
      q: "<code>let a = 13; let b = 5;</code> o'zgaruvchilarini bo'lishdan qolgan qoldiqni toping.",
      js: `let a = 13;
let b = 5;
alert(a % b);   // 3  (13 = 5*2 + 3)`
    }]
  });

  add(25, "numbers-powering", "Darajaga ko'tarish", {
    theory: `
<p><code>**</code> amali sonni <b>darajaga ko'taradi</b>: <code>2 ** 3</code> = 2·2·2 = 8.</p>`,
    examples: [{
      title: "Daraja",
      js: `alert(2 ** 3);    // 8
alert(10 ** 2);   // 100
let a = 3;
alert(a ** 2);    // 9 — kvadrat`
    }],
    tasks: [{
      q: "<code>a</code> ga 2 yozing. Uning 10-darajasini toping.",
      js: `let a = 2;
alert(a ** 10);   // 1024`
    }]
  });

  add(26, "numbers-powering-precedence", "Darajaning ustuvorligi", {
    theory: `
<p>Darajaga ko'tarish ko'paytirish va bo'lishdan <b>oldin</b> bajariladi: <code>2 * 3 ** 2</code> = 2 · 9 = 18.</p>`,
    examples: [{
      title: "Avval daraja",
      js: `alert(2 * 3 ** 2);    // 18  (3**2=9, keyin 2*9)
alert((2 * 3) ** 2);  // 36  (qavs bilan avval 2*3)`
    }],
    tasks: [{
      q: "Ishga tushirmasdan aniqlang: <code>let a = 3 * 2 ** 3;</code>",
      js: `let a = 3 * 2 ** 3;  // 2**3=8, 3*8
alert(a);            // 24`
    }]
  });

  add(27, "strings", "Satrlar", {
    theory: `
<p><b>Satr</b> (string) — matn ko'rinishidagi ma'lumot. U <b>bittalik</b> <code>'…'</code> yoki <b>qo'sh</b> <code>"…"</code> qo'shtirnoq ichida yoziladi.</p>
<div class="tip">Satr ichida apostrof (<code>o'zbek</code>) bo'lsa, satrni qo'sh qo'shtirnoqqa oling: <code>"o'zbek"</code>. Yoki apostrofni <code>\\'</code> ko'rinishida yozing.</div>`,
    examples: [{
      title: "Satrlar",
      js: `let str1 = 'abc';         // bittalik qo'shtirnoq
let str2 = "def";         // qo'sh qo'shtirnoq — farqi yo'q
let str3 = "o'zbek tili"; // apostrof bo'lgani uchun qo'sh qo'shtirnoq
alert(str1);
alert(str3);`
    }],
    tasks: [{
      q: "<code>str</code> o'zgaruvchisiga <code>'abc'</code> satrini yozing va chiqaring.",
      js: `let str = 'abc';   // satrli o'zgaruvchi
alert(str);        // abc`
    }]
  });

  add(28, "strings-concatenation", "Satrlarni qo'shish", {
    theory: `
<p>Satrlar <code>+</code> bilan <b>qo'shiladi</b> (ulanadi, yopishtiriladi). Bu "konkatenatsiya" deyiladi.</p>
<div class="warn">Son va satrni qo'shsangiz, natija <b>satr</b> bo'ladi: <code>'1' + 2</code> → <code>'12'</code>.</div>`,
    examples: [{
      title: "Satrlarni ulash",
      js: `let str1 = 'abc';
let str2 = 'def';
alert(str1 + str2);         // abcdef
alert(str1 + ' ' + str2);   // abc def — o'rtasiga bo'sh joy
alert('1' + 2);             // 12 — satr + son = satr`
    }],
    tasks: [{
      q: "<code>name</code> ga ismingizni yozing. <code>'Salom, ' + name + '!'</code> ko'rinishidagi satrni chiqaring.",
      js: `let name = 'Aziz';
alert('Salom, ' + name + '!');   // Salom, Aziz!`
    }, {
      q: "<code>str1 = 'abc'</code>, <code>str2 = 'def'</code>. Ularni ulab, natijani <code>str</code> ga yozing va chiqaring.",
      js: `let str1 = 'abc';
let str2 = 'def';
let str = str1 + str2;   // yangi satr
alert(str);              // abcdef`
    }]
  });

  add(29, "strings-length", "Satr uzunligi", {
    theory: `
<p><code>length</code> xossasi satrdagi <b>belgilar soni</b>ni beradi. Bo'sh joy ham belgi hisoblanadi.</p>`,
    examples: [{
      title: "length",
      js: `let str = 'abcde';
alert(str.length);       // 5
alert('salom dunyo'.length); // 11 — bo'sh joy ham sanaladi`
    }],
    tasks: [{
      q: "Satr yozib, uning uzunligini chiqaring.",
      js: `let str = 'JavaScript';
alert(str.length);   // 10`
    }, {
      q: "Ismingiz va familiyangizni bitta satrga ulab, uning uzunligini toping.",
      js: `let name = 'Aziz';
let surname = 'Karimov';
let full = name + ' ' + surname;  // 'Aziz Karimov'
alert(full.length);               // 12`
    }]
  });

  add(30, "template-strings", "Shablon satrlar", {
    theory: `
<p><b>Shablon satr</b> qiya qo'shtirnoq (backtick, klaviaturada <code>Ё</code> tugmasi) ichida yoziladi. Uning ichiga <code>\${o'zgaruvchi}</code> ko'rinishida qiymat qo'yish mumkin. Bu ko'p <code>+</code> yozishdan qulayroq.</p>`,
    examples: [{
      title: "${} ichida o'zgaruvchi",
      js: "let name = 'Aziz';\nlet age = 20;\n// qiya qo'shtirnoq ichida ${...} — qiymat qo'yiladi\nalert(`Mening ismim ${name}, yoshim ${age}`);\nalert(`2 + 3 = ${2 + 3}`);  // ${} ichida ifoda ham bo'ladi"
    }],
    tasks: [{
      q: "<code>str1</code> va <code>str2</code> satrlarini shablon satr yordamida ulang.",
      js: "let str1 = 'abc';\nlet str2 = 'def';\nlet str = `${str1} ${str2}`;  // shablon satr\nalert(str);                   // abc def"
    }]
  });

  add(31, "template-strings-multiline", "Ko'p qatorli satrlar", {
    theory: `
<p>Oddiy qo'shtirnoqli satr bir nechta qatorga bo'linmaydi. Shablon satr esa <b>ko'p qatorli</b> bo'lishi mumkin: unda Enter bosilgan joyda yangi qator boshlanadi.</p>`,
    examples: [{
      title: "Ko'p qatorli matn",
      js: "let str = `1-qator\n2-qator\n3-qator`;   // shablon satr bir necha qatorda\nalert(str);"
    }]
  });

  add(32, "special-values", "Maxsus qiymatlar", {
    theory: `
<p>Sonlar va satrlardan tashqari JavaScript da <b>maxsus qiymatlar</b> ham bor:</p>
<table class="tbl">
  <tr><td><code>undefined</code></td><td>qiymat berilmagan</td></tr>
  <tr><td><code>null</code></td><td>"hech narsa", ataylab bo'sh</td></tr>
  <tr><td><code>true</code> / <code>false</code></td><td>rost / yolg'on</td></tr>
  <tr><td><code>NaN</code></td><td>"son emas" (noto'g'ri hisob natijasi)</td></tr>
  <tr><td><code>Infinity</code></td><td>cheksizlik</td></tr>
</table>
<p>Keyingi darslarda har biri alohida o'tiladi.</p>`
  });

  add(33, "undefined", "undefined qiymati", {
    theory: `
<p>O'zgaruvchi e'lon qilinib, unga qiymat berilmasa, uning qiymati <code>undefined</code> ("aniqlanmagan") bo'ladi.</p>`,
    examples: [{
      title: "Qiymatsiz o'zgaruvchi",
      js: `let a;        // qiymat berilmadi
alert(a);     // undefined`
    }],
    tasks: [{
      q: "Qiymatsiz o'zgaruvchi e'lon qilib, uni chiqaring.",
      js: `let test;
alert(test);  // undefined`
    }]
  });
})();
