"""144-mavzu: 3-loyiha: Kitob qidiruvi.

STYLE = 2. Manbalar: O'z loyihamiz; MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 144,
    "group": "Loyihalar",
    "title": "3-loyiha: Kitob qidiruvi",
    "emoji": "📚",
    "description": "Debounce, bekor qilish, kesh, besh holat (bo'sh, yuklanmoqda, tayyor, topilmadi, xato), qayta urinish."
}

LESSONS = [
    {
        "id": "144.1",
        "title": 'Qidiruv',
        "body": [
            ('p', 'Eng ko\'p uchraydigan vazifa: yozganda serverdan qidirish. Yangi boshlovchi faqat "tayyor" holatini yozadi. Aslida holatlar **beshta**:'),
            ('table', [['Holat', 'Ekranda'], ["bo'sh", 'Hech narsa'], ['yuklanmoqda', '"Qidirilmoqda…"'], ['tayyor', "Ro'yxat va soni"], ['topilmadi', 'Xabar'], ['xato', 'Xabar + "Qayta urinish"']]),
            ("code", {
                "files": {'qidiruv.mjs': '''export class ApiXato extends Error {
  constructor(holat) {
    super("server " + holat);
    this.holat = holat;
  }
}

export function tinchigach(f, ms) {
  let t;
  return (...a) => {
    clearTimeout(t);
    t = setTimeout(() => f(...a), ms);
  };
}

export function qidiruv(ildiz, { ol, kutish = 300 }) {
  const $ = (s) => ildiz.querySelector(s);
  const kesh = new Map();
  let oldingi;

  function holat(nom, malumot) {
    ildiz.dataset.holat = nom;
    $("[role=status]").textContent = { bosh: "", yuklanmoqda: "Qidirilmoqda…", topilmadi: "Hech narsa topilmadi", xato: "Xatolik. Qayta urinib ko'ring", tayyor: `${malumot?.length} ta topildi` }[nom];
    $("ul").replaceChildren(
      ...(nom === "tayyor" ? malumot : []).map((k) => {
        const li = document.createElement("li");
        li.textContent = `${k.nom} — ${k.muallif}`;
        return li;
      }),
    );
    $("[data-qayta]").hidden = nom !== "xato";
  }

  async function qidir(soz) {
    oldingi?.abort();
    soz = soz.trim().toLowerCase();
    if (soz.length < 2) return holat("bosh");
    if (kesh.has(soz)) return holat("tayyor", kesh.get(soz));
    const b = (oldingi = new AbortController());
    holat("yuklanmoqda");
    try {
      const natija = await ol(soz, b.signal);
      kesh.set(soz, natija);
      holat(natija.length ? "tayyor" : "topilmadi", natija);
    } catch (x) {
      if (b.signal.aborted) return;
      holat("xato");
    }
  }

  const maydon = $("input");
  const sekin = tinchigach(qidir, kutish);
  maydon.addEventListener("input", () => {
    oldingi?.abort();
    sekin(maydon.value);
  });
  $("[data-qayta]").addEventListener("click", () => qidir(maydon.value));
  holat("bosh");
}
''', 'index.html': '''<main>
  <label>Kitob <input type="search" autocomplete="off"></label>
  <p role="status"></p>
  <button data-qayta hidden>Qayta urinish</button>
  <ul></ul>
</main>''', '__kutish': '''2500'''},
                "live": False,
                "code": '''import { qidiruv, ApiXato } from "./qidiruv.mjs";

const baza = [
  { nom: "O'tkan kunlar", muallif: "Qodiriy" },
  { nom: "Mehrobdan chayon", muallif: "Qodiriy" },
  { nom: "Sarob", muallif: "Qahhor" },
];
const sorovlar = [];
let buzuq = false;

async function ol(soz, signal) {
  sorovlar.push(soz);
  await new Promise((hal, rad) => {
    const t = setTimeout(hal, soz === "qo" ? 200 : 20);
    signal.addEventListener("abort", () => (clearTimeout(t), rad(signal.reason)));
  });
  if (buzuq) throw new ApiXato(503);
  return baza.filter((k) => (k.nom + k.muallif).toLowerCase().includes(soz));
}

const ildiz = document.querySelector("main");
qidiruv(ildiz, { ol, kutish: 30 });
const maydon = ildiz.querySelector("input");
const kut = (ms) => new Promise((r) => setTimeout(r, ms));
const korsat = () => console.log(ildiz.dataset.holat, "|", ildiz.querySelector("[role=status]").textContent, "|", [...ildiz.querySelectorAll("li")].map((l) => l.textContent));
async function yoz(s, ms = 120) {
  maydon.value = s;
  maydon.dispatchEvent(new Event("input"));
  await kut(ms);
}

await yoz("s", 0);
await yoz("sa", 0);
await yoz("sar");
korsat();
await yoz("qo", 60);
console.log(ildiz.dataset.holat);
await yoz("qah");
korsat();
await yoz("zzz");
korsat();
buzuq = true;
await yoz("meh");
korsat();
buzuq = false;
ildiz.querySelector("[data-qayta]").click();
await kut(120);
korsat();
await yoz("sar");
console.log("so'rovlar:", sorovlar);''',
                "out": '''tayyor | 1 ta topildi | ["Sarob — Qahhor"]
yuklanmoqda
tayyor | 1 ta topildi | ["Sarob — Qahhor"]
topilmadi | Hech narsa topilmadi | []
xato | Xatolik. Qayta urinib ko'ring | []
tayyor | 1 ta topildi | ["Mehrobdan chayon — Qodiriy"]
so'rovlar: ["sar", "qo", "qah", "zzz", "meh", "meh"]''',
                "lines": [(11, '`ol` tashqaridan beriladi: bu yerda soxta server, saytda `fetch(url, { signal })`.'), (32, "Uch harf tez yozildi — so'rov **bitta** (debounce)."), (36, '"qo" sekin so\'rov: javobi kelmasidan "qah" yozildi — eskisi bekor, ekranni bosib ketmadi.'), (46, 'Xatodan keyin "Qayta urinish".'), (49, '"sar" ikkinchi marta — keshdan: ro\'yxatda yangi so\'rov yo\'q.')],
            }),
            ('warn', "Keshda muddat yo'q — sahifa ochiq turgan vaqtda ma'lumot eskirishi mumkin. Haqiqiy loyihada muddat va hajm chegarasi qo'shing (yoki React'da TanStack Query)."),
            ('summary', ['Besh holatni ham yozing.', 'Debounce + abort + kesh birga.', 'Manba (`ol`) — parametr, testda soxta.', 'Xatoda qayta urinish tugmasi.']),
        ],
        "exercises": [("Yozish tinchigach so'rash usuli?", ['debounce']), ("Eski so'rovni to'xtatuvchi klass?", ['AbortController']), ('Natijalarni eslab qolish uchun ishlatgan tuzilmamiz?', ['Map'])],
        "quiz": [('Holatlar nechta?', ['5', '2', '3', '1'], 'Jadval.'), ('Sekin eski javob?', ['Bekor qilinadi', "Ko'rsatiladi", 'Xato', 'Kutiladi'], 'abort.'), ('Kesh kamchiligi?', ['Eskirishi mumkin', 'Sekin', 'Xavfli', "Yo'q"], 'Muddat.'), ('`role=status`?', ["Ekran o'quvchi o'qiydi", 'Rang', 'CSS', 'Forma'], 'a11y.'), ('Nega `ol` parametr?', ['Testda soxta server', 'Qisqa', 'Tez', 'Majburiy'], 'Injection.')],
    },
]

HOMEWORK = ["1) `ol` ni haqiqiy API'ga ulang (FastAPI kursidagi kitoblar yoki ochiq API).", "2) Klaviatura: pastga/tepaga o'q bilan natijani tanlash, Enter — ochish (combobox).", "3) Keshga muddat (1 daqiqa) va eng ko'pi 50 ta yozuv qo'shing, testlar bilan."]

EXTRA = [("Eng ko'p unutiladigan holat?", ['Xato va topilmadi', 'Tayyor', "Bo'sh", "Yo'q"], "Faqat yaxshi yo'l."), ('Debounce nima beradi?', ["Kam so'rov", 'Tez javob', 'Kesh', 'Xavfsizlik'], 'Tinchigach.'), ('Abort xatosi?', ["Ko'rsatilmaydi", "Ko'rsatiladi", 'alert', 'reload'], 'Qaror.'), ("Natija qanday qo'yildi?", ['textContent', 'innerHTML', 'eval', 'document.write'], "XSS yo'q."), ('Qayta urinish tugmasi qachon?', ['xato holatida', 'Doim', "topilmadi'da", 'Hech qachon'], 'hidden.')]
