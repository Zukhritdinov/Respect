"""102-mavzu: Stillar va klasslar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 102,
    "group": "Brauzer",
    "title": "Stillar va klasslar",
    "emoji": "🎨",
    "description": "Stillarni JS'dan boshqarish: nega klasslar afzal, className va classList, style xossasi va camelCase, stillarni tiklash, o'lchov birliklari, cssText va getComputedStyle.",
}

_BOX = {"index.html": '<div id="box"></div>'}

LESSONS = [
    {
        "id": "102.1",
        "title": "Stillar va klasslar",
        "body": [
            ('h', 'Klass yoki style?'),
            ('p', "Elementga stil berιshning ikki yo'lı: CSS'da **klass** (`class=\"...\"`) yoki bevosita **`style`** atributı. **Klasslar — doim afzalroq**. `style`'nı faqat klasslar **uddalamagan** holda (masalan, JS'da hisoblangan koordinatalar) ishlating. Bir nechta stilnı birvarakayıga — **`cssText`** (`=` qayta yozadı, `+=` qo'shadı)."),

            ('h', 'className va classList'),
            ('p', "**`elem.className`** — `class` atributının **butun satrı** (berιsh hammasını almashtiradı). **`elem.classList`** — **bitta klass** bilan ishlash uchun obyekt (iteratsiya qilinadı)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="d" class="main page">X</div>';
let d = box.querySelector("#d");

console.log(d.className);              // main page
d.classList.add("article");           // bitta klass qo'shdik
console.log(d.className);              // main page article
console.log([...d.classList].join(",")); // main,page,article''',
                "out": '''main page
main page article
main,page,article''',
                "files": dict(_BOX),
            }),

            ('h', 'classList metodları'),
            ('p', "**`add`/`remove`** — qo'shιsh/o'chirιsh (bir nechta ham); **`toggle`** — yo'q bo'lsa qo'shadı, bor bo'lsa o'chiradı (natijanı `true`/`false` qaytaradı); **`contains`** — bor-yo'qlıgı."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="d">X</div>';
let d = box.querySelector("#d");

d.classList.add("a", "b");               // bir nechtasini
console.log(d.className);                 // a b

d.classList.remove("a");
console.log(d.classList.contains("a"));   // false

console.log(d.classList.toggle("on"));    // true — qo'shildi
console.log(d.classList.toggle("on"));    // false — olindi

d.className = "yangi";                     // butun satrni almashtiradi!
console.log(d.className);                  // yangi''',
                "out": '''a b
false
true
false
yangi''',
                "files": dict(_BOX),
            }),

            ('h', 'style xossası va camelCase'),
            ('p', "**`elem.style`** — `style` atributıga mos obyekt. Bir so'zlı xossalar — xuddı shunday (`style.top`). Ko'p so'zlilar — **camelCase**: `background-color` → **`backgroundColor`**, `z-index` → **`zIndex`**, `border-left-width` → **`borderLeftWidth`**."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="d">X</div>';
let d = box.querySelector("#d");

d.style.backgroundColor = "lightgreen";   // background-color
d.style.borderLeftWidth = "6px";          // border-left-width
d.style.zIndex = "5";                     // z-index

console.log(d.style.backgroundColor);     // lightgreen
console.log(d.style.borderLeftWidth);     // 6px
console.log(d.style.cssText);             // to'liq inline stil''',
                "out": '''lightgreen
6px
background-color: lightgreen; border-left-width: 6px; z-index: 5;''',
                "files": dict(_BOX),
            }),

            ('h', 'Stillarnı tiklash'),
            ('p', "Stilnı **olıb tashlash** uchun `delete` **emas**, balkı **bo'sh satr** bering: `elem.style.display = \"\"`. Shunda brauzer go'yo bu inline stil **umuman bo'lmagandek** CSS'nı qo'llaydı."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="d">X</div>';
let d = box.querySelector("#d");

d.style.display = "none";                  // yashirish
console.log(d.style.display);              // none

d.style.display = "";                      // tiklash (delete emas!)
console.log(JSON.stringify(d.style.display)); // ""''',
                "out": '''none
""''',
                "files": dict(_BOX),
            }),

            ('h', 'O\'lchov birliklarıga e\'tibor'),
            ('p', "Qiymatlarga **o'lchov birligı** qo'shιsh shart: `10` emas, `\"10px\"`. Birliksız qiymat **e'tiborsız** qoldiriladi. Brauzer `margin` kabı qisqa xossanı `marginTop`/`marginLeft` ga **ochıb** beradı."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="d">X</div>';
let d = box.querySelector("#d");

d.style.margin = 20;                       // ishlamaydi — birlik yo'q
console.log(JSON.stringify(d.style.margin)); // "" (e'tiborsiz)

d.style.margin = "20px";                   // endi ishlaydi
console.log(d.style.margin);               // 20px
console.log(d.style.marginTop);            // 20px
console.log(d.style.marginLeft);           // 20px''',
                "out": '''""
20px
20px
20px''',
                "files": dict(_BOX),
            }),

            ('h', 'style CSS-klasslarnı o\'qιmaydi'),
            ('p', "**`elem.style`** faqat **`style` atributı** bilan ishlaydı — CSS-klasslardan kelgan stillarnı **ko'rmaydi**."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<style>#d{color:red;margin-top:5px}</style><div id="d">X</div>';
let d = box.querySelector("#d");

console.log(JSON.stringify(d.style.color));      // "" — style atributi bo'sh
console.log(JSON.stringify(d.style.marginTop));  // ""''',
                "out": '''""
""''',
                "files": dict(_BOX),
            }),

            ('h', 'Hisoblangan stillar: getComputedStyle'),
            ('p', "CSS-klasslar bilan **hisoblangan** stilnı o'qιsh uchun: **`getComputedStyle(element, [pseudo])`**. Natija — `elem.style` kabı, lekin **barcha CSS qoidaları** hisobga olingan, **yakuniy** qiymatlarda (ranglar `rgb(...)`, o'lchamlar `px`)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<style>#d{color:red;padding-left:10px;padding-top:4px}' +
                '#d::before{content:"go"}</style><div id="d">X</div>';
let d = box.querySelector("#d");

let cs = getComputedStyle(d);
console.log(cs.color);          // rgb(255, 0, 0) — yakuniy
console.log(cs.paddingLeft);    // 10px
console.log(cs.paddingTop);     // 4px

// psevdo-element:
console.log(getComputedStyle(d, "::before").content);   // "go"''',
                "out": '''rgb(255, 0, 0)
10px
4px
"go"''',
                "files": dict(_BOX),
            }),

            ('warn', "**`getComputedStyle`** da **aniq** xossanı so'rang (`paddingLeft`), **qisqartirilganı** (`padding`) emas — natija har brauzerda har xil bo'lιshi mumkın. Bundan tashqarı, **`:visited`** havolalar stilı maxfiylık uchun JS'dan **yashirilgan**."),

            ('summary', [
                "**Klasslar afzal**; `style` — faqat klasslar uddalamaganda (dinamık qiymatlar).",
                "**`className`** — butun satr; **`classList`** — bitta klass (`add`/`remove`/`toggle`/`contains`, iteratsiya).",
                "**`style`** camelCase (`backgroundColor`); tiklash — **bo'sh satr** (`delete` emas); qiymatga **birlik** (`\"20px\"`).",
                "**`style`** CSS-klasslarnı o'qιmaydi; buning uchun **`getComputedStyle(el)`** (yakuniy qiymatlar).",
                "`getComputedStyle`da **aniq** xossanı so'rang; `:visited` yashirilgan.",
            ]),
        ],
        "exercises": [
            ("Butun klass satrı?", ['className']),
            ("Bitta klass qo'shadı?", ['classList.add', 'add']),
            ("Bor bo'lsa o'chiradı, yo'q bo'lsa qo'shadı?", ['toggle', 'classList.toggle']),
            ("background-color camelCase'da?", ['backgroundColor']),
            ("Hisoblangan stilnı o'qιydi?", ['getComputedStyle']),
        ],
        "quiz": [
            ("Stil berιshda nima afzal?", ['Klass', 'style', 'cssText', 'id'], "Moslashuvchan."),
            ("`className = \"x\"`?", ['Butun satrnı almashtiradı', 'Qo\'shadı', 'Xato', 'toggle'], "classList — bitta."),
            ("`classList.toggle` qaytaradı?", ['true/false', 'Klass', 'Xato', 'null'], "Qo'shildımı."),
            ("`z-index` style'da?", ['zIndex', 'z-index', 'zindex', 'ZIndex'], "camelCase."),
            ("Stilnı tiklash?", ['Bo\'sh satr', 'delete', 'null', 'undefined'], "style.x = \"\"."),
            ("`style.margin = 20`?", ['E\'tiborsız (birliksız)', 'Ishlaydı', 'Xato', '20px'], "\"20px\" kerak."),
            ("`style` CSS-klassnı o'qιydimi?", ['Yo\'q', 'Ha', 'Ba\'zan', 'Xato'], "getComputedStyle kerak."),
            ("`getComputedStyle(el).color`?", ['rgb(...) yakuniy', 'red', 'Bo\'sh', 'Xato'], "Yakuniy qiymat."),
        ],
    },
]

HOMEWORK = [
    "1) `classList.add/remove/toggle` bilan klasslarnı boshqarıb, `contains` bilan tekshiring.",
    "2) `style.backgroundColor` va `style.cssText` bilan stil berıb, natijanı o'qing.",
    "3) `<style>` qoidasını `getComputedStyle` bilan o'qıb, `style` bilan solishtiring.",
]

EXTRA = [
    ("`cssText` `=` bilan?", ['Hammasını qayta yozadı', 'Qo\'shadı', 'Xato', 'O\'qιydi'], "+= qo'shadı."),
    ("`classList` iteratsiya?", ['Ha (for..of)', 'Yo\'q', 'Faqat massiv', 'Xato'], "Klasslarnı sanaydı."),
    ("Nega `delete style.x` emas?", ['Bo\'sh satr beramız', 'delete ishlaydı', 'Xato', 'Ikkalası'], "style.x = \"\"."),
    ("`getComputedStyle`da `padding` so'rash?", ['Natija kafolatsız', 'Aniq', 'Xato', 'px'], "Aniq xossa yaxshı."),
    (":visited stilı?", ['JS\'dan yashirilgan', 'O\'qιladı', 'Xato', 'rgb'], "Maxfiylık."),
]
