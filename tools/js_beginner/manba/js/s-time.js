/* Darslar 313–338: sana va vaqt bilan ishlash (Date obyekti) */
(function () {
  const add = (S, U) => (n, slug, title, o) => LESSONS.push(Object.assign({ n, section: S, title, url: U + slug + "/" }, o));
  const T = add("Sana va vaqt", "https://code.mu/ru/javascript/book/prime/time/");

  T(313, "object-Date", "Date obyekti bilan ishlash", {
    theory: `
<p><code>new Date()</code> joriy sana va vaqtni saqlovchi obyekt yaratadi. Undan qismlar metodlar bilan olinadi:</p>
<ul><li><code>getFullYear()</code> — yil; <code>getMonth()</code> — oy (<b>0 dan</b>: yanvar = 0!);</li>
<li><code>getDate()</code> — oy kuni; <code>getHours()</code>, <code>getMinutes()</code>, <code>getSeconds()</code>.</li></ul>`,
    examples: [{
      title: "Joriy sana qismlari",
      js: `let date = new Date();
console.log(date.getFullYear());   // yil
console.log(date.getMonth() + 1);  // oy (+1, chunki 0 dan sanaladi)
console.log(date.getDate());       // kun
console.log(date.getHours() + ':' + date.getMinutes());`
    }],
    tasks: [{
      q: "Joriy sanani <code>yil-oy-kun</code> ko'rinishida chiqaring.",
      js: `let date = new Date();
console.log(date.getFullYear() + '-' + (date.getMonth() + 1) + '-' + date.getDate());`
    }]
  });

  T(314, "formatting", "Formatlash", {
    theory: `<p>Bir xonali sonlar oldiga nol qo'shish uchun yordamchi funksiya yoziladi yoki <code>String(n).padStart(2, '0')</code> ishlatiladi: 5 → <code>'05'</code>.</p>`,
    examples: [{
      title: "Nol qo'shish",
      js: `function addZero(num) {
  return num < 10 ? '0' + num : String(num);
}
let date = new Date();
let str = addZero(date.getDate()) + '.' + addZero(date.getMonth() + 1) + '.' + date.getFullYear();
console.log(str);              // masalan '04.12.2026'
console.log(String(7).padStart(2, '0'));   // '07'`
    }],
    tasks: [{
      q: "Joriy vaqtni <code>'soat:daqiqa:soniya'</code> ko'rinishida, har biri ikki xonali qilib chiqaring.",
      js: `let d = new Date();
let pad = n => String(n).padStart(2, '0');
console.log(pad(d.getHours()) + ':' + pad(d.getMinutes()) + ':' + pad(d.getSeconds()));`
    }]
  });

  T(315, "format-changing", "Sana formatini o'zgartirish", {
    theory: `<p>Satr ko'rinishidagi sanani bir formatdan boshqasiga o'tkazish: <code>split</code> bilan bo'lib, kerakli tartibda yig'amiz.</p>`,
    examples: [{
      title: "'2025-12-31' → '31.12.2025'",
      js: `let str = '2025-12-31';
let [year, month, day] = str.split('-');
console.log(day + '.' + month + '.' + year);`
    }],
    tasks: [{
      q: "<code>'31.12.2025'</code> sanasini <code>'2025-12-31'</code> ko'rinishiga keltiring.",
      js: `let str = '31.12.2025';
let [day, month, year] = str.split('.');
console.log(year + '-' + month + '-' + day);`
    }]
  });

  T(316, "weekday-getting", "Hafta kunini olish", {
    theory: `<p><code>getDay()</code> hafta kuni raqamini qaytaradi: <b>0 — yakshanba</b>, 1 — dushanba, ..., 6 — shanba.</p>`,
    examples: [{
      title: "Bugungi hafta kuni",
      js: `let date = new Date();
console.log(date.getDay());     // 0..6`
    }],
    tasks: [
      { q: "Joriy hafta kuni raqamini chiqaring.", js: `console.log(new Date().getDay());` },
      { q: "Bugun dam olish kunimi yoki ish kunimi — aniqlang.", js: `let day = new Date().getDay();
if (day === 0 || day === 6) {
  console.log('dam olish kuni');
} else {
  console.log('ish kuni');
}` },
      { q: "Eng yaqin yakshanbagacha necha kun qolganini aniqlang.", js: `let day = new Date().getDay();
let left = day === 0 ? 0 : 7 - day;
console.log(left);` }
    ]
  });

  T(317, "word-output", "Sanani so'z bilan chiqarish", {
    theory: `<p>Hafta kuni yoki oy nomini chiqarish uchun nomlar massivi tuziladi va <code>getDay()</code>/<code>getMonth()</code> natijasi indeks sifatida ishlatiladi.</p>`,
    examples: [{
      title: "Hafta kuni nomi",
      js: `let days = ['yakshanba', 'dushanba', 'seshanba', 'chorshanba', 'payshanba', 'juma', 'shanba'];
let date = new Date();
console.log(days[date.getDay()]);`
    }],
    tasks: [{
      q: "Joriy oy nomini o'zbekcha chiqaring.",
      js: `let months = ['yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun',
  'iyul', 'avgust', 'sentabr', 'oktabr', 'noyabr', 'dekabr'];
console.log(months[new Date().getMonth()]);`
    }]
  });

  T(318, "time-setting", "Vaqtni o'rnatish", {
    theory: `
<p>Aniq sana yaratish: <code>new Date(yil, oy, kun, soat, daqiqa, soniya)</code> — oy yana <b>0 dan</b>. Mavjud obyektni o'zgartirish: <code>setFullYear</code>, <code>setMonth</code>, <code>setDate</code>, <code>setHours</code> va h.k.</p>`,
    examples: [{
      title: "Aniq sana",
      js: `let date = new Date(2025, 11, 31, 23, 59, 59);   // 31-dekabr 2025
console.log(date.getMonth());   // 11
date.setFullYear(2030);
console.log(date.getFullYear()); // 2030`
    }],
    tasks: [{
      q: "2000-yil 1-yanvar sanasi qaysi hafta kuniga to'g'ri kelganini aniqlang.",
      js: `let days = ['yakshanba', 'dushanba', 'seshanba', 'chorshanba', 'payshanba', 'juma', 'shanba'];
let date = new Date(2000, 0, 1);
console.log(days[date.getDay()]);   // 'shanba'`
    }]
  });

  T(319, "timestamp-format", "Timestamp formati (getTime)", {
    theory: `<p><b>Timestamp</b> — 1970-yil 1-yanvardan beri o'tgan <b>millisekundlar</b> soni. <code>date.getTime()</code> yoki <code>Date.now()</code> bilan olinadi. Sanalar farqini hisoblash uchun qulay.</p>`,
    examples: [{
      title: "getTime",
      js: `let now = new Date();
console.log(now.getTime());       // joriy timestamp
console.log(Date.now());          // xuddi shu
let date = new Date(2015, 11, 4, 23, 59, 59);
console.log(date.getTime());`
    }],
    tasks: [
      { q: "2025-yil 1-yanvarga mos timestamp'ni chiqaring.", js: `console.log(new Date(2025, 0, 1).getTime());` },
      { q: "1988-yil 1-mart va 2000-yil 10-yanvar orasida necha kun o'tganini toping.", js: `let d1 = new Date(1988, 2, 1);
let d2 = new Date(2000, 0, 10);
let diff = d2.getTime() - d1.getTime();      // millisekundlar
console.log(Math.round(diff / (1000 * 60 * 60 * 24)));   // kunlar` },
      { q: "Tug'ilgan kuningizdan hozirgacha necha oy o'tganini (taxminan) toping.", js: `let birth = new Date(2000, 4, 15);
let diff = Date.now() - birth.getTime();
console.log(Math.floor(diff / (1000 * 60 * 60 * 24 * 30.44)));` }
    ]
  });

  T(320, "timestamp-difference", "Timestamp'lar farqi", {
    theory: `<p>Ikki timestamp ayirmasini kerakli birlikka o'tkazish: soniya — <code>/1000</code>, daqiqa — <code>/(1000*60)</code>, soat — <code>/(1000*60*60)</code>, kun — <code>/(1000*60*60*24)</code>.</p>`,
    examples: [{
      title: "Yangi yilgacha",
      js: `let now = new Date();
let ny = new Date(now.getFullYear() + 1, 0, 1);
let diff = ny.getTime() - now.getTime();
console.log(Math.floor(diff / (1000 * 60 * 60 * 24)) + ' kun qoldi');`
    }],
    tasks: [{
      q: "Kun boshidan hozirgacha necha daqiqa o'tganini toping.",
      js: `let now = new Date();
let start = new Date(now.getFullYear(), now.getMonth(), now.getDate());   // bugun 00:00
console.log(Math.floor((now - start) / (1000 * 60)));`
    }]
  });

  T(321, "objects-difference", "Sana obyektlari farqi", {
    theory: `<p>Date obyektlarini to'g'ridan-to'g'ri ayirish mumkin: <code>date2 - date1</code> — JavaScript ularni avtomatik timestamp'ga aylantiradi.</p>`,
    examples: [{
      title: "Obyektlarni ayirish",
      js: `let d1 = new Date(2025, 0, 1);
let d2 = new Date(2025, 0, 11);
console.log((d2 - d1) / (1000 * 60 * 60 * 24));   // 10`
    }],
    tasks: [{
      q: "Joriy yil boshidan bugungacha necha kun o'tganini toping.",
      js: `let now = new Date();
let start = new Date(now.getFullYear(), 0, 1);
console.log(Math.floor((now - start) / (1000 * 60 * 60 * 24)));`
    }]
  });

  T(322, "auto-adjustment", "Sanalarni avtomatik to'g'rilash", {
    theory: `<p>Mavjud bo'lmagan sana berilsa, Date uni <b>avtomatik to'g'rilaydi</b>: 32-yanvar → 1-fevral, 0-kun → oldingi oyning oxirgi kuni. Bu sanalarni qo'shish/ayirishda juda qulay.</p>`,
    examples: [{
      title: "Toshib ketish",
      js: `let date = new Date(2025, 0, 32);       // 32-yanvar
console.log(date.getMonth(), date.getDate());   // 1 1 — 1-fevral
let d = new Date(2025, 0, 25);
d.setDate(d.getDate() + 10);            // 10 kun qo'shamiz
console.log(d.getMonth() + 1, d.getDate());     // 2 4`
    }],
    tasks: [{
      q: "Bugungi sanaga 100 kun qo'shib, natijani <code>kun.oy.yil</code> ko'rinishida chiqaring.",
      js: `let d = new Date();
d.setDate(d.getDate() + 100);
console.log(d.getDate() + '.' + (d.getMonth() + 1) + '.' + d.getFullYear());`
    }]
  });

  T(323, "month-last-day", "Oyning oxirgi kunini topish", {
    theory: `<p>Usul: keyingi oyning <b>0-kuni</b> — bu joriy oyning oxirgi kuni: <code>new Date(yil, oy + 1, 0).getDate()</code>.</p>`,
    examples: [{
      title: "Fevral necha kun?",
      js: `console.log(new Date(2024, 2, 0).getDate());   // 29 — 2024 kabisa
console.log(new Date(2025, 2, 0).getDate());   // 28`
    }],
    tasks: [{
      q: "Joriy oyda necha kun borligini aniqlang.",
      js: `let now = new Date();
console.log(new Date(now.getFullYear(), now.getMonth() + 1, 0).getDate());`
    }]
  });

  T(324, "leap-year", "Kabisa yilini aniqlash", {
    theory: `<p>Avtomatik to'g'rilashdan foydalanib: fevralda 29-kun mavjud bo'lsa — yil kabisa. <code>new Date(yil, 1, 29).getDate() === 29</code>.</p>`,
    examples: [{
      title: "Date orqali tekshirish",
      js: `function isLeap(year) {
  return new Date(year, 1, 29).getDate() === 29;
}
console.log(isLeap(2024), isLeap(2025), isLeap(2000), isLeap(1900));`
    }],
    tasks: [{
      q: "2000 dan 2030 gacha bo'lgan kabisa yillarini chiqaring.",
      js: `function isLeap(year) {
  return new Date(year, 1, 29).getDate() === 29;
}
for (let y = 2000; y <= 2030; y++) {
  if (isLeap(y)) console.log(y);
}`
    }]
  });

  T(325, "correctness", "Sana to'g'riligini tekshirish", {
    theory: `<p>Sana to'g'ri ekanini tekshirish: Date obyekti yaratib, uning qismlari berilgan qiymatlar bilan <b>mos kelishini</b> solishtiramiz. Mos kelmasa — Date uni to'g'rilagan, ya'ni sana noto'g'ri edi.</p>`,
    examples: [{
      title: "checkDate",
      js: `function checkDate(year, month, day) {
  let d = new Date(year, month - 1, day);
  return d.getFullYear() === year && d.getMonth() === month - 1 && d.getDate() === day;
}
console.log(checkDate(2025, 2, 29));   // false
console.log(checkDate(2024, 2, 29));   // true`
    }],
    tasks: [{
      q: "<code>'31.04.2025'</code> satridagi sana to'g'rimi?",
      js: `let [day, month, year] = '31.04.2025'.split('.').map(Number);
let d = new Date(year, month - 1, day);
let ok = d.getDate() === day && d.getMonth() === month - 1;
console.log(ok);   // false — aprelda 30 kun`
    }]
  });

  T(326, "moments/day-current-year", "Joriy yilning kuni", {
    theory: `<p>Joriy yilning kerakli sanasini yaratish: yilni <code>new Date().getFullYear()</code> dan olib, oy va kunni o'zimiz beramiz.</p>`,
    examples: [{
      title: "Shu yilning 1-sentabri",
      js: `let year = new Date().getFullYear();
let date = new Date(year, 8, 1);    // 8 — sentabr
console.log(date.getDay());         // qaysi hafta kuni`
    }],
    tasks: [{
      q: "Shu yilning 31-dekabri haftaning qaysi kuni ekanini aniqlang.",
      js: `let days = ['yakshanba', 'dushanba', 'seshanba', 'chorshanba', 'payshanba', 'juma', 'shanba'];
let date = new Date(new Date().getFullYear(), 11, 31);
console.log(days[date.getDay()]);`
    }]
  });

  T(327, "moments/day-current-month", "Keyingi yoki oldingi oyning kuni", {
    theory: `<p>Oyni <code>getMonth() + 1</code> yoki <code>- 1</code> qilib beramiz — yil chegarasidan o'tsa ham Date o'zi to'g'rilaydi.</p>`,
    examples: [{
      title: "Keyingi oyning 1-kuni",
      js: `let now = new Date();
let next = new Date(now.getFullYear(), now.getMonth() + 1, 1);
console.log(next.getFullYear(), next.getMonth() + 1, next.getDate());`
    }],
    tasks: [{
      q: "O'tgan oyning oxirgi kuni haftaning qaysi kuni bo'lganini aniqlang.",
      js: `let now = new Date();
let date = new Date(now.getFullYear(), now.getMonth(), 0);   // shu oyning 0-kuni
console.log(date.getDate(), date.getDay());`
    }]
  });

  T(328, "moments/day-sibling-year", "Keyingi yoki oldingi yilning kuni", {
    theory: `<p>Xuddi shunday, yilga <code>± 1</code> qo'shib qo'shni yillarning sanalarini olamiz.</p>`,
    examples: [{
      title: "Keyingi yilning bugungi kuni",
      js: `let now = new Date();
let date = new Date(now.getFullYear() + 1, now.getMonth(), now.getDate());
console.log(date.getDay());   // keyingi yil shu kun — hafta kuni`
    }],
    tasks: [{
      q: "Keyingi Yangi yil (1-yanvar) haftaning qaysi kuniga to'g'ri kelishini aniqlang.",
      js: `let days = ['yakshanba', 'dushanba', 'seshanba', 'chorshanba', 'payshanba', 'juma', 'shanba'];
let date = new Date(new Date().getFullYear() + 1, 0, 1);
console.log(days[date.getDay()]);`
    }]
  });

  T(329, "moments/difference-points", "Momentlar farqi", {
    theory: `<p>Ikki moment orasidagi farq: kerakli momentlarni yaratib, ayiramiz va birlikka o'tkazamiz.</p>`,
    examples: [{
      title: "Yoz boshigacha",
      js: `let now = new Date();
let summer = new Date(now.getFullYear(), 5, 1);
if (summer < now) summer.setFullYear(summer.getFullYear() + 1);
console.log(Math.ceil((summer - now) / 86400000) + ' kun');   // 86400000 ms = 1 kun`
    }],
    tasks: [{
      q: "Keyingi tug'ilgan kuningizgacha (masalan, 15-may) necha kun qolganini toping.",
      js: `let now = new Date();
let bd = new Date(now.getFullYear(), 4, 15);
if (bd < now) bd.setFullYear(bd.getFullYear() + 1);
console.log(Math.ceil((bd - now) / (1000 * 60 * 60 * 24)));`
    }]
  });

  T(330, "moments/points-day", "Kun ichidagi moment", {
    theory: `<p>Bugungi kunning aniq vaqtini yaratish: joriy yil/oy/kun + kerakli soat va daqiqa.</p>`,
    examples: [{
      title: "Bugun 18:00",
      js: `let now = new Date();
let evening = new Date(now.getFullYear(), now.getMonth(), now.getDate(), 18, 0);
let diff = evening - now;
console.log(Math.round(diff / 60000) + ' daqiqa (manfiy bo\\'lsa — o\\'tib ketgan)');`
    }],
    tasks: [{
      q: "Bugun soat 12:00 gacha qancha vaqt qolganini (yoki o'tganini) daqiqada toping.",
      js: `let now = new Date();
let noon = new Date(now.getFullYear(), now.getMonth(), now.getDate(), 12);
console.log(Math.round((noon - now) / 60000));`
    }]
  });

  T(331, "moments/day-beginning", "Kun boshi", {
    theory: `<p>Kun boshi — soat 00:00:00. Uni soat parametrini bermasdan yaratamiz: <code>new Date(y, m, d)</code>.</p>`,
    examples: [{
      title: "Bugun 00:00",
      js: `let now = new Date();
let start = new Date(now.getFullYear(), now.getMonth(), now.getDate());
console.log(start.getHours(), start.getMinutes());   // 0 0
console.log(Math.floor((now - start) / 1000) + ' soniya o\\'tdi');`
    }],
    tasks: [{
      q: "Kun boshidan necha soat o'tganini (kasr bilan, 2 xonagacha) toping.",
      js: `let now = new Date();
let start = new Date(now.getFullYear(), now.getMonth(), now.getDate());
console.log(((now - start) / 3600000).toFixed(2));`
    }]
  });

  T(332, "moments/day-end", "Kun oxiri", {
    theory: `<p>Kun oxiri — keyingi kun boshi (yoki 23:59:59). Keyingi kun: <code>getDate() + 1</code>.</p>`,
    examples: [{
      title: "Yarim tungacha",
      js: `let now = new Date();
let end = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1);
console.log(Math.floor((end - now) / 60000) + ' daqiqa qoldi');`
    }],
    tasks: [{
      q: "Kun tugashiga necha soat va daqiqa qolganini chiqaring.",
      js: `let now = new Date();
let end = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1);
let min = Math.floor((end - now) / 60000);
console.log(Math.floor(min / 60) + ' soat ' + (min % 60) + ' daqiqa');`
    }]
  });

  T(333, "moments/loop-check", "Momentlarni siklda tekshirish", {
    theory: `<p>Bir nechta yil/oy bo'yicha sikl yurgizib, har birida sanani tekshirish mumkin. Masalan, qaysi yillarda 1-yanvar yakshanbaga to'g'ri kelgan.</p>`,
    examples: [{
      title: "1-yanvar yakshanba bo'lgan yillar",
      js: `for (let y = 2000; y <= 2030; y++) {
  if (new Date(y, 0, 1).getDay() === 0) {
    console.log(y);
  }
}`
    }],
    tasks: [{
      q: "Joriy yilning qaysi oylarida 13-sana jumaga to'g'ri kelishini aniqlang.",
      js: `let year = new Date().getFullYear();
for (let m = 0; m < 12; m++) {
  if (new Date(year, m, 13).getDay() === 5) {
    console.log(m + 1);    // oy raqami
  }
}`
    }]
  });

  T(334, "moments/practucum", "Amaliyot: momentlarni olish", {
    theory: `<p>Momentlar bilan amaliy masalalar.</p>`,
    examples: [{
      title: "Oyning birinchi dushanbasi",
      js: `let now = new Date();
let d = new Date(now.getFullYear(), now.getMonth(), 1);
while (d.getDay() !== 1) {
  d.setDate(d.getDate() + 1);
}
console.log(d.getDate());`
    }],
    tasks: [
      { q: "Joriy oydagi dam olish kunlari (shanba va yakshanba) sonini toping.", js: `let now = new Date();
let y = now.getFullYear(), m = now.getMonth();
let last = new Date(y, m + 1, 0).getDate();
let count = 0;
for (let day = 1; day <= last; day++) {
  let wd = new Date(y, m, day).getDay();
  if (wd === 0 || wd === 6) count++;
}
console.log(count);` },
      { q: "Keyingi juma necha kundan keyin ekanini toping (bugun juma bo'lsa — 7).", js: `let day = new Date().getDay();
let left = (5 - day + 7) % 7 || 7;
console.log(left);` }
    ]
  });

  T(335, "string-comparison", "Satr ko'rinishida taqqoslash", {
    theory: `<p><code>'YYYY-MM-DD'</code> formatidagi sanalarni oddiy satr sifatida taqqoslash mumkin — belgi bo'yicha taqqoslash xronologik tartibga mos keladi (oy va kun ikki xonali bo'lishi shart).</p>`,
    examples: [{
      title: "Satrlarni taqqoslash",
      js: `let d1 = '2025-03-15';
let d2 = '2025-11-02';
console.log(d1 < d2);   // true — d1 oldinroq`
    }],
    tasks: [{
      q: "Ikki sanadan qaysi biri keyinroq ekanini aniqlang.",
      js: `let d1 = '2024-12-31';
let d2 = '2025-01-01';
console.log(d1 > d2 ? d1 : d2);   // '2025-01-01'`
    }]
  });

  T(336, "comparison-without-year", "Yilsiz sanani taqqoslash", {
    theory: `<p>Faqat oy va kunni taqqoslash (masalan, tug'ilgan kun o'tganmi): <code>'MM-DD'</code> satrlarini taqqoslaymiz.</p>`,
    examples: [{
      title: "Tug'ilgan kun o'tdimi?",
      js: `let now = new Date();
let pad = n => String(n).padStart(2, '0');
let today = pad(now.getMonth() + 1) + '-' + pad(now.getDate());
let birthday = '05-15';
console.log(today >= birthday ? "bu yil o'tdi" : 'hali oldinda');`
    }],
    tasks: [{
      q: "Bugun yozmi (01-iyun dan 31-avgustgacha) — yilsiz taqqoslash bilan aniqlang.",
      js: `let now = new Date();
let pad = n => String(n).padStart(2, '0');
let md = pad(now.getMonth() + 1) + '-' + pad(now.getDate());
console.log(md >= '06-01' && md <= '08-31');`
    }]
  });

  T(337, "interval-hitting", "Sana oraliqqa tushishi", {
    theory: `<p>Sana oraliqda ekanini tekshirish: <code>start &lt;= date &amp;&amp; date &lt;= end</code> — satrlar yoki Date obyektlari bilan.</p>`,
    examples: [{
      title: "Oraliq",
      js: `let start = new Date(2025, 0, 1);
let end = new Date(2025, 11, 31);
let date = new Date(2025, 6, 15);
console.log(date >= start && date <= end);   // true`
    }],
    tasks: [{
      q: "Sana qaysi faslga tushishini aniqlang (masalan <code>'2025-04-10'</code> → bahor).",
      js: `let date = '2025-04-10';
let m = Number(date.split('-')[1]);
if (m === 12 || m <= 2) console.log('qish');
else if (m <= 5) console.log('bahor');
else if (m <= 8) console.log('yoz');
else console.log('kuz');`
    }]
  });

  T(338, "objects-comparing", "Date obyektlarini taqqoslash", {
    theory: `<p>Date obyektlarini <code>&lt;</code>, <code>&gt;</code> bilan taqqoslash mumkin. Lekin <code>==</code>/<code>===</code> <b>obyektlarni</b> (havolalarni) taqqoslaydi — teng sanalar uchun <code>getTime()</code> ni solishtirish kerak.</p>`,
    examples: [{
      title: "Tenglik",
      js: `let d1 = new Date(2025, 0, 1);
let d2 = new Date(2025, 0, 1);
console.log(d1 == d2);                    // false — har xil obyekt
console.log(d1.getTime() === d2.getTime()); // true
console.log(d1 < new Date());             // true`
    }],
    tasks: [{
      q: "Ikki sana bir xil kunmi (vaqtidan qat'i nazar) — tekshiring.",
      js: `let d1 = new Date(2025, 4, 10, 9, 30);
let d2 = new Date(2025, 4, 10, 18, 0);
let same = d1.getFullYear() === d2.getFullYear() &&
           d1.getMonth() === d2.getMonth() &&
           d1.getDate() === d2.getDate();
console.log(same);   // true`
    }]
  });
})();
