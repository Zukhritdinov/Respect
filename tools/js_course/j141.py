"""141-mavzu: Testlar: node:test.

STYLE = 2. Manbalar: Node.js hujjatlari (node:test). Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 141,
    "group": "Amaliyot va Node.js",
    "title": "Testlar: node:test",
    "emoji": "🧪",
    "description": "Nega test, AAA, node:test va assert, asinxron va xato testlari, mock, taymerlarni boshqarish, DOM'siz mantiq."
}

LESSONS = [
    {
        "id": "141.1",
        "title": 'Test yozish',
        "body": [
            ('p', "Test — kodni tekshiruvchi kod. Foydasi bugun emas, **ertaga** bilinadi: biror narsani o'zgartirganda qolgani buzilmaganini bir soniyada bilasiz. Node'da tayyor vosita bor: `node:test`, o'rnatish shart emas."),
            ('life', "Uchuvchi har parvoz oldidan ro'yxat bo'yicha tekshiradi — kecha uchgan bo'lsa ham."),
            ("code", {
                "files": {'narx.mjs': '''export function chegirma(narx, foiz) {
  if (!Number.isFinite(narx) || narx < 0) throw new RangeError("narx noto'g'ri");
  if (foiz < 0 || foiz > 100) throw new RangeError("foiz 0–100 oralig'ida");
  return Math.round(narx * (1 - foiz / 100));
}

export async function kursOl(valyuta, olish = fetch) {
  const j = await olish("/kurs/" + valyuta);
  if (!j.ok) throw new Error("kurs yo'q");
  return (await j.json()).kurs;
}
''', 'narx.test.mjs': '''import { test, describe, mock } from "node:test";
import assert from "node:assert/strict";
import { chegirma, kursOl } from "./narx.mjs";

describe("chegirma", () => {
  for (const [narx, foiz, kutilgan] of [[100, 10, 90], [99, 50, 50], [5, 100, 0], [0, 10, 0]]) {
    test(`${narx} dan ${foiz}%`, () => assert.equal(chegirma(narx, foiz), kutilgan));
  }
  test("noto'g'ri foiz", () => assert.throws(() => chegirma(1, 101), RangeError));
  test("ataylab yiqiladigan", () => assert.equal(chegirma(100, 10), 91));
});

test("kurs olinadi", async () => {
  const soxta = mock.fn(async () => ({ ok: true, json: async () => ({ kurs: 12500 }) }));
  assert.equal(await kursOl("USD", soxta), 12500);
  assert.equal(soxta.mock.callCount(), 1);
  assert.deepEqual(soxta.mock.calls[0].arguments, ["/kurs/USD"]);
});

test("server xatosi", async () => {
  await assert.rejects(kursOl("USD", async () => ({ ok: false })), /kurs yo'q/);
});
'''},
                "code": 'import { run } from "node:test";\nimport { resolve } from "node:path";\n\nconst natija = { otdi: 0, yiqildi: 0 };\nfor await (const { type, data } of run({ files: [resolve("narx.test.mjs")] })) {\n  if (data?.details?.type === "suite" || data?.name?.endsWith(".mjs")) continue;\n  if (type === "test:pass") natija.otdi++, console.log("✔", data.name);\n  if (type === "test:fail") {\n    natija.yiqildi++;\n    console.log("✖", data.name, "|", data.details.error.cause?.message.split("\\n")[0]);\n  }\n}\nconsole.log(natija);',
                "out": '''✔ 100 dan 10%
✔ 99 dan 50%
✔ 5 dan 100%
✔ 0 dan 10%
✔ noto'g'ri foiz
✖ ataylab yiqiladigan | Expected values to be strictly equal:
✔ kurs olinadi
✔ server xatosi
{ otdi: 7, yiqildi: 1 }''',
                "lines": [(5, 'Odatda shunchaki `node --test` deyiladi — hamma `*.test.mjs` topiladi. Bu yerda natijani qisqa chiqarish uchun koddan ishga tushirdik.'), (10, 'Yiqilgan testning sababi: nima kutilgan edi.')],
            }),
            ('list', ['**AAA**: tayyorla (Arrange) → bajar (Act) → tekshir (Assert).', "Chegaralarni sinang: 0, 100, 101, bo'sh, manfiy.", '`assert/strict` — `===` va chuqur taqqoslash (`deepEqual`).', "Tarmoqqa **bog'lanmang**: `fetch` o'rniga soxta funksiya bering (dependency injection)."]),
            ('h', 'Vaqtni boshqarish'),
            ("code", {
                "code": '''import { mock } from "node:test";

function tinchigach(f, ms) {
  let t;
  return (...a) => {
    clearTimeout(t);
    t = setTimeout(() => f(...a), ms);
  };
}

mock.timers.enable({ apis: ["setTimeout"] });
const f = mock.fn();
const d = tinchigach(f, 300);

d("n");
mock.timers.tick(200);
d("no");
mock.timers.tick(299);
console.log("chaqirildi:", f.mock.callCount());
mock.timers.tick(1);
console.log("chaqirildi:", f.mock.callCount(), f.mock.calls[0].arguments);''',
                "out": '''chaqirildi: 0
chaqirildi: 1 [ 'no' ]''',
                "lines": [(11, 'Soxta soat: `setTimeout` haqiqiy vaqtni kutmaydi.'), (16, 'Vaqtni 200 ms **oldinga surdik** — test darrov tugaydi.'), (19, '299 ms — hali erta. Chegarani aniq sinadik.'), (21, 'Roppa-rosa 300 ms da, oxirgi matn bilan.')],
            }),
            ('warn', '"Test o\'tdi" — "xato yo\'q" degani emas: test **tekshirgan narsasi** to\'g\'ri degani. Yangi testni bir marta ataylab yiqitib ko\'ring — u umuman yiqila oladimi?'),
            ('summary', ['`test`, `describe`, `assert/strict`; `node --test`.', '`assert.throws`, `assert.rejects`, jadvalli testlar.', '`mock.fn` — soxta funksiya; `mock.timers` — soxta vaqt.', "Testni bir marta yiqitib ko'ring."]),
        ],
        "exercises": [('Testlarni ishga tushirish: `node ____`', ['--test']), ('Promis rad etilishini tekshirish: `assert.____`', ['rejects', 'rejects()']), ('Soxta funksiya: `mock.____()`', ['fn'])],
        "quiz": [('AAA?', ['Tayyorla, bajar, tekshir', 'Uch test', 'Asinxron', 'Avtomatik'], 'Tuzilma.'), ('Obyektlarni taqqoslash?', ['deepEqual', 'equal', '==', 'ok'], 'Chuqur.'), ('Tarmoqli funksiyani test qilish?', ['Soxta fetch berish', 'Haqiqiy server', 'Test qilmaslik', 'alert'], 'Injection.'), ('Debounce testi?', ['Soxta taymer', 'sleep 5s', "Qo'lda", 'Mumkin emas'], 'tick.'), ('Yangi testni nega yiqitish?', ['Yiqila olishini bilish', 'Qiziq', 'Majburiy', 'Tezlik'], 'Soxta yashil.'), ('Chegara testi?', ['0, 100, 101', '50', 'Tasodifiy', 'Faqat 10'], 'Chetlar.')],
    },
]

HOMEWORK = ['1) 138-mavzudagi `kupyuralar`, `palindrom`, `bolakla` uchun testlar.', '2) `qaytaUrin` (120) ni soxta taymer bilan test qiling.', '3) Bitta funksiyangizni buzib (mutatsiya), testlaringiz sezishini tekshiring.']

EXTRA = [('Test asosiy foydasi?', ["O'zgartirganda buzilmaganini bilish", 'Tezlik', "Hujjat yo'q", 'Dizayn'], 'Ertaga.'), ('`assert.throws` nimani?', ['Xato chiqishini', 'Qaytishni', 'Vaqtni', 'Turini'], 'throw.'), ('mock.callCount?', ['Necha marta chaqirilgan', 'Natija', 'Vaqt', 'Argument'], 'Soni.'), ('Sof funksiya testi?', ['Eng oson', 'Eng qiyin', 'Mumkin emas', 'Brauzer kerak'], 'Kirish → chiqish.'), ("node:test o'rnatish?", ['Shart emas', 'npm i', 'npx', 'brew'], 'Ichki.')]
