"""106-mavzu: Brauzer hodisalariga kirish.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 106,
    "group": "Hodisalar",
    "title": "Brauzer hodisalariga kirish",
    "emoji": "🖱️",
    "description": "Hodisa nima, ishlovchilarni biriktirish yo'llari, addEventListener, hodisa obyekti va this."
}

LESSONS = [
    {
        "id": "106.1",
        "title": 'Hodisa va ishlovchi',
        "body": [
            ('p', "Sahifa jonli bo'lishi uchun u foydalanuvchining harakatiga **javob** berishi kerak. Tugma bosildi, matn yozildi, sahifa aylantirildi — bularning har biri **hodisa** (event). Hodisaga javob beradigan funksiya — **ishlovchi** (handler)."),
            ('life', "Eshik qo'ng'irog'i: qo'ng'iroq chalinishi — hodisa, eshikni ochishga borishingiz — ishlovchi. Siz qo'ng'iroqni kutib turmaysiz, ishingizni qilaverasiz."),
            ('table', [['Guruh', 'Hodisalar'], ['Sichqoncha', '`click`, `contextmenu`, `mouseover`, `mousemove`'], ['Klaviatura', '`keydown`, `keyup`'], ['Forma', '`submit`, `input`, `change`, `focus`'], ['Hujjat', '`DOMContentLoaded`, `load`, `scroll`']]),
            ('h', 'Uch xil biriktirish'),
            ("code", {
                "files": {'index.html': '''<button id="a">A</button>
<button id="b">B</button>'''},
                "code": '''const a = document.querySelector("#a");
const b = document.querySelector("#b");

a.onclick = () => console.log("a: birinchi");
a.onclick = () => console.log("a: ikkinchi");

b.addEventListener("click", () => console.log("b: birinchi"));
b.addEventListener("click", () => console.log("b: ikkinchi"));

a.click();
b.click();''',
                "out": '''a: ikkinchi
b: birinchi
b: ikkinchi''',
                "lines": [(4, 'Xossa orqali: elementning `onclick` iga funksiya beriladi.'), (5, "Xossa bitta — ikkinchisi birinchisini **o'chirib** yubordi."), (7, "`addEventListener` bilan bir hodisaga istagancha ishlovchi qo'shiladi. Odatda shuni ishlating."), (10, '`click()` — bosishni kod orqali taqlid qilish. Test uchun qulay.')],
            }),
            ('p', 'Uchinchi yo\'l — HTML ichida yozish: `<button onclick="salom()">`. Kichik sinov uchun yaraydi, lekin kod va belgilash aralashib ketadi, shuning uchun haqiqiy loyihada ishlatilmaydi.'),
            ('warn', 'Funksiyaning **o\'zini** bering, chaqiruvini emas: `addEventListener("click", salom)` — to\'g\'ri; `addEventListener("click", salom())` — funksiya darrov bajariladi va natijasi (`undefined`) beriladi.'),
            ('h', 'Hodisa obyekti'),
            ('p', "Brauzer ishlovchiga **hodisa obyektini** beradi: nima bo'ldi, qayerda, qaysi tugma bilan."),
            ("code", {
                "files": {'index.html': '''<button>Bos</button>'''},
                "code": '''const tugma = document.querySelector("button");

tugma.addEventListener("click", function (hodisa) {
  console.log(hodisa.type, hodisa.currentTarget === tugma, this === tugma);
  console.log(hodisa.isTrusted);
});
tugma.addEventListener("click", (hodisa) => console.log("strelka:", this === undefined || this === window));

tugma.click();''',
                "out": '''click true true
false
strelka: true''',
                "lines": [(3, 'Parametr nomi ixtiyoriy: `e`, `event`, `hodisa`.'), (4, "`type` — hodisa turi, `currentTarget` — ishlovchi turgan element. Oddiy funksiyada `this` ham o'sha element."), (5, '`isTrusted` — haqiqiy foydalanuvchi harakatimi? Kod bilan bosilgani uchun `false`.'), (7, "Strelkali funksiyaning o'z `this` i yo'q — `currentTarget` ni ishlating.")],
            }),
            ('h', 'Olib tashlash va sozlamalar'),
            ("code", {
                "files": {'index.html': '''<button>Bos</button>'''},
                "code": '''const t = document.querySelector("button");
let soni = 0;

function sanash() {
  soni++;
}
t.addEventListener("click", sanash);
t.click();
t.removeEventListener("click", sanash);
t.click();
console.log("sanash:", soni);

t.addEventListener("click", () => console.log("faqat bir marta"), { once: true });
t.click();
t.click();

const boshqaruv = new AbortController();
t.addEventListener("click", () => console.log("signal bilan"), { signal: boshqaruv.signal });
t.click();
boshqaruv.abort();
t.click();''',
                "out": '''sanash: 1
faqat bir marta
signal bilan''',
                "lines": [(9, "O'chirish uchun **aynan o'sha** funksiya beriladi. Nomsiz funksiyani o'chirib bo'lmaydi."), (13, "`once: true` — bir marta ishlab, o'zi o'chadi."), (17, "`AbortController` bilan bir nechta ishlovchini **birdan** o'chirish mumkin — nomsiz bo'lsa ham."), (20, "Shu signalga bog'langan hamma ishlovchilar o'chdi.")],
            }),
            ('summary', ["Hodisa — nima bo'lgani, ishlovchi — javob beruvchi funksiya.", "`addEventListener(tur, funksiya)` — ko'p ishlovchi; `onclick` — faqat bitta.", 'Hodisa obyekti: `type`, `currentTarget`, `isTrusted`.', '`removeEventListener`, `{once: true}`, `{signal}`.']),
        ],
        "exercises": [("Ishlovchi qo'shuvchi metod nomi?", ['addEventListener', 'addEventListener()']), ("Ishlovchi bir marta ishlab o'chishi uchun parametr: `{____: true}`", ['once']), ('Ishlovchi turgan elementni beruvchi hodisa xossasi?', ['currentTarget', 'event.currentTarget'])],
        "quiz": [('`el.onclick` ga ikki marta funksiya berilsa?', ['Faqat oxirgisi qoladi', 'Ikkalasi ishlaydi', 'Xato', 'Birinchisi qoladi'], 'Xossa bitta.'), ('`addEventListener("click", f())` xatosi?', ['f darrov bajariladi', 'Hech narsa', 'Ikki marta ishlaydi', 'SyntaxError'], 'Qavssiz bering.'), ("Nomsiz funksiyani o'chirish?", ['signal bilan', 'removeEventListener bilan', 'onclick = null', 'Mumkin emas'], 'AbortController.'), ('Kod bilan `el.click()` qilinsa `isTrusted`?', ['false', 'true', 'undefined', 'null'], 'Foydalanuvchi emas.'), ('Strelkali ishlovchida `this`?', ['Element emas', 'Element', 'hodisa', 'null doim'], 'currentTarget ishlating.'), ('HTML ichida `onclick="..."`?', ['Haqiqiy loyihada ishlatilmaydi', 'Eng yaxshisi', 'Majburiy', 'Ishlamaydi'], 'Aralashib ketadi.')],
    },
]

HOMEWORK = ['1) Tugma bosilganda matni "Yoqildi"/"O\'chirildi" deb almashsin va sahifa foni o\'zgarsin.', '2) Uch tugmali hisoblagich: +, −, 0 ga qaytarish. 0 dan pastga tushmasin.', '3) Bir marta bosilgach o\'chib qoladigan "Ro\'yxatdan o\'tish" tugmasi (`once`).']

EXTRA = [('Hodisaga misol?', ['click', 'div', 'function', 'style'], 'Bosish.'), ('Eng tavsiya etilgan usul?', ['addEventListener', 'onclick atributi', 'onclick xossasi', 'eval'], "Ko'p ishlovchi."), ('Ishlovchi nima?', ['Hodisaga javob beruvchi funksiya', "Hodisaning o'zi", 'Element', 'Atribut'], 'handler.'), ('`{once: true}`?', ['Bir marta ishlaydi', "Birinchi bo'lib", 'Doim', 'Kechikib'], "O'zi o'chadi."), ('`hodisa.type` (bosishda)?', ['click', 'button', 'mouse', 'event'], 'Turi.')]
