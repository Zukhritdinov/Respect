"""108-mavzu: Hodisa delegatsiyasi.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 108,
    "group": "Hodisalar",
    "title": "Hodisa delegatsiyasi",
    "emoji": "📮",
    "description": "Ko'p elementga bitta ishlovchi: target, closest, matches, dinamik elementlar va data-* harakatlar."
}

LESSONS = [
    {
        "id": "108.1",
        "title": "Bitta ishlovchi — ko'p element",
        "body": [
            ('p', "100 qatorli ro'yxatning har tugmasiga alohida ishlovchi qo'yish shart emas. Hodisa ko'tariladi (107) — demak **otaga bitta** ishlovchi qo'yib, `target` ga qarab kim bosilganini bilamiz. Bu **delegatsiya**."),
            ('life', "Katta uyda har xonaga alohida qo'ng'iroq o'rnatilmaydi. Bitta qorovul kim kelganini ko'rib, kerakli xonaga xabar beradi."),
            ("code", {
                "files": {'index.html': '''<ul>
  <li data-id="1">Non <button data-amal="tanla"><b>✓</b></button></li>
  <li data-id="2">Sut <button data-amal="ochir">x</button></li>
</ul>'''},
                "code": '''const royxat = document.querySelector("ul");

royxat.addEventListener("click", (e) => {
  const tugma = e.target.closest("button");
  if (!tugma) return;
  const li = tugma.closest("li");
  console.log(tugma.dataset.amal, li.dataset.id);
  if (tugma.dataset.amal === "ochir") li.remove();
});

royxat.querySelector('[data-id="1"] b').click();
royxat.insertAdjacentHTML("beforeend", '<li data-id="3">Choy <button data-amal="ochir">x</button></li>');
royxat.querySelector('[data-id="3"] button').click();
royxat.querySelector("li").click();
console.log(royxat.children.length);''',
                "out": '''tanla 1
ochir 3
2''',
                "lines": [(4, "`target` tugmaning **ichidagi** `<b>` bo'lishi mumkin. `closest` yuqoriga qarab birinchi mosini topadi."), (5, 'Tugmadan boshqa joy bosilgan — chiqib ketamiz.'), (7, "`data-amal` va `data-id` — HTML'dagi ma'lumot (100-mavzu), `dataset` orqali o'qiladi."), (12, "Keyin qo'shilgan elementga ishlovchi qo'yish **shart emas** — ota tinglab turibdi."), (14, "Matnning o'zi bosildi: tugma emas, hech narsa bo'lmadi.")],
            }),
            ('h', 'Harakatlar menyusi: data-* bilan'),
            ("code", {
                "files": {'index.html': '''<div id="menyu">
  <button data-amal="saqla">Saqla</button>
  <button data-amal="yukla">Yukla</button>
  <button data-amal="constructor">?</button>
</div>'''},
                "code": '''class Menyu {
  constructor(el) {
    el.addEventListener("click", (e) => {
      const amal = e.target.closest("[data-amal]")?.dataset.amal;
      if (amal && Menyu.AMALLAR.has(amal)) this[amal]();
    });
  }

  static AMALLAR = new Set(["saqla", "yukla"]);

  saqla() {
    console.log("saqlandi");
  }

  yukla() {
    console.log("yuklandi");
  }
}

const el = document.querySelector("#menyu");
new Menyu(el);
for (const t of el.children) t.click();''',
                "out": '''saqlandi
yuklandi''',
                "lines": [(4, "`?.` — bosilgan joyda `data-amal` bo'lmasa, `undefined`."), (5, 'Ruxsat etilganlar ro\'yxati: busiz kimdir `data-amal="constructor"` yozsa, kutilmagan metod chaqirilardi.'), (22, "Uchinchi tugma ro'yxatda yo'q — e'tiborsiz qoldi. Yangi tugma qo'shish uchun JS yozish shart emas: faqat metod va HTML.")],
            }),
            ('table', [['Foydasi', 'Kamchiligi'], ['Kam xotira, kam kod', "Hodisa ko'tarilishi shart"], ["Keyin qo'shilgan elementlar ham ishlaydi", "Ichkarida `stopPropagation` bo'lsa ishlamaydi"], ["HTML'ni `innerHTML` bilan yangilash oson", "Har bosishda qo'shimcha tekshiruv (sezilmaydi)"]]),
            ('summary', ['Otaga bitta ishlovchi; kim bosilgani — `e.target.closest(selektor)`.', "Keyin qo'shilgan elementlar ham ishlaydi.", '`data-*` + metodlar — HTML boshqaradigan harakatlar.', "Ruxsat etilgan harakatlar ro'yxatini tekshiring."]),
        ],
        "exercises": [('Yuqoriga qarab mos elementni topuvchi metod?', ['closest', 'closest()']), ("`data-id` atributini JS'da o'qish: `el.____.id`", ['dataset']), ("Ko'p elementga bitta ishlovchi usulining nomi?", ['delegatsiya', 'delegation', 'hodisa delegatsiyasi'])],
        "quiz": [('Nega `target` emas, `closest`?', ['Tugma ichidagi element bosilishi mumkin', 'Tezroq', 'Majburiy', "target yo'q"], '<b> misoli.'), ("Keyin qo'shilgan tugma?", ["O'zi ishlaydi", 'Ishlovchi kerak', 'Ishlamaydi', 'Xato'], 'Ota tinglaydi.'), ('`closest` topa olmasa?', ['null', 'Xato', 'document', 'undefined'], 'Tekshiring.'), ("Harakatlar ro'yxati (Set) nega?", ['Kutilmagan metod chaqirilmasin', 'Tezlik', 'Tartib', 'Majburiy'], 'Xavfsizlik.'), ('Delegatsiya nimaga tayanadi?', ["Ko'tarilishga", "Capture'ga", "Timer'ga", "CSS'ga"], '107.'), ('`li.remove()`?', ["Elementni o'chiradi", 'Yashiradi', "Matnni o'chiradi", 'Xato'], "DOM'dan.")],
    },
]

HOMEWORK = ["1) Vazifalar ro'yxati: qo'shish, bajarildi, o'chirish — bitta ishlovchi bilan.", '2) Jadval ustuni sarlavhasini bossangiz, o\'sha ustun bo\'yicha saralansin (`data-tur="son"`).', "3) Daraxt menyu: sarlavha bosilsa bolalari yashirinsin/ko'rinsin."]

EXTRA = [('Delegatsiya ishlovchisi qayerda?', ['Umumiy otada', 'Har elementda', "document.head'da", "CSS'da"], 'Bitta.'), ('`e.target.closest("li")`?', ["Eng yaqin li ota (yoki o'zi)", 'Birinchi li', 'Oxirgi li', 'Bolasi'], 'Yuqoriga.'), ('`dataset.amal` qaysi atribut?', ['data-amal', 'amal', 'dataset-amal', 'id'], 'data-*.'), ('Delegatsiya `focus` bilan?', ['focusin kerak', 'Ishlaydi', 'Xato', 'click kerak'], "Ko'tarilmaydi."), ('Asosiy foyda?', ['Dinamik elementlar', 'Animatsiya', 'Xavfsizlik', 'SEO'], 'Yangi elementlar.')]
