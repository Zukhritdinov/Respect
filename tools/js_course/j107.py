"""107-mavzu: Ko'tarilish va tutib olish.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 107,
    "group": "Hodisalar",
    "title": "Ko'tarilish va tutib olish",
    "emoji": "🫧",
    "description": "Hodisa ichki elementdan tashqariga qanday ko'tariladi, target va currentTarget, stopPropagation, capturing bosqichi."
}

LESSONS = [
    {
        "id": "107.1",
        "title": "Hodisa yo'li",
        "body": [
            ('p', 'Tugma `<div>` ichida turibdi. Tugma bosilsa, `<div>` ham "bosilgan" hisoblanadimi? **Ha.** Hodisa ichki elementda boshlanib, ota-onalariga **ko\'tariladi** (bubbling) — suvdagi pufakcha kabi.'),
            ('life', "Sinfda ukangiz yiqildi. Avval yonidagi do'sti, keyin o'qituvchi, keyin direktor bilib oldi. Xabar pastdan yuqoriga ko'tarildi."),
            ("code", {
                "files": {'index.html': '''<div>
  <p>
    <button>Bos</button>
  </p>
</div>'''},
                "code": '''for (const el of document.querySelectorAll("div, p, button")) {
  el.addEventListener("click", (e) => {
    console.log(e.currentTarget.tagName, "| target:", e.target.tagName);
  });
}
document.querySelector("button").click();''',
                "out": '''BUTTON | target: BUTTON
P | target: BUTTON
DIV | target: BUTTON''',
                "lines": [(3, "`target` — hodisa **boshlangan** element (tugma), u yo'l bo'yi o'zgarmaydi. `currentTarget` — hozir ishlovchisi ishlayotgan element."), (6, 'Tugma bosildi: avval BUTTON, keyin P, keyin DIV ishlovchisi ishladi.')],
            }),
            ('h', "To'xtatish: stopPropagation"),
            ("code", {
                "files": {'index.html': '''<div id="tashqi">
  <div id="ichki">matn</div>
  <button>Bos</button>
</div>'''},
                "code": '''const tashqi = document.querySelector("#tashqi");
const ichki = document.querySelector("#ichki");
const b = document.querySelector("button");

tashqi.addEventListener("click", () => console.log("tashqi"));
ichki.addEventListener("click", (e) => {
  console.log("ichki");
  e.stopPropagation();
});
b.addEventListener("click", () => console.log("tugma 1"));
b.addEventListener("click", (e) => e.stopImmediatePropagation());
b.addEventListener("click", () => console.log("tugma 2"));

ichki.click();
b.click();''',
                "out": '''ichki
tugma 1''',
                "lines": [(8, "Yuqoriga ko'tarilish to'xtadi: `tashqi` bilmay qoldi. Shu elementdagi boshqa ishlovchilar esa ishlayveradi."), (11, '`stopImmediatePropagation` — shu elementning **qolgan** ishlovchilarini ham to\'xtatadi: "tugma 2" chiqmadi.'), (14, 'Faqat "ichki" chiqdi: hodisa tashqi qutiga yetib bormadi.')],
            }),
            ('warn', "`stopPropagation` ni shoshib yozmang. Masalan, butun hujjatda bosishlarni sanaydigan analitika o'sha joyni **ko'rmay** qoladi. Ko'pincha o'rniga `e.target` ni tekshirish yoki `e.defaultPrevented` (109-mavzu) yetadi."),
            ('h', "Uch bosqich: tutish, nishon, ko'tarilish"),
            ('p', "Aslida hodisa avval yuqoridan **pastga tushadi** (capturing), nishonga yetadi, keyin **ko'tariladi**. Tushish bosqichida ushlash uchun `{capture: true}` yoziladi:"),
            ("code", {
                "files": {'index.html': '''<main>
  <section>
    <button>Bos</button>
  </section>
</main>'''},
                "code": '''for (const el of document.querySelectorAll("main, section, button")) {
  el.addEventListener("click", (e) => console.log("pastga:", el.tagName, e.eventPhase), { capture: true });
  el.addEventListener("click", (e) => console.log("yuqoriga:", el.tagName, e.eventPhase));
}
document.querySelector("button").click();''',
                "out": '''pastga: MAIN 1
pastga: SECTION 1
pastga: BUTTON 2
yuqoriga: BUTTON 2
yuqoriga: SECTION 3
yuqoriga: MAIN 3''',
                "lines": [(2, 'Tushish bosqichi: `eventPhase` 1. Kam ishlatiladi — masalan, hammadan **oldin** tekshirish uchun.'), (3, "Ko'tarilish bosqichi: 3. Nishonning o'zida — 2.")],
            }),
            ('h', "Ko'tarilmaydiganlar"),
            ("code", {
                "files": {'index.html': '''<div id="quti"><input></div>'''},
                "code": '''const quti = document.querySelector("#quti");
const maydon = document.querySelector("input");

quti.addEventListener("focus", () => console.log("focus ko'tarilmaydi"));
quti.addEventListener("focusin", () => console.log("focusin ko'tarildi"));
quti.addEventListener("focus", () => console.log("focus tutildi"), { capture: true });

maydon.dispatchEvent(new FocusEvent("focus"));
maydon.dispatchEvent(new FocusEvent("focusin", { bubbles: true }));''',
                "out": '''focus tutildi
focusin ko'tarildi''',
                "lines": [(4, "`focus`, `blur`, `load` ko'tarilmaydi — bu ishlovchi ishlamadi."), (5, 'Ularning ko\'tariladigan "egizaklari" bor: `focusin`, `focusout`.'), (6, 'Yoki tushish bosqichida ushlash mumkin: tushish har doim bor.')],
            }),
            ('summary', ["Hodisa avval pastga tushadi, nishonga yetadi, keyin ko'tariladi.", '`target` — boshlangan joy, `currentTarget` — hozirgi ishlovchi elementi.', "`stopPropagation` — ko'tarilishni to'xtatadi; kam ishlating.", "`focus`/`blur` ko'tarilmaydi, `focusin`/`focusout` ko'tariladi."]),
        ],
        "exercises": [('Hodisa boshlangan elementni beruvchi xossa?', ['target', 'event.target', 'e.target']), ("Ko'tarilishni to'xtatuvchi metod?", ['stopPropagation', 'stopPropagation()']), ('Tushish bosqichida ushlash sozlamasi: `{____: true}`', ['capture'])],
        "quiz": [("Ko'tarilish yo'nalishi?", ['Ichkaridan tashqariga', 'Tashqaridan ichkariga', 'Yonga', 'Tasodifiy'], 'Pufakcha.'), ("`target` yo'l davomida?", ["O'zgarmaydi", "Har elementda o'zgaradi", 'null', 'document'], 'Boshlangan joy.'), ('`currentTarget`?', ['Hozirgi ishlovchi turgan element', 'Boshlangan element', 'Doim body', 'Hodisa turi'], "Yo'l bo'yi o'zgaradi."), ('`stopImmediatePropagation` farqi?', ["Shu elementdagi qolganlarini ham to'xtatadi", "Farqi yo'q", 'Sekinroq', 'Faqat capture'], 'Qattiqroq.'), ("`focus` ko'tariladimi?", ["Yo'q", 'Ha', "Faqat input'da", "Ba'zan"], 'focusin bor.'), ('Birinchi bosqich?', ['Tushish (capture)', "Ko'tarilish", 'Nishon', 'Standart harakat'], 'Yuqoridan pastga.')],
    },
]

HOMEWORK = ['1) Ichma-ich uch quti (rangli). Bosilganda yo\'lni sahifada yozib boring: "nishon: X, hozir: Y".', "2) Modal oyna: fonga bosilsa yopilsin, oynaning ichiga bosilsa — yo'q. `stopPropagation` **siz** (target tekshiruvi bilan) bajaring.", "3) Hujjatdagi hamma bosishlarni sanaydigan hisoblagich (document'da)."]

EXTRA = [('Bubbling?', ["Ko'tarilish", 'Tushish', "To'xtatish", 'Yuklash'], 'Yuqoriga.'), ('Ota elementdagi ishlovchi tugma bosilganda?', ['Ishlaydi', 'Ishlamaydi', "Faqat capture'da", 'Xato'], "Ko'tariladi."), ('Modal fonini aniqlash?', ['e.target === fon', 'e.type', 'e.key', 'this.style'], 'Nishon.'), ('`eventPhase` 2?', ['Nishonda', 'Tushish', "Ko'tarilish", 'Tugadi'], 'AT_TARGET.'), ("`focus` o'rniga ko'tariladigan?", ['focusin', 'blur', 'load', 'click'], 'Egizak.')]
