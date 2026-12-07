"""138-mavzu: Amaliy masalalar.

STYLE = 2. Manbalar: JavaScript Amaliy Mashqlar; Funksiya mashqlari; Object mashqlari; Array metodlari (to'plamlar); "JavaScript mashqlari — 30 ta vazifa". Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 138,
    "group": "Amaliyot va Node.js",
    "title": "Amaliy masalalar",
    "emoji": "🏋️",
    "description": "Kitoblardagi mashqlar asosida: hisoblash masalalari va massiv/obyekt masalalari, har biri yechim yo'li bilan."
}

LESSONS = [
    {
        "id": "138.1",
        "title": 'Hisoblash masalalari',
        "body": [
            ('p', 'Bu mavzu "JavaScript Amaliy Mashqlar" to\'plamidagi **daraja-daraja** masalalar g\'oyasiga tayanadi. Yechishdan oldin har safar uch savolga javob bering: nima **berilgan**? nima **kerak**? qaysi **amal** olib boradi?'),
            ('life', "Oshpaz avval masalliqni stolga qo'yadi, keyin retseptni o'qiydi, oxirida pishiradi. Masalada ham: berilgan → kerak → amal."),
            ('h', '1. Qutilarga joylash'),
            ("code", {
                "code": '''const olma = 47;
const sigimi = 6;

const qutilar = Math.floor(olma / sigimi);
const ortgan = olma % sigimi;
console.log(qutilar, ortgan, qutilar * sigimi + ortgan === olma);

const kerakliQuti = Math.ceil(olma / sigimi);
console.log(kerakliQuti);''',
                "out": '''7 5 true
8''',
                "lines": [(4, "To'liq qutilar — bo'linmaning butun qismi (pastga yaxlitlash)."), (5, "`%` — bo'lishdan ortgani."), (6, "O'zini tekshirish: qutilar × sig'im + ortgan = boshlang'ich son."), (8, 'Savol boshqacha bo\'lsa — "hammasi sig\'ishi uchun **nechta** quti kerak?" — tepaga yaxlitlaymiz.')],
            }),
            ('h', "2. Do'kon: chek"),
            ("code", {
                "code": 'function chek({ narx, soni, yetkazish = 0, berildi }) {\n  const mahsulot = narx * soni;\n  const jami = mahsulot + yetkazish;\n  if (berildi < jami) return { jami, yetmaydi: jami - berildi };\n  return { mahsulot, jami, qaytim: berildi - jami };\n}\nconsole.log(chek({ narx: 85_000, soni: 4, yetkazish: 15_000, berildi: 400_000 }));\nconsole.log(chek({ narx: 85_000, soni: 4, yetkazish: 15_000, berildi: 300_000 }));\n\nconst pul = (n) => n.toLocaleString("ru-RU").replace(/\\s/g, " ") + " so\'m";\nconsole.log(pul(355_000));',
                "out": '''{ mahsulot: 340000, jami: 355000, qaytim: 45000 }
{ jami: 355000, yetmaydi: 55000 }
355 000 so'm''',
                "lines": [(4, "Masalada aytilmagan holat: pul **yetmasa-chi**? Yaxshi dastur buni ham o'ylaydi."), (7, "Katta sonlarda `_` — o'qish oson, qiymatga ta'sir qilmaydi."), (10, "Ko'rsatish hisobdan **alohida**: hisob son bilan, ko'rsatish satr bilan. `\\s` — ajratgich maxsus bo'sh joy bo'lgani uchun oddiysiga almashtirdik.")],
            }),
            ('h', "3. Qaytimni kupyuralarga bo'lish"),
            ("code", {
                "code": '''function kupyuralar(summa, turlari = [200_000, 100_000, 50_000, 20_000, 10_000, 5_000, 2_000, 1_000]) {
  const natija = {};
  for (const k of turlari) {
    const dona = Math.floor(summa / k);
    if (dona) natija[k + " so'm"] = dona;
    summa %= k;
  }
  return summa ? { ...natija, qoldi: summa } : natija;
}
console.log(kupyuralar(388_000));
console.log(kupyuralar(1_500));''',
                "out": '''{
  "200000 so'm": 1,
  "100000 so'm": 1,
  "50000 so'm": 1,
  "20000 so'm": 1,
  "10000 so'm": 1,
  "5000 so'm": 1,
  "2000 so'm": 1,
  "1000 so'm": 1
}
{ "1000 so'm": 1, qoldi: 500 }''',
                "lines": [(4, "Eng kattasidan boshlab: nechtasi sig'adi?"), (6, 'Qolgani — keyingi kupyuraga. 1- va 3-masaladagi `/` va `%` birga ishladi.'), (8, 'Mayda qolsa, yashirmay aytamiz.')],
            }),
            ('summary', ["Berilgan → kerak → amal; oxirida o'zini tekshirish.", '`Math.floor(a/b)` va `a % b` — juft vositalar.', "Aytilmagan holatni o'ylang (pul yetmasa).", "Hisob va ko'rsatishni ajrating."]),
        ],
        "exercises": [('47 ta olma 6 tadan: nechta ortadi?', ['5']), ('2 ning 5-darajasi?', ['32']), ('Tepaga yaxlitlovchi funksiya: `Math.____`', ['ceil', 'ceil()'])],
        "quiz": [("To'liq qutilar soni?", ['Math.floor(a / b)', 'a % b', 'Math.ceil(a / b)', 'a * b'], 'Pastga.'), ("Hamma sig'ishi uchun qutilar?", ['Math.ceil', 'Math.floor', 'Math.trunc', '%'], 'Tepaga.'), ('`12 + 5 * 3`?', ['27', '51', '20', '45'], "Ko'paytirish oldin."), ('`const PI = 3.14; PI = 3`?', ['TypeError', '3', '3.14', 'undefined'], 'const.'), ('`27 % 10`?', ['7', '2', '2.7', '0'], 'Qoldiq.'), ('`85_000`?', ['85000', 'Xato', '85', '"85_000"'], 'Ajratgich.')],
    },
    {
        "id": "138.2",
        "title": 'Massiv va obyekt masalalari',
        "body": [
            ('p', '"30 ta vazifa" to\'plamidagi masalalarning o\'zagi bir xil: **guruhlash, saralash, bo\'laklash, aylantirish**. Shularni o\'zlashtirsangiz, qolgani — kombinatsiya.'),
            ("code", {
                "code": '''const mahsulotlar = [
  { nom: "Olma", tur: "meva", narx: 12 },
  { nom: "Sabzi", tur: "sabzavot", narx: 5 },
  { nom: "Banan", tur: "meva", narx: 20 },
];

const guruh = Object.groupBy(mahsulotlar, (m) => m.tur);
console.log(Object.entries(guruh).map(([tur, m]) => `${tur}: ${m.map((x) => x.nom)}`));

const jami = mahsulotlar.reduce((o, m) => ({ ...o, [m.tur]: (o[m.tur] ?? 0) + m.narx }), {});
console.log(jami);

const idBoyicha = new Map(mahsulotlar.map((m) => [m.nom, m]));
console.log(idBoyicha.get("Banan").narx);''',
                "out": '''[ 'meva: Olma,Banan', 'sabzavot: Sabzi' ]
{ meva: 32, sabzavot: 5 }
20''',
                "lines": [(7, 'Tayyor guruhlash. Eski brauzer uchun `reduce` bilan yoziladi (quyidagidek).'), (10, '`?? 0` — guruh birinchi marta uchrasa.'), (13, "Tez qidirish uchun lug'at: har safar `find` bilan aylanib chiqmaymiz.")],
            }),
            ("code", {
                "code": '''const oquvchilar = [
  { ism: "Vali", baho: 4 },
  { ism: "Ali", baho: 5 },
  { ism: "Sardor", baho: 5 },
];
const tartib = oquvchilar.toSorted((a, b) => b.baho - a.baho || a.ism.localeCompare(b.ism, "uz"));
console.log(tartib.map((o) => o.ism), oquvchilar[0].ism);

const bolakla = (m, n) => Array.from({ length: Math.ceil(m.length / n) }, (_, i) => m.slice(i * n, i * n + n));
console.log(bolakla([1, 2, 3, 4, 5], 2));

const zip = (...m) => Array.from({ length: Math.min(...m.map((x) => x.length)) }, (_, i) => m.map((x) => x[i]));
console.log(zip(["a", "b"], [1, 2, 3]));
console.log([1, [2, [3, [4]]]].flat(Infinity));''',
                "out": '''[ 'Ali', 'Sardor', 'Vali' ] Vali
[ [ 1, 2 ], [ 3, 4 ], [ 5 ] ]
[ [ 'a', 1 ], [ 'b', 2 ] ]
[ 1, 2, 3, 4 ]''',
                "lines": [(6, "Avval baho (kamayish), teng bo'lsa — ism. `||` ning vazifasi: 0 (teng) bo'lsa, keyingi mezon. `toSorted` asl massivni **o'zgartirmaydi**."), (9, "Nechta bo'lak kerakligini oldindan hisoblab, har biriga `slice`."), (12, 'Eng qisqasigacha juftlaymiz.')],
            }),
            ("code", {
                "code": 'const anagramma = (sozlar) => Object.values(Object.groupBy(sozlar, (s) => [...s.toLowerCase()].sort().join("")));\nconsole.log(anagramma(["olma", "mola", "non", "Loma"]));\n\nconst palindrom = (s) => {\n  const t = s.toLowerCase().match(/\\p{L}/gu) ?? [];\n  return t.length > 0 && t.every((h, i) => h === t[t.length - 1 - i]);\n};\nconsole.log(palindrom("Kiyik"), palindrom("kitob"), palindrom("Ana, ona"), palindrom("!!!"));\n\nfunction engKop(m, n) {\n  const soni = new Map();\n  for (const x of m) soni.set(x, (soni.get(x) ?? 0) + 1);\n  return [...soni].sort((a, b) => b[1] - a[1]).slice(0, n);\n}\nconsole.log(engKop("Ali Vali Ali Gani Ali Vali".split(" "), 2));',
                "out": '''[ [ 'olma', 'mola', 'Loma' ], [ 'non' ] ]
true false false false
[ [ 'Ali', 3 ], [ 'Vali', 2 ] ]''',
                "lines": [(1, "Harflari saralangani bir xil bo'lsa — anagramma. Kalitni topish — masalaning yarmi."), (5, "Faqat harflar; bo'sh natija palindrom emas deb kelishdik — kelishuvni **aniq** ayting."), (13, 'Sanash → saralash → kesish: "eng ko\'p N ta" masalalarining umumiy yo\'li.')],
            }),
            ('summary', ['Guruhlash: `Object.groupBy`, `reduce`, `Map`.', 'Saralash: bir nechta mezon `||` bilan; `toSorted`.', "Bo'laklash, zip, flat.", 'Kalitni topish + sanash → saralash → kesish.']),
        ],
        "exercises": [('Guruhlovchi tayyor metod: `Object.____`', ['groupBy', 'groupBy()']), ("Asl massivni o'zgartirmay saralash?", ['toSorted', 'toSorted()']), ('Hamma ichma-ichlikni tekislash: `flat(____)`', ['Infinity'])],
        "quiz": [('Ikki mezonli saralash?', ['a || b', 'a && b', 'a + b', 'Ikki sort'], "0 bo'lsa keyingisi."), ('Anagramma kaliti?', ['Saralangan harflar', 'Uzunlik', 'Birinchi harf', "Teskari so'z"], "Bir xil bo'ladi."), ('`toSorted` va `sort`?', ['toSorted nusxa qaytaradi', 'Bir xil', 'sort nusxa', 'Tezlik'], "O'zgarmaydi."), ("id bo'yicha tez qidirish?", ['Map', 'filter', 'find', 'indexOf'], "Lug'at."), ("Eng ko'p N ta?", ['Sanash, saralash, kesish', 'Faqat sort', 'max', 'find'], 'Uch qadam.'), ('`?? 0` nega?', ['Birinchi uchrashda undefined', 'Xato ushlash', 'Tezlik', "0 ga bo'lish"], "Boshlang'ich.")],
    },
    {
        "id": "138.3",
        "title": 'Funksiya va obyekt masalalari',
        "body": [
            ('p', 'Bu darsdagi masalalar g\'oyasi "Funksiya bo\'yicha mashqlar" va "Object — mashqlar" to\'plamlaridan. Har funksiyada o\'zingizdan so\'rang: **bo\'sh** yoki **noto\'g\'ri** kirish bo\'lsa, nima bo\'lishi kerak?'),
            ('h', '1. Sonlar: faktorial, tub, Fibonacci'),
            ("code", {
                "code": '''function faktorial(n) {
  if (!Number.isInteger(n) || n < 0) throw new RangeError("n — manfiy bo'lmagan butun son");
  let k = 1n;
  for (let i = 2n; i <= n; i++) k *= i;
  return k;
}
function tub(n) {
  if (!Number.isInteger(n) || n < 2) return false;
  for (let i = 2; i * i <= n; i++) if (n % i === 0) return false;
  return true;
}
function fibonacci(n) {
  let [a, b] = [0, 1];
  for (let i = 0; i < n; i++) [a, b] = [b, a + b];
  return a;
}
console.log(faktorial(5), faktorial(25), faktorial(0));
console.log([1, 2, 17, 18, 25].filter(tub));
console.log([0, 1, 7, 50].map(fibonacci));''',
                "out": '''120n 15511210043330985984000000n 1n
[ 2, 17 ]
[ 0, 1, 13, 12586269025 ]''',
                "lines": [(3, '`BigInt` (91): oddiy sonda 25! **noaniq** chiqardi. 0! = 1 — sikl bir marta ham aylanmaydi.'), (9, 'Ildizgacha tekshirish yetadi: 36 = 4 × 9 da kichigi ildizdan oshmaydi.'), (14, "Ikki o'zgaruvchini birdan siljitish. Rekursiya bilan yozilsa, 50 da juda sekinlashardi.")],
            }),
            ('h', '2. Harflar va statistika'),
            ("code", {
                "code": '''const sanoq = (m) => {
  const s = new Map();
  for (const x of m) s.set(x, (s.get(x) ?? 0) + 1);
  return s;
};
const takror = (soz) => [...sanoq(soz)].filter(([, n]) => n > 1).map(([h]) => h);
const unlilar = (soz) => soz.match(/[aeiou]|o['ʻʼ‘’]/gi)?.length ?? 0;
console.log(takror("banana"), unlilar("salom"), unlilar("o'qituvchi"), unlilar("shh"));

const ikkinchi = (m) => [...new Set(m)].sort((a, b) => b - a)[1];
console.log(ikkinchi([10, 5, 25, 17, 30]), ikkinchi([30, 30, 25]), ikkinchi([7]));

function statistika(m) {
  if (!m.length) return null;
  const yigindi = m.reduce((a, b) => a + b, 0);
  const juft = m.filter((x) => x % 2 === 0).length;
  return { eng: Math.max(...m), kam: Math.min(...m), yigindi, ortacha: yigindi / m.length, juft, toq: m.length - juft };
}
console.log(statistika([10, 5, 8, 3, 12]), statistika([]));''',
                "out": '''[ 'a', 'n' ] 2 4 0
25 25 undefined
{ eng: 12, kam: 3, yigindi: 38, ortacha: 7.6, juft: 3, toq: 2 } null''',
                "lines": [(1, "Bitta yordamchi — uchta masala: takror harflar, eng ko'p harf, anagramma."), (7, "O'zbekcha `o'` — **bitta** unli. Regex avval `o` ni oladi, tutuq belgisi qoladi — natija to'g'ri: o, i, u, i = 4."), (10, "`Set` takrorlarni olib tashlaydi: 30, 30, 25 da ikkinchi eng katta — 25. Yo'q bo'lsa — `undefined`."), (14, "Bo'sh massiv: `Math.max()` `-Infinity`, o'rtacha `NaN` bo'lardi. Oldindan ushladik.")],
            }),
            ('h', '3. Obyektlar: nusxa, hisob raqami, universitet'),
            ("code", {
                "code": '''const student = { ism: "Ali", manzil: { shahar: "Toshkent" } };
const sayoz = { ...student };
const chuqur = structuredClone(student);
student.manzil.shahar = "Buxoro";
console.log(sayoz.manzil.shahar, chuqur.manzil.shahar, "narx" in student, student.manzil?.pochta ?? "indeks yo'q");

class Hisob {
  #balans = 0;
  qoy(summa) {
    if (!(summa > 0)) throw new RangeError("summa musbat bo'lsin");
    this.#balans += summa;
    return this;
  }
  yech(summa) {
    if (summa > this.#balans) throw new RangeError("mablag' yetarli emas");
    this.#balans -= summa;
    return this;
  }
  get balans() {
    return this.#balans;
  }
}
console.log(new Hisob().qoy(100).yech(30).balans);

const universitet = [
  { nomi: "IT", studentlar: [{ ism: "Ali", baholar: [5, 4] }, { ism: "Vali", baholar: [3] }] },
  { nomi: "Tarix", studentlar: [{ ism: "Sora", baholar: [5, 5] }, { ism: "Yangi", baholar: [] }] },
];
const ortacha = (m) => (m.length ? m.reduce((a, b) => a + b, 0) / m.length : null);
const hammasi = universitet.flatMap((f) => f.studentlar.map((s) => ({ ism: s.ism, fakultet: f.nomi, ort: ortacha(s.baholar) })));
const baholi = hammasi.filter((s) => s.ort !== null);
console.log(hammasi.length, baholi.toSorted((a, b) => b.ort - a.ort)[0]);
const fak = Object.entries(Object.groupBy(baholi, (s) => s.fakultet)).map(([nom, m]) => [nom, ortacha(m.map((s) => s.ort))]);
console.log(fak);''',
                "out": '''Buxoro Toshkent false indeks yo'q
70
4 { ism: 'Sora', fakultet: 'Tarix', ort: 5 }
[ [ 'IT', 3.75 ], [ 'Tarix', 5 ] ]''',
                "lines": [(2, "`...` — **sayoz** nusxa: ichki `manzil` umumiy qoldi va o'zgardi."), (3, "`structuredClone` — chuqur nusxa, o'zgarmadi."), (8, "`#balans` — tashqaridan `hisob.balans = 1e9` qilib bo'lmaydi."), (29, "Bahosi yo'q student: 0 emas, `null`. Aks holda u o'rtachani pastga tortardi."), (30, 'Ichma-ich tuzilmani avval **yassilaymiz** (`flatMap`), keyin saralash va guruhlash oson.')],
            }),
            ('summary', ["Har funksiyada: bo'sh, manfiy, bitta element holati.", "Bitta `sanoq` yordamchisi — ko'p masala.", 'Sayoz va chuqur nusxa; `#` — himoya.', "Ichma-ich ma'lumot: yassila → filtrla → guruhla."]),
        ],
        "exercises": [('Chuqur nusxa olish funksiyasi?', ['structuredClone', 'structuredClone()']), ('`[10, 1, 21, 2].sort()` natijasining ikkinchisi?', ['10']), ('Takrorlarni olib tashlovchi tuzilma?', ['Set'])],
        "quiz": [('Tub sonni qayergacha tekshirish yetadi?', ['Ildizgacha', 'n gacha', 'n/2 shart', '10 gacha'], 'Juftlik.'), ("25! oddiy Number'da?", ['Noaniq', 'Aniq', 'Xato', 'Infinity'], 'BigInt.'), ('`{...obj}` ichki obyektni?', ['Umumiy qoldiradi', 'Nusxalaydi', "O'chiradi", 'Muzlatadi'], 'Sayoz.'), ('`Math.max()` argumentsiz?', ['-Infinity', '0', 'NaN', 'undefined'], "Bo'sh massiv."), ("Bahosi yo'q student o'rtachasi?", ['null', '0', '5', 'NaN qoldirish'], "Noma'lum."), ('`Array(7).length`?', ['7', '1', '0', 'Xato'], 'Array.of(7) boshqa.')],
    },
]

HOMEWORK = ["1) Ish haqi: soat × stavka, 40 dan ortig'i 1,5 baravar, 12% soliq. Uch xil xodim.", "2) Baholar jurnali: o'rtacha, eng yaxshi uchlik, fan bo'yicha guruh.", '3) Matndan eng ko\'p uchragan 10 so\'z ("va", "bu" kabi yordamchilarsiz).']

EXTRA = [('Masala yechishda birinchi?', ['Berilgan va kerakni aniqlash', 'Kod yozish', 'Test', 'Optimallash'], 'Tushunish.'), ('`17 % 5`?', ['2', '3', '3.4', '0'], 'Qoldiq.'), ("Guruhlar yig'indisi?", ['reduce', 'map', 'find', 'some'], "Yig'ish."), ("Bo'laklar soni?", ['ceil(uzunlik / n)', 'floor', 'n', 'uzunlik % n'], 'Tepaga.'), ('Palindrom?', ['Ikki tomondan bir xil', 'Juft uzunlik', 'Saralangan', 'Katta harf'], 'Teskarisi.')]
