"""41-mavzu: Brauzerda debug qilish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 41,
    "group": "Fundamental",
    "title": "Brauzerda debug qilish",
    "emoji": "🐞",
    "description": "Xatolarni topish va tuzatish: Chrome DevTools Sources paneli, to'xtash nuqtalari (breakpoints) va shartli nuqtalar, debugger buyrug'i, Watch/Call Stack/Scope, qadamma-qadam bajarish va console.log bilan logging.",
}

LESSONS = [
    {
        "id": "41.1",
        "title": "Brauzerda debug qilish",
        "body": [
            ('h', 'Debug nima?'),
            ('p', "**Debug** — skriptdagi xatolarni topish va tuzatish jarayoni. Zamonaviy brauzerlar **debug vositalari** (DevTools) bilan keladि — kodda nima bo'layotganini **qadamma-qadam** kuzatish imkonini beradি. Biz **Chrome** dan foydalanamiz (F12 yoki Mac'da Cmd+Opt+I bilan ochiladi)."),

            ('h', '«Sources» paneli'),
            ('p', "Chrome DevTools'da **Sources** paneli uch zonadan iborat: **File Navigator** (sahifa fayllari — HTML, JS, CSS, rasmlar), **Code Editor** (manba kodi), **JavaScript Debugging** (debug paneli). Fayllar ro'yxatidan kerakli `.js` faylni tanlab, kodni ko'rish mumkin."),

            ('h', "Konsol — console.log bilan logging"),
            ('p', "**Esc** bilan pastda **Konsol** ochiladi: u yerda buyruqlar yozib, `Enter` bilan bajarish mumkin (`1+2` → `3`). Kodimizdan konsolga chiqarish uchun **`console.log`** ishlatiladi. Logging to'g'ri tuzilgan bo'lsa, kodda nima bo'layotganini **debuggersiz** ham tushunish mumkin."),
            ("code", {
                "code": '''for (let i = 0; i < 5; i++) {
  console.log("qiymat,", i);
}''',
                "out": '''qiymat, 0
qiymat, 1
qiymat, 2
qiymat, 3
qiymat, 4''',
            }),

            ('h', "To'xtash nuqtalari (breakpoints)"),
            ('p', "**To'xtash nuqtasi** (breakpoint) — DevTools JavaScript bajarilishini **avtomatik to'xtatadigan** joy. Qo'yish: Sources panelida `.js` fayldagi **qator raqamiga** bosing (kodga emas). To'xtaganda o'zgaruvchilar qiymatini ko'rish, konsolda buyruqlar bajarish mumkin. **Shartli to'xtash nuqtasi** (qator raqamiga o'ng tugma) — faqat ifoda rost bo'lgan paytda to'xtaydi (masalan faqat `i == 3` da)."),

            ('h', "debugger buyrug'i"),
            ('p', "Kod bajarilishini to'g'ridan-to'g'ri **koddan** `debugger;` buyrug'i bilan to'xtatish mumkin — u faqat DevTools **ochiq** bo'lsa ishlaydি, aks holda e'tiborsiz qoldiriladi."),
            ("code", {
                "run": False,
                "code": '''function hello(name) {
  let phrase = `Salom, ${name}!`;
  debugger;   // DevTools ochiq bo'lsa, dvigatel shu yerda to'xtaydi
  say(phrase);
}''',
                "out": "// DevTools ochiq bo'lmasa - e'tiborsiz qoldiriladi",
            }),

            ('h', "To'xtab, atrofga qaraymiz"),
            ('p', "Bajarish to'xtaganda o'ng panelda uch zona yordam beradি:"),
            ("table", [
                ["Zona", "Nima ko'rsatadি"],
                ["Watch", "siz kiritgan ifodalar qiymati (masalan `phrase.length`), avtomatık yangilanadi"],
                ["Call Stack", "ichma-ich chaqiruvlar zanjiri (masalan anonymous → hello → say)"],
                ["Scope", "joriy o'zgaruvchilar: Local (lokal) va Global (global)"],
            ]),

            ('h', 'Qadamma-qadam bajarish'),
            ('p', "Debug paneli yuqorisidagi tugmalar bilan kod bo'ylab yuriladi:"),
            ("table", [
                ["Tugma", "Klavisha", "Nima qiladி"],
                ["Resume", "F8", "keyingi to'xtash nuqtasigacha davom etadি"],
                ["Step", "F9", "keyingi instruksiya; funksiya ichiga **kiradি**"],
                ["Step over", "F10", "keyingi instruksiya; funksiya ichiga **kirmaydি**"],
                ["Step into", "F11", "Step kabi + asinxron chaqiruvlarga ham"],
                ["Step out", "Shift+F11", "joriy funksiyani oxirigacha bajaradி"],
            ]),

            ('summary', [
                "**Debug** — xatolarni topish va tuzatish; Chrome'da **F12 → Sources**.",
                "Kod bajarilishini: **breakpoint**, **`debugger;`** buyrug'i yoki xatoda to'xtatish mumkin.",
                "To'xtaganda **Watch / Call Stack / Scope** bilan o'zgaruvchilar tahlil qilinadi.",
                "**F8** (davom), **F9** (step), **F10** (step over), **F11** (step into), **Shift+F11** (step out).",
                "**`console.log`** — eng oddiy va keng tarqalgan debug (logging) usuli.",
            ]),
        ],
        "exercises": [
            ("Xatolarni topish va tuzatish jarayoni — ... ?", ['debug']),
            ("DevTools'ni ochadigan klavisha (Windows)?", ['F12']),
            ("Bajarishni to'xtatadigan kod qismi — ... ? (ingliz)", ['breakpoint', 'to`xtash nuqtasi', 'to\'xtash nuqtasi']),
            ("Kodda bajarishni to'xtatadigan buyruq?", ['debugger', 'debugger;']),
            ("Konsolga chiqarish uchun qaysi funksiya?", ['console.log']),
        ],
        "quiz": [
            ("Debug nima?", ['Xatolarni topish va tuzatish', 'Kod yozish', 'Kodni o\'chirish', 'Sahifani yuklash'], "Sozlash."),
            ("Chrome DevTools qaysi klavisha bilan ochiladi?", ['F12', 'F5', 'Esc', 'Ctrl+S'], "F12."),
            ("Breakpoint qo'yish uchun qayerga bosiladi?", ['Qator raqamiga', 'Kodga', 'Konsolga', 'Watch\'ga'], "Raqam."),
            ("`debugger;` qachon ishlaydি?", ['DevTools ochiq bo\'lsa', 'Doim', 'Hech qachon', 'Faqat strictda'], "Ochiq bo'lsa."),
            ("Call Stack nima ko'rsatadി?", ['Ichma-ich chaqiruvlar zanjirini', 'O\'zgaruvchilar', 'Fayllar', 'Xatolar'], "Chaqiruvlar."),
            ("Scope zonasi nima ko'rsatadი?", ['Joriy o\'zgaruvchilar (Local/Global)', 'Fayllar', 'Tugmalar', 'Xatolar'], "O'zgaruvchilar."),
            ("F10 (Step over) nima qiladி?", ['Funksiya ichiga kirmay bajaradి', 'Funksiya ichiga kiradი', 'To\'xtaydı', 'Davom etadi oxirigacha'], "Kirmaydি."),
            ("Eng oddiy debug usuli?", ['console.log (logging)', 'Sahifani yopish', 'Kodni o\'chirish', 'Qayta yozish'], "Logging."),
        ],
    },
]

HOMEWORK = [
    "1) Oddiy funksiya yozib, uning ichiga `console.log` qo'ying va konsolda natijani ko'ring.",
    "2) Chrome'da F12 → Sources'ni ochib, biror `.js` faylga breakpoint qo'yib ko'ring.",
    "3) `debugger;` buyrug'ini kodda qo'yib, DevTools ochiq holda ishga tushiring.",
]

EXTRA = [
    ("Sources panelida nechta asosiy zona bor?", ['3', '2', '4', '5'], "Navigator/Editor/Debug."),
    ("Shartli breakpoint qanday qo'yiladi?", ['Qator raqamiga o\'ng tugma', 'Ikki marta bosib', 'F8 bilan', 'Konsolda'], "O'ng tugma."),
    ("Watch zonasi nima uchun?", ['Ifodalar qiymatini kuzatish', 'Fayl ochish', 'Kod yozish', 'Xato tuzatish'], "Ifodalar."),
    ("F8 (Resume) nima qiladி?", ['Keyingi breakpoint gacha davom etadი', 'Bitta qadam', 'To\'xtaydı', 'Funksiyادan chiqadი'], "Davom."),
    ("`console.log` natijasini kim ko'radი?", ['Konsolni ochgan dasturchi', 'Oddiy foydalanuvchi', 'Server', 'Hamma'], "Konsolda."),
]
