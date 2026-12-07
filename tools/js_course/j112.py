"""112-mavzu: Pointer hodisalari va sudrash.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 112,
    "group": "Hodisalar",
    "title": "Pointer hodisalari va sudrash",
    "emoji": "👆",
    "description": "Sichqoncha, barmoq va qalam uchun bitta API; setPointerCapture; sudrash (drag) qanday yasaladi; touch-action."
}

LESSONS = [
    {
        "id": "112.1",
        "title": 'Pointer va drag',
        "body": [
            ('p', "Telefonda sichqoncha yo'q — barmoq bor. Ikki xil kod yozmaslik uchun **pointer** hodisalari bor: `pointerdown`, `pointermove`, `pointerup`. Ular sichqoncha, barmoq va qalam uchun **bir xil** ishlaydi."),
            ('table', [['Pointer', "Sichqonchadagi o'xshashi"], ['`pointerdown`', '`mousedown`'], ['`pointermove`', '`mousemove`'], ['`pointerup`', '`mouseup`'], ['`pointercancel`', "yo'q: brauzer harakatni o'ziga oldi (masalan, sahifa aylana boshladi)"]]),
            ("code", {
                "files": {'index.html': '''<button>Teging</button>'''},
                "code": '''const t = document.querySelector("button");
t.addEventListener("pointerdown", (e) => {
  console.log(e.pointerType, e.pointerId, e.isPrimary, "bosim:", e.pressure);
});

for (const [tur, id, asosiy] of [["mouse", 1, true], ["touch", 2, true], ["touch", 3, false], ["pen", 4, true]]) {
  t.dispatchEvent(new PointerEvent("pointerdown", { pointerType: tur, pointerId: id, isPrimary: asosiy, pressure: 0.5 }));
}''',
                "out": '''mouse 1 true bosim: 0.5
touch 2 true bosim: 0.5
touch 3 false bosim: 0.5
pen 4 true bosim: 0.5''',
                "lines": [(3, "`pointerType` — nima bilan; `pointerId` — har barmoqning o'z raqami; `isPrimary` — asosiy barmoqmi; `pressure` — bosim kuchi."), (6, "Ikkinchi barmoq asosiy emas (`false`). Ko'p barmoqli harakat kerak bo'lmasa, faqat `isPrimary` ni hisobga oling.")],
            }),
            ('h', 'Sudrash — uch qadam'),
            ('steps', ["`pointerdown`: ushlagan nuqtani eslab qolamiz va ko'rsatkichni **egallaymiz** (`setPointerCapture`).", '`pointermove`: elementni siljitamiz.', '`pointerup`: tugatamiz.']),
            ("code", {
                "files": {'index.html': '''<style>
  #shar { position: absolute; left: 10px; top: 10px; width: 40px; height: 40px;
    border-radius: 50%; background: tomato; touch-action: none; }
</style>
<div id="shar"></div>'''},
                "code": '''const shar = document.querySelector("#shar");
let dx = 0, dy = 0, sudralyapti = false;

shar.addEventListener("pointerdown", (e) => {
  sudralyapti = true;
  dx = e.clientX - shar.offsetLeft;
  dy = e.clientY - shar.offsetTop;
  if (e.isTrusted) shar.setPointerCapture(e.pointerId);
});
shar.addEventListener("pointermove", (e) => {
  if (!sudralyapti) return;
  shar.style.left = e.clientX - dx + "px";
  shar.style.top = e.clientY - dy + "px";
});
for (const tur of ["pointerup", "pointercancel"]) {
  shar.addEventListener(tur, () => (sudralyapti = false));
}

function harakat(tur, x, y) {
  shar.dispatchEvent(new PointerEvent(tur, { clientX: x, clientY: y }));
}
harakat("pointerdown", 15, 15);
harakat("pointermove", 115, 65);
harakat("pointerup", 115, 65);
harakat("pointermove", 300, 300);
console.log(shar.style.left, shar.style.top);''',
                "out": '''110px 60px''',
                "lines": [(6, 'Sharning chap burchagidan ushlangan nuqtagacha masofa. Busiz shar birinchi harakatda "sakrab" ketardi.'), (8, "Egallash: barmoq shardan tashqariga chiqib ketsa ham hodisalar sharga kelaveradi. Taqlid qilingan hodisada haqiqiy ko'rsatkich yo'q, shuning uchun `isTrusted` tekshirildi."), (15, '`pointercancel` ni unutmang: telefonda qo\'ng\'iroq kelsa, `pointerup` bo\'lmaydi va shar "yopishib" qoladi.'), (25, "Qo'yib yuborilgandan keyingi harakat e'tiborga olinmadi.")],
            }),
            ('warn', "CSS'da `touch-action: none` yozmasangiz, telefonda barmoq harakatini brauzer **sahifani aylantirish** deb tushunadi va `pointercancel` yuboradi."),
            ('h', 'Qaysi savatga tashlandi? elementFromPoint'),
            ("code", {
                "files": {'index.html': '''<style>
  .savat { width: 100px; height: 50px; background: #cde; margin: 5px; }
  #shar { position: fixed; left: 0; top: 0; }
</style>
<div class="savat" id="a">A</div>
<div class="savat" id="b">B</div>
<div id="shar">o</div>'''},
                "code": '''const shar = document.querySelector("#shar");

function ostidagi(x, y) {
  shar.hidden = true;
  const el = document.elementFromPoint(x, y);
  shar.hidden = false;
  return el?.closest(".savat")?.id ?? "savat yo'q";
}

const r = document.querySelector("#b").getBoundingClientRect();
console.log(ostidagi(r.left + 5, r.top + 5));
console.log(ostidagi(r.left + 5, r.bottom + 200));
console.log(ostidagi(-10, -10));''',
                "out": '''b
savat yo'q
savat yo'q''',
                "lines": [(4, "Shar sichqoncha ostida turadi — uni bir zum yashiramiz, aks holda doim sharning o'zi topiladi."), (5, 'Shu koordinatadagi **eng yuqoridagi** element.'), (7, 'Oynadan tashqarida `null` — shuning uchun `?.`.')],
            }),
            ('summary', ['Pointer hodisalari — sichqoncha, barmoq, qalam uchun bitta kod.', 'Sudrash: down → move → up; siljishni eslab qoling.', '`setPointerCapture` va `touch-action: none`.', '`pointercancel` ni ham ishlang; ostidagini `elementFromPoint` topadi.']),
        ],
        "exercises": [("Ko'rsatkichni egallovchi metod?", ['setPointerCapture', 'setPointerCapture()']), ('Barmoq sahifani aylantirmasligi uchun CSS: `touch-action: ____`', ['none']), ("Brauzer harakatni o'ziga olganda chiqadigan hodisa?", ['pointercancel'])],
        "quiz": [('Pointer hodisalari afzalligi?', ['Hamma qurilmaga bitta kod', 'Tezroq', 'Faqat telefonda', 'CSS kerak emas'], 'Universal.'), ('`setPointerCapture` nega?', ['Tashqariga chiqsa ham hodisa keladi', 'Tezlik', 'Rang', 'Majburiy'], 'Egallash.'), ('dx/dy nega eslab qolinadi?', ['Element sakramasin', 'Tezlik uchun', 'Animatsiya', 'Majburiy'], 'Ushlagan nuqta.'), ('`elementFromPoint` dan oldin nega yashirdik?', ["Sharning o'zi topilardi", 'Chiroyli', 'Xato beradi', 'Tez'], 'Ustida turibdi.'), ('`isPrimary`?', ['Asosiy barmoqmi', 'Chap tugma', 'Birinchi element', 'Fokus'], "Ko'p barmoq."), ('`pointercancel` ishlanmasa?', ['Sudrash yopishib qolishi mumkin', 'Hech narsa', 'SyntaxError', 'Tezlashadi'], 'up kelmaydi.')],
    },
]

HOMEWORK = ["1) Slayder: yo'lak ustida tugmacha, faqat gorizontal siljisin, 0–100 qiymat chiqsin. Klaviatura o'qlari bilan ham.", "2) Kartalarni ikki ustun orasida sudrab ko'chirish (Kanban).", '3) Ikki barmoq bilan kattalashtirish (pinch): ikki `pointerId` orasidagi masofa.']

EXTRA = [('`pointerType` qiymatlari?', ['mouse, touch, pen', 'left, right', 'down, up', '1, 2, 3'], 'Qurilma.'), ('Sudrash qaysi hodisadan boshlanadi?', ['pointerdown', 'pointermove', 'click', 'focus'], 'Bosish.'), ('Telefonda aylantirish sudrashga xalaqit bersa?', ['touch-action: none', 'overflow: hidden', "preventDefault click'da", 'z-index'], 'CSS.'), ('Barmoqlarni ajratish?', ['pointerId', 'pointerType', 'button', 'detail'], 'Raqam.'), ('Element ostidagini topish?', ['elementFromPoint', 'closest', 'querySelector', 'contains'], 'Koordinata.')]
