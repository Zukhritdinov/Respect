"""114-mavzu: Forma elementlari va qiymatlari.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 114,
    "group": "Formalar",
    "title": "Forma elementlari va qiymatlari",
    "emoji": "📝",
    "description": "document.forms, elements, qiymatlarni o'qish, select, focus va blur, input va change hodisalari, debounce."
}

LESSONS = [
    {
        "id": "114.1",
        "title": "Formani o'qish",
        "body": [
            ('p', "Forma elementlariga nomi bo'yicha oson yetish mumkin: `forma.elements.nom`. Har tur maydonning qiymati o'zgacha o'qiladi."),
            ("code", {
                "files": {'index.html': '''<form name="anketa">
  <input name="ism" value="Ali">
  <input name="yosh" type="number" value="20">
  <input name="rozi" type="checkbox" checked>
  <input type="radio" name="daraja" value="oson">
  <input type="radio" name="daraja" value="qiyin" checked>
  <select name="shahar">
    <option value="toshkent">Toshkent</option>
    <option value="buxoro" selected>Buxoro</option>
  </select>
  <select name="tillar" multiple>
    <option selected>js</option>
    <option>c</option>
    <option selected>python</option>
  </select>
</form>'''},
                "code": '''const forma = document.forms.anketa;
const el = forma.elements;

console.log(el.ism.value, typeof el.yosh.value, el.yosh.valueAsNumber);
console.log(el.rozi.checked, el.rozi.value);
console.log(el.daraja.value, el.daraja.length);
console.log(el.shahar.value, el.shahar.selectedIndex, el.shahar.options[1].text);
console.log([...el.tillar.selectedOptions].map((o) => o.value));

el.shahar.value = "toshkent";
console.log(el.shahar.options[el.shahar.selectedIndex].text);''',
                "out": '''Ali string 20
true on
qiyin 2
buxoro 1 Buxoro
["js", "python"]
Toshkent''',
                "lines": [(1, '`name` i bor forma `document.forms` da turadi.'), (4, '`value` — doim **satr**. `type="number"` uchun `valueAsNumber` son beradi.'), (5, 'Belgilash katagida savol "belgilanganmi?": `checked`. `value` esa o\'zgarmas qiymat ("on") — chalkashtirmang.'), (6, "Bir nomli radio tugmalar — to'plam; uning `value` si tanlanganini beradi."), (7, '`select` ning `value` si — tanlangan variantniki.'), (8, "Ko'p tanlovda `selectedOptions`.")],
            }),
            ('h', 'Hammasini birdan: FormData'),
            ("code", {
                "files": {'index.html': '''<form>
  <input name="ism" value="Vali">
  <input name="teg" value="js">
  <input name="teg" value="web">
  <input type="checkbox" name="rozi">
  <input value="nomsiz">
  <input name="ochiq" value="x" disabled>
</form>'''},
                "code": '''const forma = document.forms[0];
const d = new FormData(forma);

console.log(Object.fromEntries(d));
console.log(d.get("teg"), d.getAll("teg"));
console.log(d.has("rozi"), d.has("nomsiz"));''',
                "out": '''{ism: "Vali", teg: "web"}
js ["js", "web"]
false false''',
                "lines": [(2, "Formadagi **nomi bor** va yoqilgan maydonlarni yig'adi."), (4, 'Oddiy obyektga. Diqqat: bir nomli bir nechta qiymatdan faqat **oxirgisi** qoladi.'), (5, "Ko'p qiymatli uchun `getAll`."), (6, "Belgilanmagan katak **umuman yo'q**. Nomsiz maydon ham.")],
            }),
            ('h', 'Fokus'),
            ("code", {
                "files": {'index.html': '''<input type="email">
<p></p>'''},
                "code": '''const email = document.querySelector("input");
const xato = document.querySelector("p");

email.addEventListener("blur", () => {
  const yaroqli = email.value.includes("@");
  email.classList.toggle("xato", !yaroqli);
  xato.textContent = yaroqli ? "" : "Pochta manzilida @ bo'lishi kerak";
});
email.addEventListener("focus", () => (xato.textContent = ""));

email.value = "ali";
email.dispatchEvent(new FocusEvent("blur"));
console.log(xato.textContent, email.className);
email.dispatchEvent(new FocusEvent("focus"));
email.value = "ali@uz";
email.dispatchEvent(new FocusEvent("blur"));
console.log(xato.textContent === "", email.className === "");''',
                "out": '''Pochta manzilida @ bo'lishi kerak xato
true true''',
                "lines": [(4, "`blur` — fokus ketdi: foydalanuvchi yozib bo'ldi, endi tekshirsa bo'ladi."), (9, 'Qaytib kelsa, xabarni yashiramiz — yozayotganda xalaqit bermasin.')],
            }),
            ('tip', '`<div>` fokus olmaydi. `tabindex="0"` bersangiz — Tab bilan yetib borsa bo\'ladi; `tabindex="-1"` — faqat `el.focus()` bilan. Lekin avval o\'ylang: oddiy `<button>` yetmaydimi?'),
            ('summary', ['`forma.elements.nom`; `value` doim satr, son uchun `valueAsNumber`.', "Katak — `checked`, ko'p tanlov — `selectedOptions`.", '`FormData` — hammasini birdan; `getAll`.', '`blur` da tekshirish, `focus` da xabarni yashirish.']),
        ],
        "exercises": [('Katak belgilanganini bildiruvchi xossa?', ['checked']), ("Forma maydonlarini yig'uvchi klass?", ['FormData']), ('Ko\'p qiymatli maydonni olish: `d.____("teg")`', ['getAll'])],
        "quiz": [('`input type=number` ning `value` turi?', ['string', 'number', 'bigint', 'object'], 'Doim satr.'), ("Belgilanmagan katak FormData'da?", ["Yo'q", 'false', 'off', 'null'], "Umuman yo'q."), ("`disabled` maydon FormData'da?", ["Yo'q", 'Bor', "Bo'sh", 'Xato'], 'Yoqilmagan.'), ('`Object.fromEntries(FormData)` kamchiligi?', ['Takror nomdan oxirgisi qoladi', 'Sekin', 'Ishlamaydi', "Tartib yo'q"], 'getAll.'), ('Fokus ketganda?', ['blur', 'focus', 'change', 'leave'], 'Tekshirish vaqti.'), ('`tabindex="-1"`?', ['Faqat kod bilan fokus', 'Tab bilan', "Fokus yo'q", 'Birinchi'], 'focus().')],
    },
    {
        "id": "114.2",
        "title": 'input, change va debounce',
        "body": [
            ('table', [['Hodisa', 'Qachon'], ['`input`', "Har o'zgarishda: yozish, qo'yish, ovoz"], ['`change`', "O'zgarish **tugagach**: matnda fokus ketganda, katak/tanlovda darrov"], ['`cut`, `copy`, `paste`', 'Bufer bilan ishlaganda']]),
            ("code", {
                "files": {'index.html': '''<input>
<select><option>1</option><option>2</option></select>'''},
                "code": '''const m = document.querySelector("input");
const s = document.querySelector("select");
m.addEventListener("input", () => console.log("input:", m.value));
m.addEventListener("change", () => console.log("change:", m.value));
s.addEventListener("change", () => console.log("tanlandi:", s.value));

m.focus();
document.execCommand("insertText", false, "a");
document.execCommand("insertText", false, "b");
m.blur();
s.value = "2";
console.log("koddan o'zgartirdik — hodisa chiqmadi");''',
                "out": '''input: a
input: ab
change: ab
koddan o'zgartirdik — hodisa chiqmadi''',
                "lines": [(3, 'Har belgida ishladi: "a", keyin "ab".'), (4, 'Faqat fokus ketganda, bir marta.'), (8, 'Sinov uchun klaviaturadan yozishni taqlid qilamiz.'), (11, "Koddan `value` o'zgartirilsa, `input`/`change` **chiqmaydi**.")],
            }),
            ('h', 'Debounce — tinchigach bajarish'),
            ('p', "Qidiruvda har harfda serverga so'rov yuborish shart emas. Foydalanuvchi yozishdan **to'xtagach** yuboramiz:"),
            ("code", {
                "code": '''function tinchigach(f, ms) {
  let taymer;
  return (...a) => {
    clearTimeout(taymer);
    taymer = setTimeout(() => f(...a), ms);
  };
}

const qidir = tinchigach((s) => console.log("so'rov:", s), 50);
for (const s of ["n", "no", "non"]) qidir(s);
await new Promise((r) => setTimeout(r, 100));
qidir("sut");''',
                "out": '''so'rov: non
so'rov: sut''',
                "lines": [(4, 'Yangi harf keldi — oldingi reja bekor.'), (9, "Uch harfga bitta so'rov: oxirgisi."), (12, "50 ms dan keyin ikkinchi so'rov ketdi.")],
            }),
            ('h', "Qo'yilgan matnni tozalash"),
            ("code", {
                "files": {'index.html': '''<input inputmode="numeric">'''},
                "code": 'const karta = document.querySelector("input");\n\nkarta.addEventListener("input", () => {\n  const raqamlar = karta.value.replace(/\\D/g, "").slice(0, 16);\n  karta.value = raqamlar.replace(/(\\d{4})(?=\\d)/g, "$1 ");\n});\n\nfor (const matn of ["8600abc1234", "8600-1234-5678-9012-99"]) {\n  karta.value = matn;\n  karta.dispatchEvent(new Event("input"));\n  console.log(karta.value);\n}',
                "out": '''8600 1234
8600 1234 5678 9012''',
                "lines": [(4, "Raqam bo'lmaganlarni olib tashlaymiz (regex — 136-mavzu)."), (5, "Har to'rtta raqamdan keyin bo'sh joy."), (10, "Qo'yish (paste) ham `input` chiqaradi — alohida `paste` ishlovchisi kerak bo'lmadi.")],
            }),
            ('summary', ["`input` — har o'zgarish, `change` — tugagach.", "Koddan o'zgartirish hodisa chiqarmaydi.", 'Debounce — tinchigach bir marta.', 'Tozalashni `input` da qiling.']),
        ],
        "exercises": [("Har o'zgarishda chiqadigan hodisa?", ['input']), ('Tinchigach bajarish usulining inglizcha nomi?', ['debounce']), ('Oldingi taymerni bekor qiluvchi funksiya?', ['clearTimeout', 'clearTimeout()'])],
        "quiz": [('Matn maydonida `change`?', ['Fokus ketganda', 'Har harfda', 'Hech qachon', 'Yuklanganda'], 'Tugagach.'), ('`el.value = "x"` input chiqaradimi?', ["Yo'q", 'Ha', "Ba'zan", 'change chiqadi'], 'Koddan.'), ('Debounce 3 harf, tez yozildi?', ["1 so'rov", "3 so'rov", '0', '2'], 'Oxirgisi.'), ("Qo'yilgan matn qaysi hodisada ham keladi?", ['input', 'keydown', 'click', 'blur'], "Hamma o'zgarish."), ('Qidiruvda qaysi biri?', ['Debounce', 'Throttle', 'Ikkalasi ham emas', 'setInterval'], 'Tinchigach.')],
    },
]

HOMEWORK = ['1) Valyuta hisoblagichi: summa, foiz (slayder), muddat — natija jonli yangilansin.', "2) Debounce'li qidiruv (massivdan), topilgan qism `<mark>` bilan. `innerHTML` ga foydalanuvchi matnini **qo'ymang**.", '3) Telefon raqami niqobi: `+998 (90) 123-45-67`.']

EXTRA = [('Forma elementini olish?', ['forma.elements.nom', 'forma.nomi()', 'forma[0].nom', 'document.nom'], 'elements.'), ('`select multiple` tanlovlari?', ['selectedOptions', 'value', 'options', 'checked'], "To'plam."), ('Son olish?', ['valueAsNumber', 'value', 'number', 'parse'], 'Son.'), ('`focus` qarama-qarshisi?', ['blur', 'unfocus', 'leave', 'out'], 'Fokus ketdi.'), ("FormData'ga kirmaydi?", ['Nomsiz maydon', 'hidden maydon', 'select', 'textarea'], 'name shart.')]
