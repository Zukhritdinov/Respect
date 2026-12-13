'''36-mavzu: "switch" konstruksiyasi (eski interaktiv mavzudan ko'chirilgan). STYLE = 2.'''

STYLE = 2

TOPIC = {
    "id": 36,
    "group": "Fundamental",
    "title": '"switch" konstruksiyasi',
    "emoji": "🔀",
    "description": "switch — bir nechta if o'rnini bosuvchi, ifodani bir nechta variant bilan solishtiradigan konstruksiya: case, default, break va uning yo'qligi (fall-through), case larni guruhlash va qat'iy (===) tenglik.",
}

LESSONS = [
    {
        "id": "36.1",
        "title": '"switch" konstruksiyasi',
        "body": [
            ('h', 'Sintaksis'),
            ('p', "**`switch`** bir yo'la bir nechta `if` o'rnini bosadi — ifodani ko'p variant bilan solishtirishning yaqqolroq usuli. `switch(x)` ichida bir yoki ko'p **`case`** va ixtiyoriy **`default`** bloki bo'ladi. `x` har bir `case` qiymatiga **qat'iy tenglik (`===`)** bo'yicha tekshiriladi; moslik topilsa, shu `case` dan boshlab eng yaqin **`break`** gacha bajariladi. Hech biri mos kelmasa — `default`."),
            ("code", {
                "code": '''let x = 'value2';

switch (x) {
  case 'value1':
    console.log('birinchi');
    break;
  case 'value2':
    console.log('ikkinchi');
    break;
  default:
    console.log('hech biri');
}''',
                "out": "ikkinchi",
            }),

            ('h', "break bo'lmasa — «fall-through»"),
            ('p', "Agar **`break` bo'lmasa**, bajarish keyingi `case` larga **pastga davom etadi** (qolgan tekshiruvlar e'tiborsiz qoldiriladi). Shuning uchun odatda har bir `case` oxiriga `break` qo'yiladi."),
            ("code", {
                "code": '''let a = 4;

switch (a) {
  case 3:
    console.log('Kamroq');
  case 4:
    console.log('Aniq topdingiz!');
  case 5:
    console.log('Ko\\'proq');
  default:
    console.log('Bunday qiymat yo\\'q');
}
// break yo'q - 4 dan boshlab hammasi bajariladi''',
                "out": '''Aniq topdingiz!
Ko'proq
Bunday qiymat yo'q''',
            }),

            ('h', 'Argument ifoda; case larni guruhlash'),
            ('p', "`switch` ham, `case` ham **istalgan ifoda** qabul qiladي. Bir xil kodli bir nechta `case` ni **guruhlash** mumkin (bu `break`siz ishlashning natijasi) — birinchi `case` tanasi bo'sh, u keyingisiga «oqib o'tadi»."),
            ("code", {
                "code": '''let a = 3;

switch (a) {
  case 4:
    console.log('To\\'g\\'ri!');
    break;
  case 3:   // guruhlash: 3 va 5 bir xil kod
  case 5:
    console.log('Noto\\'g\\'ri!');
    break;
  default:
    console.log('Galati');
}''',
                "out": "Noto'g'ri!",
            }),

            ('h', "Tur muhim (qat'iy ===)"),
            ('p', "Tenglik **doim qat'iy** (`===`) — qiymatlar bir xil **turda** bo'lishi kerak. Masalan `prompt` doim **satr** qaytaradi, shuning uchun `case 3` (son) `\"3\"` satriga mos kelmaydi — bu «o'lik kod»ga aylanadi, `default` bajariladi."),
            ("code", {
                "code": '''let arg = "3";   // prompt kabi - satr

switch (arg) {
  case '0':
  case '1':
    console.log('Bir yoki nol');
    break;
  case '2':
    console.log('Ikki');
    break;
  case 3:   // "o'lik kod" - "3" !== 3
    console.log('Hech qachon bajarilmaydi!');
    break;
  default:
    console.log('Noma\\'lum qiymat');
}''',
                "out": "Noma'lum qiymat",
            }),

            ('summary', [
                "`switch` ifodani ko'p `case` bilan **qat'iy (`===`)** solishtiradi.",
                "Moslik topilsa — shu `case` dan `break` gacha bajariladi.",
                "`break` bo'lmasa — keyingi `case` larga **oqib o'tadi** (fall-through).",
                "Bir xil kodli `case` larni bo'sh `case` bilan **guruhlash** mumkin.",
                "Tur muhim: `\"3\"` (satr) `3` (son) ga mos kelmaydi.",
            ]),
        ],
        "exercises": [
            ("`switch` qiymatlarni qaysi tenglik bilan solishtiradi?", ['===', "qat'iy", 'qatiy']),
            ("Moslik topilganda bajarishni to'xtatadigan kalit so'z?", ['break']),
            ("Hech biri mos kelmaganda bajariladigan blok?", ['default']),
            ("`break` bo'lmasa nima bo'ladi? (bitta so'z)", ['fall-through', 'oqib o`tadi', 'davom etadi']),
            ("`case '3'` va `case 3` bir xilmi? (ha/yo'q)", ["yo'q", 'yoq']),
        ],
        "quiz": [
            ("`switch` nimani almashtiradي?", ["Bir nechta `if` ni", 'Siklni', 'Funksiyani', 'Massivni'], "Ko'p if."),
            ("`switch` qanday tenglik ishlatadi?", ["Qat'iy (===)", 'Oddiy (==)', 'Taxminiy', 'Hech qanday'], "==="),
            ("Moslik topilganda qayergacha bajariladi?", ['Eng yaqin break gacha', 'Faqat o\'sha qator', 'switch oxirigacha doim', 'default gacha'], "break gacha."),
            ("`break` bo'lmasa?", ['Keyingi case larga oqib o\'tadi', 'Xato', 'default bajariladi', 'To\'xtaydि'], "Fall-through."),
            ("Hech biri mos kelmasa?", ['default bajariladi', 'Xato', 'Birinchi case', 'Hech narsa, doim'], "default."),
            ("`case` larni guruhlash nima?", ['Bir xil kodli case larga bo\'sh case', 'case ni o\'chirish', 'break qo\'shish', 'default ko\'paytirish'], "Fall-through natijasi."),
            ("`prompt` qaytargान `\"3\"` va `case 3`?", ['Mos kelmaydi (satr !== son)', 'Mos keladi', 'Xato', 'default o\'chadi'], "Tur muhim."),
            ("`default` qayerda bo'lishi shart?", ['Istalgan joyda (ixtiyoriy)', 'Faqat oxirida', 'Faqat boshida', 'Majburiy birinchi'], "Ixtiyoriy."),
        ],
    },
]

HOMEWORK = [
    "1) `switch` bilan 1-7 sonlarni hafta kunlariga aylantiring (1=Dushanba ...).",
    "2) `break` larni olib tashlab, fall-through qanday ishlashini ko'ring.",
    "3) `case` guruhlash bilan «dam olish kuni»ni (6 va 7) bitta xabarga birlashtiring.",
]

EXTRA = [
    ("`switch` tengligi?", ["Qat'iy ===", '==', '>=', 'Yo\'q'], "Qat'iy."),
    ("`break` vazifasi?", ["case bajarishni to'xtatadi", 'case boshlaydi', 'default ochadi', 'Xato'], "To'xtatadი."),
    ("Fall-through qachon bo'ladi?", ["break bo'lmaganda", 'default da', 'Doim', 'Hech qachon'], "break yo'q."),
    ("`case 2:` va `case '2':`?", ['Har xil (son/satr)', 'Bir xil', 'Xato', 'default'], "Tur muhim."),
    ("`default` majburiymi?", ["Yo'q — ixtiyoriy", 'Ha', 'Faqat bitta case bo\'lsa', 'Birinchi bo\'lishi kerak'], "Ixtiyoriy."),
]
