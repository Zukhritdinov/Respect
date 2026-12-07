"""142-mavzu: 1-loyiha: Vazifalar ilovasi.

STYLE = 2. Manbalar: O'z loyihamiz; MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 142,
    "group": "Loyihalar",
    "title": "1-loyiha: Vazifalar ilovasi",
    "emoji": "✅",
    "description": "Model va ko'rinishni ajratish, delegatsiya, template, localStorage, filtr; modelni Node'da test qilish."
}

LESSONS = [
    {
        "id": "142.1",
        "title": 'Loyihalash va model',
        "body": [
            ('p', "Birinchi to'liq ilova. Avval **kod emas, talab**: nima qila olishi kerak?"),
            ('list', ["Vazifa qo'shish (bo'sh bo'lmasin, 200 belgigacha), bajarildi, o'chirish.", 'Filtr: hammasi / faol / bajarilgan; nechta qoldi.', 'Sahifa yopilsa ham saqlanib qolsin.', "Klaviatura va ekran o'quvchi bilan ishlasin."]),
            ('life', "Restoranda oshxona (model) va zal (ko'rinish) alohida. Ofitsiant almashsa ham, taom bir xil."),
            ('p', "**Model** DOM haqida hech narsa bilmaydi: shuning uchun uni Node'da, brauzersiz test qilamiz. Ombor (`localStorage`) tashqaridan beriladi — testda soxtasi."),
            ("code", {
                "files": {'model.mjs': 'export class Vazifalar extends EventTarget {\n  #royxat;\n  #ombor;\n\n  constructor(ombor) {\n    super();\n    this.#ombor = ombor;\n    this.#royxat = this.#yukla();\n  }\n\n  #yukla() {\n    try {\n      const m = JSON.parse(this.#ombor.getItem("vazifalar") ?? "[]");\n      return Array.isArray(m) ? m.filter((v) => typeof v?.matn === "string") : [];\n    } catch {\n      return [];\n    }\n  }\n\n  #saqla() {\n    try {\n      this.#ombor.setItem("vazifalar", JSON.stringify(this.#royxat));\n    } catch {\n      // joy yo\'q yoki taqiqlangan: ilova saqlamasdan ishlayveradi\n    }\n    this.dispatchEvent(new Event("ozgardi"));\n  }\n\n  qosh(matn) {\n    const toza = matn.trim().replace(/\\s+/g, " ");\n    if (!toza) return null;\n    const v = { id: crypto.randomUUID(), matn: toza.slice(0, 200), bajarildi: false };\n    this.#royxat = [...this.#royxat, v];\n    this.#saqla();\n    return v.id;\n  }\n\n  almashtir(id) {\n    this.#royxat = this.#royxat.map((v) => (v.id === id ? { ...v, bajarildi: !v.bajarildi } : v));\n    this.#saqla();\n  }\n\n  ochir(id) {\n    this.#royxat = this.#royxat.filter((v) => v.id !== id);\n    this.#saqla();\n  }\n\n  tozala() {\n    this.#royxat = this.#royxat.filter((v) => !v.bajarildi);\n    this.#saqla();\n  }\n\n  ol(filtr = "hammasi") {\n    if (filtr === "faol") return this.#royxat.filter((v) => !v.bajarildi);\n    if (filtr === "bajarilgan") return this.#royxat.filter((v) => v.bajarildi);\n    return this.#royxat;\n  }\n\n  get qoldi() {\n    return this.ol("faol").length;\n  }\n}\n'},
                "code": '''import assert from "node:assert/strict";
import { Vazifalar } from "./model.mjs";

const soxta = (bosh) => ({ m: bosh, getItem() { return this.m ?? null; }, setItem(_, v) { this.m = v; } });

const ombor = soxta();
const v = new Vazifalar(ombor);
let hodisa = 0;
v.addEventListener("ozgardi", () => hodisa++);

const a = v.qosh("  Non   olish ");
const b = v.qosh("Dars");
assert.equal(v.qosh("   "), null);
v.almashtir(a);
assert.deepEqual(v.ol().map((x) => [x.matn, x.bajarildi]), [["Non olish", true], ["Dars", false]]);
assert.equal(v.qoldi, 1);
assert.equal(v.ol("bajarilgan")[0].id, a);
assert.equal(hodisa, 3);

assert.equal(new Vazifalar(ombor).ol().length, 2);
assert.deepEqual(new Vazifalar(soxta("{buzuq")).ol(), []);
assert.deepEqual(new Vazifalar(soxta('[{"matn":5},null]')).ol(), []);

v.tozala();
v.ochir(b);
assert.deepEqual(v.ol(), []);
const toliq = new Vazifalar({ getItem: () => null, setItem() { throw new Error("joy yo'q"); } });
toliq.qosh("saqlanmasa ham ishlaydi");
assert.equal(toliq.qoldi, 1);
console.log("hamma tekshiruv o'tdi");''',
                "out": '''hamma tekshiruv o'tdi''',
                "lines": [(4, 'Soxta ombor: `localStorage` ning ikki metodi yetadi.'), (11, "Ortiqcha bo'sh joylar tozalanadi."), (18, "Bo'sh vazifa hodisa chiqarmadi: 2 qo'shish + 1 almashtirish = 3."), (20, 'Xuddi shu ombordan yangi model — sahifa qayta ochilgandek.'), (21, "Buzuq yoki begona ma'lumot ilovani qulatmaydi."), (27, 'Saqlash ishlamasa ham ilova ishlaydi.')],
            }),
            ('summary', ['Avval talab, keyin kod.', "Model DOM'ni bilmaydi; ombor tashqaridan beriladi.", "O'zgarish — hodisa (`EventTarget`).", "Buzuq ma'lumot va saqlash xatosi qulatmaydi."]),
        ],
        "exercises": [("Model o'zgarishni bildirish uchun nimadan meros oladi?", ['EventTarget']), ('Noyob id beruvchi: `crypto.____()`', ['randomUUID']), ("Testda localStorage o'rniga nima beriladi (bir so'z)?", ['soxta', 'mock', 'soxta ombor'])],
        "quiz": [("Nega model DOM'ni bilmaydi?", ['Brauzersiz test va qayta ishlatish', 'Tezlik', 'Majburiy', 'Xavfsizlik'], 'Ajratish.'), ('Ombor nega parametr?', ['Almashtirish/test uchun', 'Chiroyli', 'Tezroq', 'Yashirish'], 'Injection.'), ('Buzuq JSON?', ["Bo'sh ro'yxat", 'Qulaydi', 'alert', 'reload'], 'try/catch.'), ('`crypto.randomUUID`?', ['Noyob id', 'Parol', 'Shifr', 'Vaqt'], "To'qnashmaydi."), ('`#royxat` nima?', ['Xususiy maydon', 'id selektor', 'Izoh', 'Rang'], 'Klass ichi.')],
    },
    {
        "id": "142.2",
        "title": "Ko'rinish",
        "body": [
            ("code", {
                "files": {'model.mjs': 'export class Vazifalar extends EventTarget {\n  #royxat;\n  #ombor;\n\n  constructor(ombor) {\n    super();\n    this.#ombor = ombor;\n    this.#royxat = this.#yukla();\n  }\n\n  #yukla() {\n    try {\n      const m = JSON.parse(this.#ombor.getItem("vazifalar") ?? "[]");\n      return Array.isArray(m) ? m.filter((v) => typeof v?.matn === "string") : [];\n    } catch {\n      return [];\n    }\n  }\n\n  #saqla() {\n    try {\n      this.#ombor.setItem("vazifalar", JSON.stringify(this.#royxat));\n    } catch {\n      // joy yo\'q yoki taqiqlangan: ilova saqlamasdan ishlayveradi\n    }\n    this.dispatchEvent(new Event("ozgardi"));\n  }\n\n  qosh(matn) {\n    const toza = matn.trim().replace(/\\s+/g, " ");\n    if (!toza) return null;\n    const v = { id: crypto.randomUUID(), matn: toza.slice(0, 200), bajarildi: false };\n    this.#royxat = [...this.#royxat, v];\n    this.#saqla();\n    return v.id;\n  }\n\n  almashtir(id) {\n    this.#royxat = this.#royxat.map((v) => (v.id === id ? { ...v, bajarildi: !v.bajarildi } : v));\n    this.#saqla();\n  }\n\n  ochir(id) {\n    this.#royxat = this.#royxat.filter((v) => v.id !== id);\n    this.#saqla();\n  }\n\n  tozala() {\n    this.#royxat = this.#royxat.filter((v) => !v.bajarildi);\n    this.#saqla();\n  }\n\n  ol(filtr = "hammasi") {\n    if (filtr === "faol") return this.#royxat.filter((v) => !v.bajarildi);\n    if (filtr === "bajarilgan") return this.#royxat.filter((v) => v.bajarildi);\n    return this.#royxat;\n  }\n\n  get qoldi() {\n    return this.ol("faol").length;\n  }\n}\n', 'korinish.mjs': '''export function ula(ildiz, model) {
  const $ = (s) => ildiz.querySelector(s);
  const qolip = $("template");
  let filtr = "hammasi";

  function chiz() {
    $("#royxat").replaceChildren(
      ...model.ol(filtr).map((v) => {
        const li = qolip.content.cloneNode(true).firstElementChild;
        li.dataset.id = v.id;
        li.classList.toggle("bajarildi", v.bajarildi);
        li.querySelector("input").checked = v.bajarildi;
        li.querySelector("span").textContent = v.matn;
        li.querySelector("button").setAttribute("aria-label", `O'chirish: ${v.matn}`);
        return li;
      }),
    );
    $("#qoldi").textContent = `${model.qoldi} ta qoldi`;
  }

  $("form").addEventListener("submit", (e) => {
    e.preventDefault();
    const maydon = e.currentTarget.elements.matn;
    if (model.qosh(maydon.value)) maydon.value = "";
    maydon.focus();
  });
  $("#royxat").addEventListener("click", (e) => {
    const id = e.target.closest("li")?.dataset.id;
    if (!id) return;
    if (e.target.matches("input")) model.almashtir(id);
    if (e.target.closest("button")) model.ochir(id);
  });
  $("#filtrlar").addEventListener("change", (e) => {
    filtr = e.target.value;
    chiz();
  });
  $("#tozala").addEventListener("click", () => model.tozala());

  model.addEventListener("ozgardi", chiz);
  chiz();
}
''', 'index.html': '''<main>
  <h1>Vazifalar</h1>
  <form>
    <label>Yangi vazifa <input name="matn" maxlength="200" autocomplete="off"></label>
    <button>Qo'shish</button>
  </form>
  <fieldset id="filtrlar">
    <legend>Ko'rsatish</legend>
    <label><input type="radio" name="f" value="hammasi" checked> Hammasi</label>
    <label><input type="radio" name="f" value="faol"> Faol</label>
    <label><input type="radio" name="f" value="bajarilgan"> Bajarilgan</label>
  </fieldset>
  <ul id="royxat"></ul>
  <p><output id="qoldi" aria-live="polite"></output> <button type="button" id="tozala">Bajarilganlarni tozalash</button></p>
  <template><li><label><input type="checkbox"> <span></span></label> <button type="button">✕</button></li></template>
</main>'''},
                "live": False,
                "code": '''import { Vazifalar } from "./model.mjs";
import { ula } from "./korinish.mjs";

localStorage.clear();
const model = new Vazifalar(localStorage);
ula(document.querySelector("main"), model);

const $ = (s) => document.querySelector(s);
const matnlar = () => [...document.querySelectorAll("#royxat li span")].map((s) => s.textContent);
function yoz(matn) {
  $("form").elements.matn.value = matn;
  $("form").requestSubmit();
}

yoz("Non olish");
yoz("<b>Dars</b> qilish");
yoz("   ");
console.log(matnlar(), $("#qoldi").textContent, document.activeElement.name);

$("#royxat input").click();
console.log($("#royxat li").className, $("#qoldi").textContent);

$('#filtrlar [value="faol"]').click();
console.log(matnlar(), $("#royxat button").getAttribute("aria-label"));

$("#tozala").click();
$('#filtrlar [value="hammasi"]').click();
console.log(matnlar(), JSON.parse(localStorage.getItem("vazifalar")).length);

const yangi = new Vazifalar(localStorage);
console.log("qayta ochildi:", yangi.ol().map((v) => v.matn));''',
                "out": '''["Non olish", "<b>Dars</b> qilish"] 2 ta qoldi matn
bajarildi 1 ta qoldi
["<b>Dars</b> qilish"] O'chirish: <b>Dars</b> qilish
["<b>Dars</b> qilish"] 1
qayta ochildi: ["<b>Dars</b> qilish"]''',
                "lines": [(5, 'Haqiqiy brauzerda haqiqiy `localStorage`.'), (16, "Foydalanuvchi HTML yozsa ham matn bo'lib ko'rinadi (`textContent`)."), (18, "Qo'shilgach fokus maydonda qoldi — ketma-ket yozish qulay."), (24, 'Har o\'chirish tugmasining o\'z nomi: ekran o\'quvchi "O\'chirish: Dars" deydi, shunchaki "x" emas.'), (30, "Sahifa yangilangandek: ma'lumot joyida.")],
            }),
            ('tip', "O'zingiz sinash: fayllarni bir papkaga qo'ying va `npx vite` yoki `python -m http.server` bilan oching (`file://` da modullar ishlamaydi)."),
            ('summary', ["Bitta `chiz()` — holatdan DOM; hodisalar faqat modelni o'zgartiradi.", 'Delegatsiya + template + `textContent`.', '`aria-live`, `aria-label`, fokus.', 'Haqiqiy brauzerda ssenariy bilan sinaldi.']),
        ],
        "exercises": [('Holatni qayta chizuvchi funksiyamiz?', ['chiz', 'chiz()']), ('DOM bolalarini almashtiruvchi metod?', ['replaceChildren', 'replaceChildren()']), ("Ekran o'quvchi yangilanishni aytishi uchun atribut?", ['aria-live'])],
        "quiz": [("Hodisa ishlovchisi nimani o'zgartiradi?", ['Modelni', "DOM'ni to'g'ridan", "CSS'ni", 'Serverni'], "Bir yo'nalish."), ('`file://` da modul?', ['Ishlamaydi', 'Ishlaydi', 'Sekin', 'Faqat Chrome'], 'Server kerak.'), ('`aria-label` nega?', ['Tugma nomi', 'Rang', 'SEO', 'id'], 'x tushunarsiz.'), ("Ro'yxat hodisalari?", ['Delegatsiya', "Har li'ga", 'onclick', 'setInterval'], 'Bitta.'), ('XSS?', ['textContent himoyaladi', 'Bor', 'CSP kerak', 'innerHTML'], 'Matn.')],
    },
]

HOMEWORK = ['1) Tahrirlash: ikki marta bosilsa maydon, Enter — saqlash, Escape — bekor.', '2) Sudrab tartiblash (112) va tartibni saqlash.', "3) Muddat maydoni: o'tib ketganlari qizil, muddat bo'yicha saralash. Modelga testlar."]

EXTRA = [('Ilova qatlamlari?', ["Model va ko'rinish", 'HTML va CSS', 'Server va baza', 'Faqat DOM'], 'Ajratilgan.'), ('Filtr holati qayerda?', ["Ko'rinishda", 'Modelda', "CSS'da", 'URL shart'], "Ko'rish usuli."), ('Saqlash xatosi?', ['Ilova ishlayveradi', 'Qulaydi', 'reload', 'alert'], 'Qulaylik.'), ('Brauzersiz test?', ['Model', 'chiz()', 'CSS', 'Hech biri'], "DOM'siz."), ("O'zgarish xabari?", ['ozgardi hodisasi', 'setInterval', 'return', 'global'], 'EventTarget.')]
