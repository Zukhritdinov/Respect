"""105-mavzu: Koordinatalar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 105,
    "group": "Brauzer",
    "title": "Koordinatalar",
    "emoji": "🧭",
    "description": "Elementlarni siljitish uchun ikki koordinata tizimi: oynaga nisbatan (clientX/Y, fixed kabi) va hujjatga nisbatan (pageX/Y, absolute kabi). getBoundingClientRect, DOMRect, elementFromPoint va hujjat koordinatalarini hisoblash.",
}

_PAGE = {"index.html": ""}

LESSONS = [
    {
        "id": "105.1",
        "title": "Koordinatalar",
        "body": [
            ('h', 'Ikki koordinata tizimı'),
            ('p', "Ko'pchilık metodlar ikki tizimdan birıda ishlaydı: **oynaga nisbatan** (`clientX/clientY`, `position:fixed` kabı — hisob oynanıng yuqorı chap burchagidan) va **hujjatga nisbatan** (`pageX/pageY`, `position:absolute` kabı — hujjat boshidan). Sahifa **aylantirilsa**, client koordinatalar o'zgaradı, page koordinatalar esa **o'zgarmaydi**."),

            ('h', 'getBoundingClientRect'),
            ('p', "**`elem.getBoundingClientRect()`** — elementnı o'rab turgan to'rtburchakning **oynaga nisbatan** koordinatalarını **DOMRect** obyektı sifatıda qaytaradı: `x`/`y`, `width`/`height`, va qulaylık uchun `top`/`bottom`/`left`/`right`."),
            ("code", {
                "code": '''let elem = document.createElement("div");
document.body.append(elem);
elem.style.cssText = "position:fixed;left:120px;top:60px;width:180px;height:80px";

let r = elem.getBoundingClientRect();
console.log(r.x + ", " + r.y);           // 120, 60 — boshi
console.log(r.width + ", " + r.height);  // 180, 80
console.log(r.right + ", " + r.bottom);  // 300, 140 — x+width, y+height
console.log(r.left === r.x);             // true
console.log(r.top === r.y);              // true

elem.remove();''',
                "out": '''120, 60
180, 80
300, 140
true
true''',
                "files": dict(_PAGE),
            }),

            ('h', 'DOMRect xossaları'),
            ('p', "`x`/`y` va `width`/`height` to'rtburchaknı **to'liq** aniqlaydı. Qolganları — qulaylık uchun: **`left = x`**, **`top = y`**, **`right = x + width`**, **`bottom = y + height`**. Koordinatalar **kasr** (`10.5`) yoki **manfiy** (element oynadan yuqorıga chiqıb ketsa) bo'lιshi mumkın."),
            ("code", {
                "code": '''let elem = document.createElement("div");
document.body.append(elem);
elem.style.cssText = "position:fixed;left:10px;top:20px;width:100px;height:50px";

let r = elem.getBoundingClientRect();
console.log(r.right === r.x + r.width);     // true
console.log(r.bottom === r.y + r.height);   // true
console.log(r.left === r.x, r.top === r.y); // true true

elem.remove();''',
                "out": '''true
true
true true''',
                "files": dict(_PAGE),
            }),
            ('warn', "JS'dagi `right`/`bottom` CSS'dagi `position:fixed` ning `right`/`bottom` idan **farq qiladı**! JS'da barcha koordinatalar **yuqorı chap** burchakdan sanaladi, CSS'da esa `right` — o'ng chetdan masofa."),

            ('h', 'client va page: aylantirιshda farqı'),
            ('p', "Mana tizimlar farqı. `position:absolute` element hujjatda turaptı. Sahifa aylantirilsa, uning **oynaga nisbatan** (`getBoundingClientRect().top`) qiymatı o'zgaradı, lekin **hujjatga nisbatan** (`+ pageYOffset`) qiymatı **o'zgarmaydi**."),
            ("code", {
                "code": '''let tall = document.createElement("div");
tall.style.height = "3000px";
document.body.append(tall);

let elem = document.createElement("div");
elem.style.cssText = "position:absolute;left:0;top:500px;width:10px;height:10px";
document.body.append(elem);

window.scrollTo(0, 0);
console.log(elem.getBoundingClientRect().top);                   // 500 (oyna)
console.log(elem.getBoundingClientRect().top + window.pageYOffset); // 500 (hujjat)

window.scrollTo(0, 200);   // 200px pastga aylantiramiz
console.log(elem.getBoundingClientRect().top);                   // 300 (oyna) — kamaydi
console.log(elem.getBoundingClientRect().top + window.pageYOffset); // 500 (hujjat) — o'sha

window.scrollTo(0, 0);
tall.remove();
elem.remove();''',
                "out": '''500
500
300
500''',
                "files": dict(_PAGE),
            }),
            ('tip', "**`pageY = clientY + pageYOffset`** (aylantirilgan masofa). `getBoundingClientRect` oynaga nisbatan beradı — hujjat koordinatasını olιsh uchun joriy aylantirιshnı qo'shamız."),

            ('h', 'elementFromPoint(x, y)'),
            ('p', "**`document.elementFromPoint(x, y)`** — **oynaga nisbatan** (x, y) nuqtadagi eng **chuqur** (ichma-ich) elementnı qaytaradı. Nuqta oynadan tashqarıda bo'lsa — **`null`**."),
            ("code", {
                "code": '''let box = document.createElement("div");
box.style.cssText = "position:fixed;left:0;top:0;width:200px;height:100px;z-index:99999";
box.innerHTML = '<p id="inner" style="margin:0">matn</p>';
document.body.append(box);

let el = document.elementFromPoint(50, 10);   // (50,10) nuqtadagi element
console.log(el.id);                            // inner — eng chuqur element
console.log(el.tagName);                       // P
console.log(document.elementFromPoint(-10, 10)); // null — oynadan tashqari

box.remove();''',
                "out": '''inner
P
null''',
                "files": dict(_PAGE),
            }),

            ('h', 'Hujjatga nisbatan koordinatalar'),
            ('p', "`getBoundingClientRect` **oynaga** nisbatan beradı. Elementnı **hujjat** bo'ylab joylashtirιsh (`position:absolute`) uchun aylantirιshnı qo'shamız — mana universal **`getCoords`** yordamchısı."),
            ("code", {
                "code": '''let tall = document.createElement("div");
tall.style.height = "3000px";
document.body.append(tall);

let elem = document.createElement("div");
elem.style.cssText = "position:absolute;left:0;top:500px;width:10px;height:10px";
document.body.append(elem);

function getCoords(el) {
  let box = el.getBoundingClientRect();
  return {
    top: box.top + window.pageYOffset,
    left: box.left + window.pageXOffset,
    bottom: box.bottom + window.pageYOffset,
    right: box.right + window.pageXOffset,
  };
}

window.scrollTo(0, 0);
let c = getCoords(elem);
console.log(c.top, c.left, c.bottom, c.right);   // 500 0 510 10

tall.remove();
elem.remove();''',
                "out": "500 0 510 10",
                "files": dict(_PAGE),
            }),

            ('summary', [
                "Ikki tizim: **oynaga nisbatan** (`clientX/Y`, `fixed`) va **hujjatga nisbatan** (`pageX/Y`, `absolute`).",
                "**`getBoundingClientRect()`** — DOMRect (`x`/`y`, `width`/`height`, `top`/`bottom`/`left`/`right`), **oynaga** nisbatan.",
                "`right = x + width`, `bottom = y + height`; koordinatalar kasr yoki manfiy bo'lιshi mumkın.",
                "Aylantirιshda **client** o'zgaradı, **page** (`client + pageYOffset`) **o'zgarmaydi**.",
                "**`elementFromPoint(x, y)`** — nuqtadagi eng chuqur element (tashqarıda `null`); hujjat koordinatası — `rect + pageXOffset/pageYOffset`.",
            ]),
        ],
        "exercises": [
            ("Oynaga nisbatan koordinatalar metodı?", ['getBoundingClientRect']),
            ("Nuqtadagi elementnı topadı?", ['elementFromPoint', 'document.elementFromPoint']),
            ("`fixed` qaysı tizimda?", ['oyna', 'oynaga nisbatan']),
            ("`absolute` qaysı tizimda?", ['hujjat', 'hujjatga nisbatan']),
            ("page = client + ?", ['pageYOffset', 'scrollTop', 'pageXOffset']),
        ],
        "quiz": [
            ("`getBoundingClientRect` qaysı tizim?", ['Oynaga nisbatan', 'Hujjatga', 'CSS', 'Ekran'], "clientX/Y kabı."),
            ("`right` DOMRect'da?", ['x + width', 'O\'ng chetdan', 'Manfiy', 'CSS'], "Yuqorı chapdan."),
            ("Aylantirγanda `clientY`?", ['O\'zgaradı', 'O\'zgarmaydi', 'Xato', 'null'], "pageY — o'sha."),
            ("Aylantirγanda `pageY`?", ['O\'zgarmaydi', 'O\'zgaradı', 'Xato', '0'], "Hujjat boshidan."),
            ("`elementFromPoint` tashqarıda?", ['null', '0', 'body', 'Xato'], "Oynadan tashqarı."),
            ("DOMRect koordinatası kasrmı?", ['Bo\'lιshi mumkın', 'Faqat butun', 'Xato', 'Manfiy emas'], "10.5 normal."),
            ("Hujjat koordinatası?", ['rect + pageYOffset', 'rect', 'client', 'Xato'], "Aylantirιshnı qo'sh."),
            ("`r.left === r.x` (musbat w/h)?", ['true', 'false', 'Xato', 'null'], "Qulaylık xossası."),
        ],
    },
]

HOMEWORK = [
    "1) Elementga `getBoundingClientRect` qo'llab, `x/y/width/height/right/bottom` ni chiqaring.",
    "2) Sahifanı aylantirıb, `client` koordinatasının o'zgarganını, `page` ning o'zgarmaganini tekshiring.",
    "3) `getCoords(elem)` yordamchısı bilan elementnı hujjat bo'ylab joylashtiring.",
]

EXTRA = [
    ("DOMRect ni nima aniqlaydı?", ['x/y + width/height', 'Faqat top', 'CSS', 'id'], "Qolganları hosila."),
    ("Manfiy `top` qachon?", ['Element oynadan yuqorıda', 'Hech', 'Xato', 'Doim'], "Aylantirιsh."),
    ("`elementFromPoint` koordinatası?", ['Oynaga nisbatan', 'Hujjatga', 'CSS', 'Ekran'], "clientX/Y."),
    ("`position:fixed` uchun qaysı koordinata?", ['client (oyna)', 'page (hujjat)', 'CSS right', 'Ekran'], "Oynaga nisbatan."),
    ("`position:absolute` uchun?", ['page (hujjat)', 'client (oyna)', 'fixed', 'Ekran'], "Hujjat boshidan."),
]
