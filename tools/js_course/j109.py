"""109-mavzu: Standart harakatlar.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 109,
    "group": "Hodisalar",
    "title": "Standart harakatlar",
    "emoji": "✋",
    "description": "Brauzerning o'z harakatlari, preventDefault, defaultPrevented, passive ishlovchilar."
}

LESSONS = [
    {
        "id": "109.1",
        "title": 'preventDefault',
        "body": [
            ('p', "Havola bosilsa — sahifa o'tadi, forma yuborilsa — sahifa yangilanadi, o'ng tugma — menyu. Bular brauzerning **standart harakatlari**. Ularni bekor qilib, o'zimiznikini qilishimiz mumkin."),
            ('life', 'Avtomat eshik: yaqinlashsangiz, o\'zi ochiladi. Qorovul tugmani bosib, "hozircha ochilma" deyishi mumkin.'),
            ("code", {
                "files": {'index.html': '''<a href="/boshqa">Havola</a>
<form>
  <input name="ism" value="Ali">
  <button>Yubor</button>
</form>'''},
                "code": '''const havola = document.querySelector("a");
const forma = document.querySelector("form");

havola.addEventListener("click", (e) => {
  e.preventDefault();
  console.log("o'tmadik:", e.defaultPrevented);
});

forma.addEventListener("submit", (e) => {
  e.preventDefault();
  console.log("yuborilmadi, ism:", forma.elements.ism.value);
});

havola.click();
forma.requestSubmit();''',
                "out": '''o'tmadik: true
yuborilmadi, ism: Ali''',
                "lines": [(5, "Standart harakat bekor: sahifa boshqa manzilga o'tmadi."), (10, "Forma sahifani yangilamaydi — ma'lumotni o'zimiz JS bilan yuboramiz (121-mavzu)."), (15, '`requestSubmit()` foydalanuvchi bosgandek ishlaydi: `submit` hodisasi chiqadi.')],
            }),
            ('h', "defaultPrevented — muloyim to'xtatish"),
            ('p', "Ichki element hodisani **o'zi hal qilgan** bo'lsa, tashqisi buni `defaultPrevented` dan bilib oladi. `stopPropagation` kerak emas:"),
            ("code", {
                "files": {'index.html': '''<div id="kart">Karta</div>
<div id="boshqa">Boshqa joy</div>'''},
                "code": '''document.querySelector("#kart").addEventListener("contextmenu", (e) => {
  e.preventDefault();
  console.log("kartaning o'z menyusi");
});

document.addEventListener("contextmenu", (e) => {
  if (e.defaultPrevented) return;
  e.preventDefault();
  console.log("umumiy menyu");
});

for (const id of ["kart", "boshqa"]) {
  const h = new MouseEvent("contextmenu", { bubbles: true, cancelable: true });
  document.getElementById(id).dispatchEvent(h);
}''',
                "out": '''kartaning o'z menyusi
umumiy menyu''',
                "lines": [(7, "Kimdir allaqachon hal qilgan — aralashmaymiz. Hodisa esa hujjatgacha bemalol ko'tarildi."), (13, "Hodisani o'zimiz yasaymiz. `cancelable: true` bo'lmasa, `preventDefault` ta'sir qilmaydi.")],
            }),
            ('h', 'passive — "bekor qilmayman" va\'dasi'),
            ("code", {
                "files": {'index.html': '''<div>aylantiring</div>'''},
                "code": '''const quti = document.querySelector("div");

quti.addEventListener("wheel", (e) => {
  e.preventDefault();
  console.log("bekor bo'ldimi:", e.defaultPrevented);
}, { passive: true });

quti.dispatchEvent(new WheelEvent("wheel", { cancelable: true }));''',
                "out": '''bekor bo'ldimi: false''',
                "lines": [(6, '`passive: true` — "`preventDefault` chaqirmayman". Brauzer ishlovchini kutmay, aylantirishni **silliq** davom ettiradi.'), (5, "Va'da buzilsa ham bekor bo'lmaydi: `false`.")],
            }),
            ('table', [['Hodisa', 'Standart harakat'], ['`click` (havola)', "Manzilga o'tish"], ['`submit`', 'Formani yuborish'], ['`keydown` (maydonda)', 'Belgi yozilishi'], ['`contextmenu`', 'Menyu ochilishi'], ['`mousedown`', 'Matnni belgilash, fokus'], ['`wheel`, `touchmove`', 'Aylantirish']]),
            ('warn', "Standart harakatni sababsiz buzmang. O'ng tugma menyusini yopish yoki `<div>` ni tugma qilish — klaviatura va ekran o'quvchi foydalanuvchilar uchun to'siq. Havola — `<a>`, harakat — `<button>`."),
            ('summary', ['`preventDefault()` — brauzer harakatini bekor qilish.', "`defaultPrevented` — kimdir hal qildimi? `stopPropagation` o'rniga.", '`passive: true` — silliq aylantirish.', "Standart harakatni faqat zarur bo'lsa buzing."]),
        ],
        "exercises": [('Standart harakatni bekor qiluvchi metod?', ['preventDefault', 'preventDefault()']), ('Bekor qilinganini bildiruvchi xossa?', ['defaultPrevented', 'e.defaultPrevented']), ('Silliq aylantirish sozlamasi: `{____: true}`', ['passive'])],
        "quiz": [("Forma yuborilishini to'xtatish?", ['submit da preventDefault', "click ni o'chirish", 'form.stop()', 'return'], 'submit hodisasi.'), ('`cancelable: false` hodisada preventDefault?', ["Ta'sir qilmaydi", 'Ishlaydi', 'Xato', "To'xtatadi"], "Bekor bo'lmaydi."), ('`passive: true` da preventDefault?', ["E'tiborsiz", 'Ishlaydi', 'Xato beradi', 'Ikki marta'], "Va'da."), ('`defaultPrevented` nimaga qulay?', ['Hodisa hal qilinganini bilish', 'Tezlik', 'Xato ushlash', 'Animatsiya'], 'Muloyim.'), ("Harakat uchun to'g'ri element?", ['button', 'div', 'span', 'a href=#'], 'Klaviatura.'), ('`requestSubmit()`?', ['submit hodisasi bilan yuboradi', 'Hodisasiz yuboradi', 'Tozalaydi', 'Tekshirmaydi'], 'Foydalanuvchidek.')],
    },
]

HOMEWORK = ['1) Tashqi havolalarda "Saytdan chiqyapsiz, davom etasizmi?" deb so\'rang (delegatsiya bilan).', "2) O'zingizning kontekst menyungiz: o'ng tugma bosilgan joyda, boshqa joy bosilsa yopilsin.", '3) Faqat raqam qabul qiladigan maydon (`beforeinput` hodisasi).']

EXTRA = [('Havolaning standart harakati?', ["O'tish", 'Rang', 'Yopish', 'Nusxa'], 'href.'), ("preventDefault ko'tarilishni to'xtatadimi?", ["Yo'q", 'Ha', 'Faqat click', 'Faqat submit'], 'Alohida narsalar.'), ('`wheel` uchun tavsiya?', ['passive: true', 'once: true', 'capture: true', 'onclick'], 'Silliq.'), ("O'ng tugma hodisasi?", ['contextmenu', 'rightclick', 'menu', 'click2'], 'Menyu.'), ('Ichki hal qildi, tashqi nima qiladi?', ['defaultPrevented ni tekshiradi', 'stopPropagation', 'remove', 'Hech narsa'], 'Kelishuv.')]
