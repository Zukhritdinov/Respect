"""113-mavzu: Klaviatura va aylantirish.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 113,
    "group": "Hodisalar",
    "title": "Klaviatura va aylantirish",
    "emoji": "⌨️",
    "description": "keydown va keyup, key va code farqi, tezkor tugmalar, aylantirish hodisasi, throttle va IntersectionObserver."
}

LESSONS = [
    {
        "id": "113.1",
        "title": 'Klaviatura',
        "body": [
            ('p', "Tugma bosilganda `keydown`, qo'yib yuborilganda `keyup`. Ikki muhim xossa bor: `key` — **qaysi belgi** (til va Shift'ga bog'liq), `code` — **qaysi tugma** (joyi, tilga bog'liq emas)."),
            ("code", {
                "files": {'index.html': ''''''},
                "code": '''document.addEventListener("keydown", (e) => {
  console.log("key:", e.key, "| code:", e.code, e.repeat ? "| takror" : "");
});

function bos(sozlama) {
  document.dispatchEvent(new KeyboardEvent("keydown", sozlama));
}
bos({ key: "z", code: "KeyZ" });
bos({ key: "Z", code: "KeyZ", shiftKey: true });
bos({ key: "я", code: "KeyZ" });
bos({ key: "ArrowLeft", code: "ArrowLeft", repeat: true });''',
                "out": '''key: z | code: KeyZ 
key: Z | code: KeyZ 
key: я | code: KeyZ 
key: ArrowLeft | code: ArrowLeft | takror''',
                "lines": [(2, '`repeat` — tugma bosib turilgani uchun qayta-qayta kelyaptimi.'), (9, "Shift bilan `key` o'zgardi, `code` — yo'q."), (10, 'Rus klaviaturasida o\'sha tugma: `key` "я", `code` baribir "KeyZ". Shuning uchun tezkor tugmada `code` qulay.')],
            }),
            ('h', 'Tezkor tugma'),
            ("code", {
                "files": {'index.html': '''<input>'''},
                "code": '''function tezkor(tugmalar, amal) {
  document.addEventListener("keydown", (e) => {
    const bosilgan = [(e.ctrlKey || e.metaKey) && "Ctrl", e.shiftKey && "Shift", e.code].filter(Boolean).join("+");
    if (bosilgan !== tugmalar) return;
    if (e.target.closest?.("input, textarea") && !tugmalar.startsWith("Ctrl")) return;
    e.preventDefault();
    amal();
  });
}
tezkor("Ctrl+KeyS", () => console.log("saqlandi"));
tezkor("Slash", () => console.log("qidiruv"));

const maydon = document.querySelector("input");
const h = (el, s) => el.dispatchEvent(new KeyboardEvent("keydown", { bubbles: true, cancelable: true, ...s }));
h(document.body, { code: "KeyS", ctrlKey: true });
h(document.body, { code: "KeyS", metaKey: true });
h(document.body, { code: "Slash" });
h(maydon, { code: "Slash" });''',
                "out": '''saqlandi
saqlandi
qidiruv''',
                "lines": [(3, "Bosilgan birikmani bitta satrga yig'amiz. `metaKey` — Mac'dagi Cmd, uni ham Ctrl deb hisoblaymiz."), (5, "Maydonga `/` yozilayotgan bo'lsa, qidiruvni **ochmaymiz** — foydalanuvchi yozyapti."), (6, 'Brauzerning o\'z "Sahifani saqlash" oynasi ochilmaydi.'), (18, "Maydon ichida `/` — hech narsa bo'lmadi.")],
            }),
            ('warn', "Maydonga nima yozilganini bilish uchun `keydown` emas, `input` hodisasini ishlating (114): matn sichqoncha bilan qo'yilishi (paste), ovoz bilan aytilishi yoki avtomatik to'ldirilishi mumkin — bunda tugma bosilmaydi."),
            ('summary', ['`keydown`/`keyup`; `key` — belgi, `code` — tugma joyi.', 'Tezkor tugmada `ctrlKey || metaKey`, maydon ichini tekshiring.', '`preventDefault` — brauzer harakatini bekor qilish.', "Matn o'zgarishi uchun `input` hodisasi."]),
        ],
        "exercises": [('Tugma bosilganda chiqadigan hodisa?', ['keydown']), ("Tugmaning tilga bog'liq bo'lmagan nomi qaysi xossada?", ['code', 'e.code']), ('Bosib turilganda qayta kelishini bildiruvchi xossa?', ['repeat'])],
        "quiz": [('Rus tilida Z tugmasi `code`?', ['KeyZ', 'я', 'KeyЯ', 'z'], 'Joyi.'), ("`key` nimaga bog'liq?", ["Til va Shift'ga", 'Hech nimaga', 'Ekranga', 'Vaqtga'], 'Belgi.'), ("Maydon o'zgarishini kuzatish?", ['input', 'keydown', 'keyup', 'keypress'], 'Paste ham bor.'), ('Mac Cmd?', ['metaKey', 'ctrlKey', 'altKey', 'cmdKey'], 'meta.'), ('Maydonda yozayotganda tezkor tugma?', ['Ishlamasligi kerak', 'Doim ishlasin', 'Xato', "Farqi yo'q"], 'target tekshiruvi.')],
    },
    {
        "id": "113.2",
        "title": 'Aylantirish hodisasi',
        "body": [
            ('p', "Sahifa aylantirilganda `scroll` hodisasi **soniyasiga o'nlab marta** chiqadi. Har safar og'ir ish qilinsa, sahifa qotadi. Shuning uchun ishni **siyraklashtiramiz** (throttle)."),
            ("code", {
                "code": '''function siyrak(f, ms) {
  let vaqt = 0;
  return (...a) => {
    const hozir = performance.now();
    if (hozir - vaqt < ms) return;
    vaqt = hozir;
    f(...a);
  };
}

let xom = 0, siyraklangan = 0;
const sanash = siyrak(() => siyraklangan++, 100);
for (let i = 0; i < 10; i++) {
  xom++;
  sanash();
  await new Promise((r) => setTimeout(r, 30));
}
console.log("hodisa:", xom, "| bajarildi kammi:", siyraklangan < xom / 2);''',
                "out": '''hodisa: 10 | bajarildi kammi: true''',
                "lines": [(5, "Oxirgi bajarilishdan beri 100 ms o'tmagan bo'lsa — o'tkazib yuboramiz."), (16, 'Har 30 ms da bitta hodisa: 10 ta hodisadan taxminan 3 tasigina bajariladi.')],
            }),
            ('h', 'Aylantirish foizi'),
            ("code", {
                "files": {'index.html': '''<style>#chiziq { position: fixed; top: 0; left: 0; height: 4px; background: green; }</style>
<div id="chiziq"></div>
<div style="height: 3000px">uzun maqola</div>'''},
                "code": '''const chiziq = document.querySelector("#chiziq");

function yangila() {
  const h = document.documentElement;
  const foiz = Math.round((h.scrollTop / (h.scrollHeight - h.clientHeight)) * 100);
  chiziq.style.width = foiz + "%";
  return foiz;
}
addEventListener("scroll", yangila, { passive: true });

console.log(yangila());
scrollTo(0, 1e6);
console.log(yangila(), chiziq.style.width);''',
                "out": '''0
100 100%''',
                "lines": [(5, "Qancha aylantirildi / eng ko'pi qancha (103–104-mavzular)."), (9, '`passive: true` — aylantirish ishlovchini kutmaydi (109).'), (12, "Juda katta son — brauzer pastgacha tushib to'xtaydi.")],
            }),
            ('h', 'IntersectionObserver — "ko\'rindimi?"'),
            ('p', "Rasm ekranga kirganda yuklash yoki ro'yxat oxiriga yetganda davomini olish uchun `scroll` ni tinglash shart emas. Brauzer o'zi xabar beradi:"),
            ("code", {
                "files": {'index.html': '''<div class="rasm" id="r1" style="height:200px">1</div>
<div style="height:3000px"></div>
<div class="rasm" id="r2" style="height:200px">2</div>
<div style="height:3000px"></div>
<div class="rasm" id="r3" style="height:200px">3</div>
<div style="height:900px"></div>''', '__kutish': '''900'''},
                "code": '''const kuzatuvchi = new IntersectionObserver((yozuvlar) => {
  for (const y of yozuvlar) {
    if (!y.isIntersecting) continue;
    console.log("ko'rindi:", y.target.id);
    kuzatuvchi.unobserve(y.target);
  }
}, { rootMargin: "100px" });

for (const el of document.querySelectorAll(".rasm")) kuzatuvchi.observe(el);
setTimeout(() => document.querySelector("#r3").scrollIntoView(), 200);''',
                "out": '''ko'rindi: r1
ko'rindi: r3''',
                "lines": [(1, 'Kuzatilayotgan elementlar ekranga kirsa/chiqsa, funksiya chaqiriladi.'), (5, "Bir marta kerak edi — kuzatishni to'xtatamiz."), (7, '`rootMargin` — ekranga 100 px qolganda oldindan xabar berish.'), (10, "Uchinchi rasmga o'tdik. Ikkinchisi `scroll` yo'lida bo'lsa ham, sakrab o'tilgani uchun ko'rinmadi.")],
            }),
            ('tip', 'Rasmni kechiktirib yuklash uchun endi hatto JS kerak emas: `<img loading="lazy" src="...">`.'),
            ('summary', ['`scroll` juda tez-tez chiqadi — siyraklashtiring, `passive` yozing.', 'Foiz: `scrollTop / (scrollHeight - clientHeight)`.', '"Ko\'rindimi?" — `IntersectionObserver`.', 'Rasm uchun `loading="lazy"`.']),
        ],
        "exercises": [("Elementning ko'ringanini xabar qiluvchi klass?", ['IntersectionObserver']), ('Rasmni kechiktirib yuklash atributi: `loading="____"`', ['lazy']), ("Ko'rindi-ko'rinmadi xossasi (yozuvda)?", ['isIntersecting'])],
        "quiz": [('Throttle nima?', ['Chaqiruvlarni siyraklashtirish', 'Tezlashtirish', "To'xtatish", 'Kechiktirib bir marta'], "Vaqt oralig'i."), ("`scroll` ishlovchisida og'ir ish?", ['Sahifa qotadi', "Zarari yo'q", 'Tezlashadi', 'Xato'], 'Tez-tez chiqadi.'), ('`unobserve`?', ["Kuzatishni to'xtatadi", "Elementni o'chiradi", 'Yashiradi', 'Qayta boshlaydi'], 'Bir marta.'), ('`rootMargin: "100px"`?', ['Oldinroq xabar', "Tashqi bo'shliq", 'Kattalik', 'Kechikish'], '100 px qolganda.'), ("Cheksiz ro'yxat uchun eng qulay?", ['Oxiridagi elementni kuzatish', 'setInterval', 'mousemove', 'click'], 'Observer.')],
    },
]

HOMEWORK = ["1) `?` bosilganda tezkor tugmalar ro'yxati oynasi, `Escape` da yopilsin.", "2) Cheksiz ro'yxat: oxirgi element ko'rinsa, yana 20 ta qo'shilsin.", '3) O\'qish chizig\'i va "Tepaga" tugmasi (faqat 500 px pastga tushganda).']

EXTRA = [('Tugma joyi?', ['code', 'key', 'char', 'which'], 'Tildan mustaqil.'), ('`scroll` sozlamasi?', ['passive: true', 'once: true', 'capture', 'bubbles'], 'Silliq.'), ('Throttle va debounce farqi?', ['Throttle vaqti-vaqti bilan, debounce tinchigach', 'Bir xil', 'Teskari', 'Farqi nomda'], 'Esda tuting.'), ("Ko'rinishni kuzatish?", ['IntersectionObserver', 'MutationObserver', 'ResizeObserver', 'scroll'], 'Kesishish.'), ('`e.repeat` true?', ['Bosib turibdi', 'Ikki marta bosdi', 'Xato', 'Ikki tugma'], 'Takror.')]
