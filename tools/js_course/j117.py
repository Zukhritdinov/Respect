"""117-mavzu: O'zgarishlarni kuzatish va belgilash.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 117,
    "group": "Yuklanish va kuzatish",
    "title": "O'zgarishlarni kuzatish va belgilash",
    "emoji": "🔍",
    "description": "MutationObserver, ResizeObserver; Range va Selection: foydalanuvchi belgilagan matn."
}

LESSONS = [
    {
        "id": "117.1",
        "title": 'MutationObserver va ResizeObserver',
        "body": [
            ('p', "Ba'zan DOM'ni **boshqa** kod o'zgartiradi (kutubxona, kengaytma) va biz buni bilishimiz kerak. Har soniyada tekshirish o'rniga `MutationObserver` ishlatiladi."),
            ('life', 'Omborda qorovul har kuni hamma narsani qayta sanamaydi — eshikdagi kamera nima kirib-chiqqanini yozib boradi.'),
            ("code", {
                "files": {'index.html': '''<ul id="royxat" data-holat="eski"><li>Non</li></ul>'''},
                "code": '''const el = document.querySelector("#royxat");
const kuzat = new MutationObserver((yozuvlar) => {
  for (const y of yozuvlar) {
    if (y.type === "childList") console.log("qo'shildi:", y.addedNodes.length, "olindi:", y.removedNodes.length);
    if (y.type === "attributes") console.log("atribut:", y.attributeName, y.oldValue, "->", y.target.getAttribute(y.attributeName));
    if (y.type === "characterData") console.log("matn:", y.target.data);
  }
});
kuzat.observe(el, { childList: true, subtree: true, attributes: true, attributeOldValue: true, characterData: true });

el.append(document.createElement("li"));
el.dataset.holat = "yangi";
el.firstElementChild.firstChild.data = "Choy";
console.log("sinxron qism tugadi");
setTimeout(() => {
  kuzat.disconnect();
  el.append("kuzatilmaydi");
}, 50);''',
                "out": '''sinxron qism tugadi
qo'shildi: 1 olindi: 0
atribut: data-holat eski -> yangi
matn: Choy''',
                "lines": [(9, 'Nimani kuzatish: `childList` — bolalar, `subtree` — ichma-ich hammasi, `attributes`, `characterData` — matn.'), (14, "Xabar **keyinroq** — mikrovazifa sifatida keladi (79-mavzu). Uchala o'zgarish bitta chaqiruvda yetib keldi."), (16, "`disconnect` — kuzatishni tugatish. Kerak bo'lmaganda unutmang.")],
            }),
            ('h', "O'lcham o'zgarishi: ResizeObserver"),
            ("code", {
                "files": {'index.html': '''<div style="width: 300px">quti</div>'''},
                "code": '''const quti = document.querySelector("div");
const kuzat = new ResizeObserver(([y]) => {
  const en = Math.round(y.contentRect.width);
  quti.className = en < 200 ? "tor" : "keng";
  console.log(en, quti.className);
});
kuzat.observe(quti);

setTimeout(() => (quti.style.width = "120px"), 100);''',
                "out": '''300 keng
120 tor''',
                "lines": [(2, "Element o'lchami **har qanday sababdan** o'zgarsa, chaqiriladi: oyna, matn, CSS. `window` ning `resize` hodisasi faqat oyna uchun."), (4, "Ekranga emas, qutining o'z eniga qarab ko'rinish. CSS'dagi `@container` ham shu ishni qiladi."), (7, "Kuzatish boshlanishi bilan bir marta chaqiriladi — boshlang'ich o'lcham.")],
            }),
            ('summary', ["`MutationObserver` — DOM o'zgarishi; mikrovazifada, to'plab keladi.", '`observe` sozlamalari: childList, subtree, attributes, characterData.', "`ResizeObserver` — element o'lchami.", "Keraksiz bo'lsa `disconnect()`."]),
        ],
        "exercises": [("DOM o'zgarishini kuzatuvchi klass?", ['MutationObserver']), ("Element o'lchamini kuzatuvchi klass?", ['ResizeObserver']), ("Kuzatishni to'xtatish metodi?", ['disconnect', 'disconnect()'])],
        "quiz": [('MutationObserver qachon chaqiriladi?', ["Mikrovazifada, to'plab", 'Darrov sinxron', '1 soniyada', 'Yuklanganda'], 'Keyinroq.'), ('Ichma-ich bolalarni ham kuzatish?', ['subtree: true', 'childList', 'deep', 'all'], 'subtree.'), ('Eski qiymatni olish?', ['attributeOldValue: true', 'oldValue: true', 'history', 'Mumkin emas'], 'Sozlama.'), ('`resize` hodisasi nimaga?', ['Faqat oynaga', 'Har elementga', 'Rasmga', 'Shriftga'], 'window.'), ('Kuzatuvchi boshlanganda ResizeObserver?', ['Bir marta chaqiriladi', 'Chaqirilmaydi', 'Xato', 'Ikki marta'], "Boshlang'ich.")],
    },
    {
        "id": "117.2",
        "title": 'Selection va Range',
        "body": [
            ('p', '**Range** — hujjatning bir bo\'lagi: qayerdan qayergacha. **Selection** — foydalanuvchi hozir belgilab turgan bo\'lak. Matn muharriri, "iqtibos keltirish" tugmasi shunga tayanadi.'),
            ("code", {
                "files": {'index.html': '''<p>Salom <b>dunyo</b>!</p>'''},
                "code": '''const p = document.querySelector("p");
const r = new Range();
r.setStart(p.firstChild, 0);
r.setEnd(p.firstChild, 5);
console.log(r.toString(), r.collapsed);

const s = getSelection();
s.removeAllRanges();
s.addRange(r);
console.log("belgilandi:", s.toString(), s.rangeCount);

r.surroundContents(document.createElement("mark"));
console.log(p.innerHTML);''',
                "out": '''Salom false
belgilandi: Salom 1
<mark>Salom</mark> <b>dunyo</b>!''',
                "lines": [(3, "Boshi: qaysi **tugun** va undagi o'rin. Matn tugunida o'rin — belgi raqami."), (5, "`collapsed` — boshi va oxiri bir joydami (bo'sh bo'lakmi)."), (9, "Bo'lakni foydalanuvchi belgilagandek qilib ko'rsatamiz."), (12, "Bo'lakni yangi element bilan o'raymiz. Bo'lak element chegarasini kesib o'tsa, xato bo'ladi.")],
            }),
            ('h', 'Maydon ichidagi belgilash'),
            ("code", {
                "files": {'index.html': '''<textarea>salom dunyo</textarea>'''},
                "code": '''const t = document.querySelector("textarea");

function ora(t, boshi, oxiri) {
  const { selectionStart: a, selectionEnd: b } = t;
  const tanlangan = t.value.slice(a, b);
  t.setRangeText(boshi + tanlangan + oxiri, a, b, "select");
  t.focus();
}

t.setSelectionRange(6, 11);
ora(t, "**", "**");
console.log(t.value, "|", t.value.slice(t.selectionStart, t.selectionEnd));''',
                "out": '''salom **dunyo** | **dunyo**''',
                "lines": [(4, '`input` va `textarea` uchun `getSelection` emas, `selectionStart`/`selectionEnd`.'), (6, 'Belgilangan qismni almashtiradi; `"select"` — yangi matn belgilangan holda qoladi.'), (10, '6-belgidan 11-gacha belgilaymiz: "dunyo". Markdown muharririning "qalin" tugmasi shunday ishlaydi.')],
            }),
            ('h', 'Nusxa olish: clipboard'),
            ("code", {
                "files": {'index.html': ''''''},
                "code": '''async function nusxa(matn) {
  try {
    await navigator.clipboard.writeText(matn);
    return "nusxa olindi";
  } catch (x) {
    return "ruxsat yo'q: " + x.name;
  }
}
nusxa("salom").then(console.log);''',
                "out": '''ruxsat yo'q: NotAllowedError''',
                "lines": [(3, 'Faqat xavfsiz sahifada (HTTPS yoki localhost) va odatda foydalanuvchi bosgandan keyin ishlaydi.'), (6, 'Bizning oynasiz sinov brauzerida sahifa fokusda emas — ruxsat berilmadi. Shuning uchun `catch` **shart**; saytda tugma bosilganda ishlaydi.')],
            }),
            ('summary', ["`Range` — bo'lak, `getSelection()` — foydalanuvchi belgilagani.", "`surroundContents` — o'rash.", 'Maydonda `selectionStart/End`, `setRangeText`.', "`navigator.clipboard.writeText` — ruxsat bo'lmasligi mumkin."]),
        ],
        "exercises": [('Foydalanuvchi belgilagan matnni beruvchi funksiya?', ['getSelection', 'getSelection()', 'window.getSelection()']), ('Maydondagi belgilash boshi xossasi?', ['selectionStart']), ('Buferga yozuvchi metod: `navigator.clipboard.____`', ['writeText', 'writeText()'])],
        "quiz": [('Range nima?', ["Hujjat bo'lagi", "Son oralig'i", 'Slayder', 'Massiv'], 'Boshi-oxiri.'), ("Matn tugunida o'rin?", ['Belgi raqami', 'Piksel', 'Bola raqami', 'Foiz'], 'Belgi.'), ('`textarea` belgilanganini olish?', ['selectionStart/End', 'getSelection', 'Range', 'innerText'], 'Maxsus.'), ('clipboard qayerda ishlaydi?', ['HTTPS/localhost', 'Hamma joyda', 'Faqat HTTP', 'Faqat fayl'], 'Xavfsiz sahifa.'), ('`collapsed: true`?', ["Bo'sh bo'lak", 'Yashirin', 'Butun hujjat', 'Xato'], 'Boshi = oxiri.')],
    },
]

HOMEWORK = ['1) Maqolada matn belgilanganda kichik "Iqtibos olish" tugmasi chiqsin (belgilangan joy yonida).', "2) Markdown muharriri: qalin, yotiq, havola tugmalari + jonli ko'rinish.", '3) `MutationObserver` bilan: sahifaga qo\'shilgan har `<pre>` ga avtomatik "Nusxa" tugmasi.']

EXTRA = [('DOM kuzatuvchisi?', ['MutationObserver', 'Proxy', 'EventTarget', 'setInterval'], "O'zgarish."), ("Element o'lchami?", ['ResizeObserver', 'resize', 'scroll', 'load'], 'Kuzatuvchi.'), ('Belgilangan matn?', ['getSelection().toString()', 'document.text', 'selected()', 'window.copy'], 'Satr.'), ('`subtree`?', ['Ichma-ich ham', "Faqat o'zi", 'Ota', "Qo'shni"], 'Pastga.'), ('Nusxa olish xatosi?', ['catch bilan ushlash', "E'tiborsiz", 'alert shart', 'reload'], 'Ruxsat.')]
