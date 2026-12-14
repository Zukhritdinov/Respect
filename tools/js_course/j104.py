"""104-mavzu: Oyna o'lchamlari va aylantirish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 104,
    "group": "Brauzer",
    "title": "Oyna o'lchamlari va aylantirish",
    "emoji": "🪟",
    "description": "Brauzer oynasi va hujjatning o'lchamlari: documentElement.clientWidth/Height, window.innerWidth/Height, hujjatning to'liq balandligi, pageXOffset/pageYOffset, scrollTo, scrollBy, scrollIntoView va aylantirishni taqiqlash.",
}

_PAGE = {"index.html": ""}

LESSONS = [
    {
        "id": "104.1",
        "title": "Oyna o'lchamlari va aylantirish",
        "body": [
            ('h', 'Oynaning kengligı/balandligı'),
            ('p', "Ko'rinadıgan soha o'lchamı uchun **`document.documentElement.clientWidth/clientHeight`** (ildız element — `<html>`). **`window.innerWidth/innerHeight`** ham bor, lekin ular **scrollbarnı ham** qo'shıb sanaydı. Chizιsh/joylashtirιsh uchun odatda **`clientWidth/Height`** kerak (scrollbarsız, mavjud joy)."),
            ("code", {
                "code": '''console.log(typeof document.documentElement.clientWidth);    // number
console.log(typeof document.documentElement.clientHeight);   // number

// innerWidth scrollbarni ham sanaydi, shuning uchun >= clientWidth:
console.log(window.innerWidth >= document.documentElement.clientWidth);  // true''',
                "out": '''number
number
true''',
                "files": dict(_PAGE),
            }),
            ('warn', "**`<!DOCTYPE HTML>`** shart! Usız yuqorı darajadagı geometrik xossalar **g'alatı** ishlashi mumkın. Zamonaviy HTML'da doim DOCTYPE ko'rsating."),

            ('h', 'Hujjatning to\'liq balandligı'),
            ('p', "Hujjatning **aylantiriladıgan qism bilan** to'liq balandligını ishonchli olιsh uchun bir nechta xossanıng **maksimumı** olinadı (brauzerlar orasidagı eski nomuvofiqlıklar sabablı)."),
            ("code", {
                "code": '''// uzun tarkib qo'shamiz
let tall = document.createElement("div");
tall.style.height = "5000px";
document.body.append(tall);

let fullHeight = Math.max(
  document.body.scrollHeight, document.documentElement.scrollHeight,
  document.body.offsetHeight, document.documentElement.offsetHeight,
  document.body.clientHeight, document.documentElement.clientHeight
);

console.log(fullHeight >= 5000);                                      // true
console.log(fullHeight > document.documentElement.clientHeight);     // true

tall.remove();''',
                "out": '''true
true''',
                "files": dict(_PAGE),
            }),

            ('h', 'Joriy aylantirιshnı olιsh'),
            ('p', "Sahifanıng joriy aylantirιsh holatı: **`window.pageYOffset`** (yuqoridan) va **`window.pageXOffset`** (chapdan) — **faqat o'qιsh** uchun. **`window.scrollY`/`scrollX`** — ularning sinonimları."),
            ("code", {
                "code": '''let tall = document.createElement("div");
tall.style.height = "5000px";
document.body.append(tall);

window.scrollTo(0, 300);   // misol uchun aylantiramiz

console.log(window.pageYOffset);                   // 300
console.log(window.pageXOffset);                   // 0
console.log(window.scrollY === window.pageYOffset); // true — sinonim

window.scrollTo(0, 0);
tall.remove();''',
                "out": '''300
0
true''',
                "files": dict(_PAGE),
            }),

            ('h', 'Aylantirιsh: scrollTo, scrollBy'),
            ('p', "**`window.scrollBy(x, y)`** — joriy holatga **nisbatan** aylantiradı. **`window.scrollTo(pageX, pageY)`** — **absolyut** koordinataga (boshıga: `scrollTo(0, 0)`). Ikkalası `{top, left, behavior: \"smooth\"}` obyektını ham qabul qiladı."),
            ("code", {
                "code": '''let tall = document.createElement("div");
tall.style.height = "5000px";
document.body.append(tall);

window.scrollTo(0, 0);
console.log(window.pageYOffset);   // 0

window.scrollBy(0, 200);           // nisbiy: +200
console.log(window.pageYOffset);   // 200

window.scrollBy(0, 100);           // yana +100
console.log(window.pageYOffset);   // 300

window.scrollTo(0, 50);            // absolyut: 50
console.log(window.pageYOffset);   // 50

window.scrollTo(0, 0);
tall.remove();''',
                "out": '''0
200
300
50''',
                "files": dict(_PAGE),
            }),
            ('warn', "Sahifanı JS'dan aylantirιsh uchun DOM **to'liq qurilgan** bo'lιshi kerak. `<head>` dagı skriptdan aylantirιsh **ishlamaydi**."),

            ('h', 'scrollIntoView'),
            ('p', "**`elem.scrollIntoView(top)`** — sahifanı `elem` ko'rinadıgan bo'ladıgan qilıb aylantiradı. `top=true` (standart) — elem **yuqorıda**, `top=false` — **pastda**. `{behavior, block, inline}` obyektı ham mumkın."),
            ("code", {
                "code": '''let tall = document.createElement("div");
tall.style.height = "5000px";
let target = document.createElement("div");
target.style.height = "50px";
document.body.append(tall);
document.body.append(target);   // pastda, ekrandan tashqarida

window.scrollTo(0, 0);
console.log(window.pageYOffset);       // 0

target.scrollIntoView();                // targetni ko'rinadigan qilamiz
console.log(window.pageYOffset > 0);   // true — pastga aylantirdi

window.scrollTo(0, 0);
tall.remove();
target.remove();''',
                "out": '''0
true''',
                "files": dict(_PAGE),
            }),

            ('h', 'Aylantirιshnı taqiqlash'),
            ('p', "Aylantirιshnı **to'xtatιsh** uchun **`document.body.style.overflow = \"hidden\"`**. Tiklash — bo'sh satr. (Masalan modal oyna ochilganda foydalı.)"),
            ("code", {
                "code": '''console.log(JSON.stringify(document.body.style.overflow));   // "" — taqiq yo'q

document.body.style.overflow = "hidden";                     // aylantirishni to'xtat
console.log(document.body.style.overflow);                   // hidden

document.body.style.overflow = "";                           // tikla
console.log(JSON.stringify(document.body.style.overflow));   // ""''',
                "out": '''""
hidden
""''',
                "files": dict(_PAGE),
            }),

            ('summary', [
                "Oyna o'lchamı: **`documentElement.clientWidth/Height`** (scrollbarsız, afzal); `innerWidth/Height` — scrollbar bilan.",
                "Hujjatning to'liq balandligı — bir nechta xossanıng **`Math.max`**'ı.",
                "Joriy aylantirιsh: **`pageYOffset`/`pageXOffset`** (= `scrollY`/`scrollX`), faqat o'qιsh.",
                "Aylantirιsh: **`scrollBy(x,y)`** (nisbiy), **`scrollTo(x,y)`** (absolyut), **`scrollIntoView`**; `behavior:\"smooth\"` — silliq.",
                "Aylantirιshnı taqiqlash: **`body.style.overflow = \"hidden\"`**; `<!DOCTYPE HTML>` shart.",
            ]),
        ],
        "exercises": [
            ("Ko'rinadıgan kenglik (scrollbarsız)?", ['documentElement.clientWidth', 'clientWidth']),
            ("Yuqoridan joriy aylantirιsh?", ['pageYOffset', 'window.pageYOffset', 'scrollY']),
            ("Nisbiy aylantirιsh metodı?", ['scrollBy', 'window.scrollBy']),
            ("Absolyut aylantirιsh metodı?", ['scrollTo', 'window.scrollTo']),
            ("Elementnı ko'rinadıgan qiladı?", ['scrollIntoView']),
        ],
        "quiz": [
            ("Mavjud kenglik uchun qaysı?", ['clientWidth', 'innerWidth', 'scrollWidth', 'offsetWidth'], "Scrollbarsız."),
            ("`innerWidth` scrollbarnı?", ['Sanaydı', 'Sanamaydi', 'Xato', 'Ba\'zan'], "clientWidth — yo'q."),
            ("`pageYOffset` yozιsh mumkınmı?", ['Yo\'q (o\'qιsh)', 'Ha', 'Ba\'zan', 'Xato'], "scrollTo bilan."),
            ("`scrollBy(0, 10)`?", ['Joriyga nisbatan +10', 'Absolyut 10', 'Xato', 'Boshıga'], "Nisbiy."),
            ("`scrollTo(0, 0)`?", ['Boshıga', 'Oxirıga', '+0', 'Xato'], "Absolyut."),
            ("`scrollY` va `pageYOffset`?", ['Sinonim', 'Har xil', 'Xato', 'Biri yozιsh'], "Bir xil."),
            ("Aylantirιshnı taqiqlash?", ['overflow = hidden', 'display none', 'scrollTo', 'Xato'], "body'da."),
            ("DOCTYPE bo'lmasa?", ['Geometriya g\'alatı', 'Hech', 'Xato', 'Tez'], "Doim ko'rsating."),
        ],
    },
]

HOMEWORK = [
    "1) `documentElement.clientWidth` va `window.innerWidth` ni solishtiring.",
    "2) `scrollBy` va `scrollTo` bilan sahifanı aylantirιb, `pageYOffset` ni kuzating.",
    "3) `overflow:hidden` bilan aylantirιshnı taqiqlab, keyın tiklang.",
]

EXTRA = [
    ("`documentElement` qaysı tegga mos?", ['<html>', '<body>', '<head>', 'window'], "Ildız."),
    ("To'liq balandlık uchun nega `Math.max`?", ['Brauzer nomuvofiqlıkları', 'Tez', 'Xato', 'Aniqlık'], "Eski xatolar."),
    ("`scrollIntoView(false)`?", ['Elem pastda', 'Elem yuqorıda', 'Xato', 'Markazda'], "true — yuqorıda."),
    ("`behavior: \"smooth\"`?", ['Silliq aylantirιsh', 'Bir zumda', 'Xato', 'Taqiq'], "instant — zumda."),
    ("Head skriptidan aylantirιsh?", ['Ishlamaydi (DOM yo\'q)', 'Ishlaydı', 'Xato', 'Silliq'], "DOM qurilgan bo'lsin."),
]
