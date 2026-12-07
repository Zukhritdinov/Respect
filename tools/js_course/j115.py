"""115-mavzu: Formani yuborish va tekshirish.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 115,
    "group": "Formalar",
    "title": "Formani yuborish va tekshirish",
    "emoji": "✅",
    "description": "submit hodisasi, brauzerning o'z tekshiruvi, setCustomValidity, :user-invalid, o'z xabarlaringiz."
}

LESSONS = [
    {
        "id": "115.1",
        "title": 'Validatsiya',
        "body": [
            ('p', "Forma ikki yo'l bilan yuboriladi: tugma bosiladi yoki maydonda `Enter` bosiladi. Ikkalasida ham `submit` hodisasi chiqadi — shuning uchun tugmaning `click` ini emas, formaning `submit` ini tinglaymiz."),
            ('life', "Pochtaga xat topshirish: xizmatchi avval manzil to'liqmi deb qaraydi (tekshiruv), keyin qabul qiladi. Baribir asosiy saralash — markazda (server)."),
            ("code", {
                "files": {'index.html': '''<form>
  <input name="ism" required minlength="2">
  <input name="yosh" type="number" min="18" value="5">
  <input name="pochta" type="email" required>
  <button>Yubor</button>
</form>'''},
                "code": '''const f = document.forms[0];
const el = f.elements;

f.addEventListener("submit", (e) => {
  e.preventDefault();
  console.log("yuborildi:", Object.fromEntries(new FormData(f)));
});

console.log(f.checkValidity(), el.ism.validity.valueMissing, el.yosh.validity.rangeUnderflow);
f.requestSubmit();
el.ism.value = "Ali";
el.yosh.value = "20";
el.pochta.value = "ali@misol.uz";
console.log(f.checkValidity());
f.requestSubmit();''',
                "out": '''false true true
true
yuborildi: {ism: "Ali", yosh: "20", pochta: "ali@misol.uz"}''',
                "lines": [(9, "`checkValidity()` — HTML qoidalari bo'yicha hammasi joyidami. `validity` — nega yaroqsizligini aytadi."), (10, "Yaroqsiz forma yuborilmadi: `submit` hodisasi ham chiqmadi, brauzer foydalanuvchiga xabar ko'rsatadi."), (15, 'Endi yaroqli — `submit` chiqdi.')],
            }),
            ('table', [['Atribut', 'Qoida', '`validity` da'], ['`required`', "Bo'sh bo'lmasin", '`valueMissing`'], ['`minlength`, `maxlength`', 'Uzunlik', '`tooShort`, `tooLong`'], ['`min`, `max`', 'Chegara', '`rangeUnderflow`, `rangeOverflow`'], ['`type=email/url`', "Ko'rinish", '`typeMismatch`'], ['`pattern`', 'Regex', '`patternMismatch`']]),
            ('h', "O'z qoidangiz: setCustomValidity"),
            ("code", {
                "files": {'index.html': '''<form>
  <input name="parol" type="password" required>
  <input name="takror" type="password" required>
</form>'''},
                "code": '''const f = document.forms[0];
const { parol, takror } = f.elements;

function tekshir() {
  takror.setCustomValidity(parol.value === takror.value ? "" : "Parollar bir xil emas");
}
for (const m of [parol, takror]) m.addEventListener("input", tekshir);

function yoz(a, b) {
  parol.value = a;
  takror.value = b;
  takror.dispatchEvent(new Event("input"));
  console.log(f.checkValidity(), "|", takror.validationMessage);
}
yoz("sir12345", "sir1234");
yoz("sir12345", "sir12345");''',
                "out": '''false | Parollar bir xil emas
true | ''',
                "lines": [(5, 'Bo\'sh satr — "yaroqli". Xabar berilsa, maydon **yaroqsiz** bo\'ladi. Tuzatilganda bo\'shatishni unutmang, aks holda forma hech qachon yuborilmaydi.'), (7, "Ikkala maydon o'zgarganda ham tekshiramiz: birinchisi o'zgarsa ham tenglik buziladi.")],
            }),
            ('h', "O'z ko'rinishingizdagi xabarlar"),
            ("code", {
                "files": {'index.html': '''<form>
  <input name="ism" required aria-describedby="ism-x">
  <small id="ism-x"></small>
  <input name="pochta" type="email" required aria-describedby="pochta-x">
  <small id="pochta-x"></small>
  <button>Yubor</button>
</form>'''},
                "code": '''const f = document.forms[0];
f.noValidate = true;

const XABAR = {
  valueMissing: () => "To'ldirish shart",
  typeMismatch: () => "Pochta manzili noto'g'ri",
  tooShort: (m) => `Kamida ${m.minLength} ta belgi`,
};

function xabar(m) {
  for (const [sabab, f] of Object.entries(XABAR)) if (m.validity[sabab]) return f(m);
  return m.validationMessage;
}

f.addEventListener("submit", (e) => {
  e.preventDefault();
  let birinchi = null;
  for (const m of f.querySelectorAll("input")) {
    const x = document.getElementById(m.name + "-x");
    x.textContent = m.checkValidity() ? "" : xabar(m);
    m.setAttribute("aria-invalid", !m.validity.valid);
    if (!m.validity.valid) birinchi ??= m;
  }
  birinchi?.focus();
  console.log([...f.querySelectorAll("small")].map((x) => x.textContent), document.activeElement.name);
});

f.requestSubmit();
f.elements.ism.value = "Ali";
f.elements.pochta.value = "ali";
f.requestSubmit();''',
                "out": '''["To'ldirish shart", "To'ldirish shart"] ism
["", "Pochta manzili noto'g'ri"] pochta''',
                "lines": [(2, "Brauzerning o'z pufakchalarini o'chirdik, lekin `checkValidity` va `validity` ishlayveradi."), (5, "Har sababga o'zbekcha xabar."), (21, '`aria-invalid` — ekran o\'quvchiga "xato" deydi.'), (24, 'Birinchi xato maydonga fokus — uzun formada foydalanuvchi qidirib yurmaydi.')],
            }),
            ('warn', "Brauzerdagi tekshiruv — **qulaylik** uchun. Uni chetlab o'tish juda oson (DevTools, curl). Server **hamma narsani qayta** tekshirishi shart."),
            ('h', 'Ikki marta bosishdan himoya'),
            ("code", {
                "files": {'index.html': '''<form><button>Sotib olish</button></form>'''},
                "code": '''const f = document.forms[0];
let sorov = 0;

f.addEventListener("submit", async (e) => {
  e.preventDefault();
  const tugma = e.submitter ?? f.querySelector("button");
  if (tugma.disabled) return;
  tugma.disabled = true;
  try {
    sorov++;
    await new Promise((r) => setTimeout(r, 50));
  } finally {
    tugma.disabled = false;
  }
});

f.requestSubmit();
f.requestSubmit();
setTimeout(() => {
  console.log("so'rovlar:", sorov, f.querySelector("button").disabled);
}, 150);''',
                "out": '''so'rovlar: 1 false''',
                "lines": [(6, '`submitter` — qaysi tugma bilan yuborildi.'), (8, "Javob kelguncha tugma o'chiq: ikkinchi yuborish e'tiborsiz."), (13, "`finally` — xato bo'lsa ham tugma qayta yoqiladi.")],
            }),
            ('summary', ['`submit` hodisasini tinglang (click emas) va `preventDefault`.', 'HTML qoidalari + `checkValidity`, `validity`.', "`setCustomValidity` — o'z qoidangiz; bo'sh satr = yaroqli.", 'Xabar + fokus + `aria-invalid`; server qayta tekshiradi.']),
        ],
        "exercises": [('Forma yuborilishini tinglash hodisasi?', ['submit']), ("O'z xabaringizni qo'yuvchi metod?", ['setCustomValidity', 'setCustomValidity()']), ("Brauzer pufakchalarini o'chiruvchi forma xossasi?", ['noValidate'])],
        "quiz": [('Nega click emas, submit?', ['Enter bilan ham yuboriladi', 'Tezroq', 'click ishlamaydi', 'Majburiy'], "Ikki yo'l."), ('`setCustomValidity("")`?', ['Yaroqli', 'Yaroqsiz', 'Xato', 'Tozalaydi formani'], "Bo'sh satr."), ('`required` buzilsa?', ['valueMissing', 'tooShort', 'typeMismatch', 'badInput'], "Bo'sh."), ('Brauzer tekshiruvi yetarlimi?', ["Yo'q, server ham", 'Ha', 'Faqat email uchun', "HTTPS bo'lsa"], "Chetlab o'tiladi."), ('Ikki marta yuborishdan?', ["Tugmani o'chirish", 'alert', 'reload', 'confirm'], 'disabled + finally.'), ('`e.submitter`?', ['Yuborgan tugma', 'Forma', 'Foydalanuvchi', 'Server'], 'Qaysi tugma.')],
    },
]

HOMEWORK = ["1) Ro'yxatdan o'tish formasi: ism, pochta, yosh, parol (kuch ko'rsatkichi bilan), takror; o'zbekcha xabarlar.", "2) Bosqichli forma (3 qadam): har qadam o'zi tekshirilsin, orqaga qaytish ishlasin.", "3) Saqlanmagan o'zgarish bo'lsa, sahifadan chiqishda ogohlantirish (116-mavzu `beforeunload`)."]

EXTRA = [('Hamma maydon joyidami?', ['checkValidity()', 'validate()', 'isOk()', 'submit()'], 'true/false.'), ('`pattern` nima oladi?', ['Regex', 'Son', 'Funksiya', 'CSS'], "Ko'rinish."), ('Yaroqsiz formada submit hodisasi?', ['Chiqmaydi', 'Chiqadi', 'Ikki marta', 'Xato'], "noValidate bo'lmasa."), ("Xato maydonni ekran o'quvchiga bildirish?", ['aria-invalid', 'title', 'alt', 'color'], 'a11y.'), ("Bir marta yoqib qo'yish joyi?", ['finally', 'try', 'catch', 'if'], 'Doim.')]
