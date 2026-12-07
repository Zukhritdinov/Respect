"""110-mavzu: O'z hodisalaringiz.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 110,
    "group": "Hodisalar",
    "title": "O'z hodisalaringiz",
    "emoji": "📣",
    "description": "Event va CustomEvent, dispatchEvent, detail, bubbles va cancelable — qismlarni bir-biriga bog'lamasdan ulash."
}

LESSONS = [
    {
        "id": "110.1",
        "title": 'CustomEvent',
        "body": [
            ('p', 'Savatcha o\'zgarganda sarlavhadagi son ham, narx ham yangilanishi kerak. Savatcha ularning hammasini **bilishi shart emas** — u shunchaki "savat o\'zgardi" deb e\'lon qiladi, kimga kerak bo\'lsa, tinglaydi.'),
            ('life', "Maktab qo'ng'irog'i: u qaysi sinfda nima dars ekanini bilmaydi. Shunchaki chalinadi, har kim o'zi nima qilishni biladi."),
            ("code", {
                "files": {'index.html': '''<b id="soni">0</b>
<div id="savat"></div>'''},
                "code": '''const savat = document.querySelector("#savat");
let soni = 0;

function qosh(nom) {
  soni++;
  savat.dispatchEvent(new CustomEvent("savat:ozgardi", {
    bubbles: true,
    detail: { nom, soni },
  }));
}

document.addEventListener("savat:ozgardi", (e) => {
  document.querySelector("#soni").textContent = e.detail.soni;
});
document.addEventListener("savat:ozgardi", (e) => console.log("jurnal:", e.detail.nom));

qosh("Non");
qosh("Sut");
console.log(document.querySelector("#soni").textContent);''',
                "out": '''jurnal: Non
jurnal: Sut
2''',
                "lines": [(6, "`dispatchEvent` — hodisani chiqarish. Nomga `savat:` kabi old qo'shimcha qo'ying, standart nomlar bilan chalkashmasin."), (7, "`bubbles: true` bo'lmasa, hodisa hujjatgacha ko'tarilmasdi."), (8, "`detail` — o'z ma'lumotimiz. Faqat `CustomEvent` da bor."), (12, "Savatcha sarlavha borligini bilmaydi. Yangi tinglovchi qo'shish uchun `qosh` o'zgarmaydi.")],
            }),
            ('h', "Bekor qilsa bo'ladigan hodisa"),
            ("code", {
                "files": {'index.html': '''<div id="a">A</div>
<div id="b">B</div>'''},
                "code": '''function yashir(el) {
  const h = new CustomEvent("yashirish", { cancelable: true });
  if (el.dispatchEvent(h)) {
    el.hidden = true;
  }
  return el.hidden;
}

const a = document.querySelector("#a");
const b = document.querySelector("#b");
b.addEventListener("yashirish", (e) => {
  console.log("saqlanmagan matn bor!");
  e.preventDefault();
});
console.log(yashir(a), yashir(b));''',
                "out": '''saqlanmagan matn bor!
true false''',
                "lines": [(3, '`dispatchEvent` `false` qaytarsa — kimdir `preventDefault` chaqirgan: "yo\'q, yashirma".'), (13, "Standart harakatimizni tashqaridan to'xtatish imkoni berdik.")],
            }),
            ('h', 'Sinxronlik va EventTarget'),
            ("code", {
                "files": {'index.html': ''''''},
                "code": '''class Xona extends EventTarget {
  #odamlar = new Set();

  kir(ism) {
    this.#odamlar.add(ism);
    this.dispatchEvent(new CustomEvent("kirdi", { detail: ism }));
  }
}

const xona = new Xona();
xona.addEventListener("kirdi", (e) => console.log("salom,", e.detail));
console.log("1");
xona.kir("Ali");
console.log("2");''',
                "out": '''1
salom, Ali
2''',
                "lines": [(1, "`EventTarget` dan meros olib, **istalgan obyektni** hodisa chiqaradigan qilsa bo'ladi — DOM kerak emas."), (6, 'Hodisa **sinxron**: ishlovchilar shu qatorda, darrov bajariladi — "salom" 1 va 2 orasida chiqdi.')],
            }),
            ('summary', ['`new CustomEvent(nom, {detail, bubbles, cancelable})` + `dispatchEvent`.', "Qismlar bir-birini bilmasdan bog'lanadi.", '`dispatchEvent` `false` — bekor qilingan.', 'Hodisa sinxron; `EventTarget` dan meros olish mumkin.']),
        ],
        "exercises": [('Hodisani chiqaruvchi metod?', ['dispatchEvent', 'dispatchEvent()']), ("O'z ma'lumotimizni qo'yadigan maydon?", ['detail']), ("Yuqoriga ko'tarilishi uchun sozlama: `{____: true}`", ['bubbles'])],
        "quiz": [('`detail` qaysi klassda?', ['CustomEvent', 'Event', 'MouseEvent', 'Hammasida'], "O'z ma'lumotimiz."), ('`bubbles` yozilmasa?', ["Ko'tarilmaydi", "Ko'tariladi", 'Xato', 'Bekor'], 'Standart false.'), ('`dispatchEvent` false qaytardi?', ['Bekor qilingan', 'Xato', "Tinglovchi yo'q", 'Ikki marta'], 'preventDefault.'), ("O'z hodisasi qachon ishlaydi?", ['Darrov, sinxron', 'Keyinroq', 'Mikrovazifada', 'Sahifa yuklangach'], 'Shu qatorda.'), ("Hodisa nomiga old qo'shimcha nega?", ['Standart nomlar bilan chalkashmasin', 'Majburiy', 'Tezlik', 'Xavfsizlik'], 'savat:...'), ("DOM'siz hodisa chiqarish?", ['EventTarget dan meros', 'Mumkin emas', 'alert', 'window kerak'], 'Klass.')],
    },
]

HOMEWORK = ["1) Tab komponenti: tab almashganda `tab:ozgardi` hodisasi (detail'da nomi). Uni ikki joyda tinglang.", "2) Oddiy do'kon (store) klassi (`EventTarget`): `set(kalit, qiymat)` da hodisa; ikki element avtomatik yangilansin.", "3) `yopish` hodisasini bekor qilsa bo'ladigan modal oyna: saqlanmagan matn bo'lsa, so'rasin."]

EXTRA = [('CustomEvent nima uchun?', ["Qismlarni bog'lamasdan ulash", 'Animatsiya', 'Tarmoq', 'Saqlash'], "E'lon."), ("Ma'lumot uzatish?", ['detail', 'data', 'value', 'args'], 'Obyekt.'), ('Bekor qilinadigan qilish?', ['cancelable: true', 'bubbles: true', 'once', 'passive'], 'preventDefault.'), ("`isTrusted` o'z hodisasida?", ['false', 'true', 'null', 'undefined'], 'Kod chiqardi.'), ('Tinglovchilar soni?', ['Istagancha', 'Bitta', 'Ikkita', '0'], 'addEventListener.')]
