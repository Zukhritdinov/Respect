"""72-mavzu: Foydalanuvchi xatolari, Error ni kengaytirish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 72,
    "group": "Chuqur",
    "title": "Foydalanuvchi xatolari, Error ni kengaytirish",
    "emoji": "🌳",
    "description": "O'z xato klasslari: HttpError, DbError, NotFoundError... Ularni Error dan meros qilish, name ni to'g'ri o'rnatish, xatolar ierarxiyasi, instanceof bilan tekshirish va istisnolarni o'rash (wrapping).",
}

LESSONS = [
    {
        "id": "72.1",
        "title": "Foydalanuvchi xatolari, Error ni kengaytirish",
        "body": [
            ('h', 'Error ni kengaytirιsh'),
            ('p', "O'z xatolarimız **`Error`** dan meros olsa yaxshı — shunda `message`, `name`, `stack` ishlab turadı va **`instanceof Error`** bilan aniqlash mumkin. Voris konstruktorda **`super(message)`** majburiy (u `message` nı o'rnatadı); keyin `name` nı **qo'lda** to'g'rilash kerak (ota uni `\"Error\"` qilib qo'yadı)."),
            ("code", {
                "code": '''class ValidationError extends Error {
  constructor(message) {
    super(message);               // (1) majburiy
    this.name = "ValidationError"; // (2) name ni to'g'rilaymiz
  }
}
try { throw new ValidationError("Voy!"); }
catch (e) {
  console.log(e.message);               // Voy!
  console.log(e.name);                  // ValidationError
  console.log(e instanceof Error);      // true
}''',
                "out": '''Voy!
ValidationError
true''',
            }),

            ('h', 'instanceof yoki err.name?'),
            ('p', "Turnı tekshirishda **`instanceof`** `err.name` dan afzal: u **voris** klasslarnı ham qamrab oladı. Masalan `PropertyRequiredError extends ValidationError` — `err.name == \"ValidationError\"` **`false`**, lekin `err instanceof ValidationError` **`true`**."),
            ("code", {
                "code": '''class ValidationError extends Error {
  constructor(m) { super(m); this.name = "ValidationError"; }
}
class PropertyRequiredError extends ValidationError {
  constructor(prop) { super("Xususiyat yo'q: " + prop); this.name = "PropertyRequiredError"; this.property = prop; }
}
let err = new PropertyRequiredError("age");
console.log(err.name === "ValidationError");   // false
console.log(err instanceof ValidationError);   // true
console.log(err instanceof Error);             // true
console.log(err.property);                     // age''',
                "out": '''false
true
true
age''',
            }),

            ('h', 'MyError — asosiy klass (name avtomatik)'),
            ('p', "Har klassda `this.name = ...` yozιsh zerikarlı. **Asosiy klass** yasab, unda `this.name = this.constructor.name` qilsak, barcha voris xatolarda `name` **avtomatik** to'g'rı bo'ladı."),
            ("code", {
                "code": '''class MyError extends Error {
  constructor(message) { super(message); this.name = this.constructor.name; }
}
class ValidationError extends MyError {}
class PropertyRequiredError extends ValidationError {
  constructor(prop) { super("Xususiyat yo'q: " + prop); this.property = prop; }
}
console.log(new ValidationError("x").name);          // ValidationError
console.log(new PropertyRequiredError("f").name);    // PropertyRequiredError''',
                "out": '''ValidationError
PropertyRequiredError''',
            }),

            ('h', 'Istisnolarnı o\'rash (wrapping)'),
            ('p', "Tashqı kod ko'p xato turını **birma-bir** tekshirishni xohlamaydi — unga umumlashtirilgan **`ReadError`** kerak. Funksiya ichidagi past darajalı xatolarnı ushlab, **`ReadError`** ga **o'raydı**, aslını esा **`cause`** xususiyatıda saqlaydı. Tashqı kod faqat **`instanceof ReadError`** nı tekshiradı."),
            ("code", {
                "code": '''class ReadError extends Error {
  constructor(message, cause) { super(message); this.cause = cause; this.name = "ReadError"; }
}
function readUser(json) {
  try { return JSON.parse(json); }
  catch (err) {
    if (err instanceof SyntaxError) throw new ReadError("Sintaksis xatosi", err);
    else throw err;
  }
}
try { readUser("{bad json}"); }
catch (e) {
  if (e instanceof ReadError) {
    console.log(e.name);           // ReadError
    console.log(e.cause.name);     // SyntaxError (asl xato)
  } else throw e;
}''',
                "out": '''ReadError
SyntaxError''',
            }),
            ('idea', "**Zamonaviy usul (ES2022)**: `throw new Error(msg, { cause: err })` — `cause` o'rnatilgan imkoniyat. `e.cause` bilan asl xatoga erishiladi; o'z klassda `super(message, options)` ga uzatsa bo'ladı."),

            ('summary', [
                "O'z xatolarnı **`Error`** dan meros qiling — `instanceof Error` ishlaydı; `super(message)` majburiy, `name` nı to'g'rilang.",
                "Turnı **`instanceof`** bilan tekshiring (voris klasslarnı ham qamraydı), `err.name` dan afzal.",
                "**Asosiy klass** (`this.name = this.constructor.name`) har voris uchun `name` nı avtomatik beradı.",
                "**Istisnolarnı o'rash**: past darajalı xatonı umumiy klassga (`ReadError`) o'rab, aslını **`cause`** da saqlang.",
                "Zamonaviy: `new Error(msg, { cause })` — o'rnatilgan `cause`.",
            ]),
        ],
        "exercises": [
            ("O'z xatolar qaysı klassdan meros olishı kerak?", ['Error']),
            ("Voris konstruktorda message nı kim o'rnatadı?", ['super', 'super(message)', 'ota konstruktor']),
            ("Turni tekshirishda afzal usul?", ['instanceof']),
            ("name nı avtomatik beradıgan ifoda?", ['this.constructor.name']),
            ("Asl xatonı saqlaydıgan xususiyat?", ['cause']),
        ],
        "quiz": [
            ("Nega Error dan meros olιsh yaxshı?", ['instanceof Error ishlaydı', 'Tezroq', 'Qisqa', 'Majburiy'], "Aniqlash."),
            ("Voris konstruktorda super(message) nima qiladı?", ['message nı o\'rnatadı', 'name nı', 'stack nı', 'Hech narsa'], "Ota."),
            ("name nı kim buzadı (super dan keyin)?", ['Ota \"Error\" qiladı', 'Voris', 'Hech kim', 'Global'], "Qo'lda tuzatamız."),
            ("`err.name==\"ValidationError\"` (PropertyRequiredError)?", ['false', 'true', 'Xato', 'undefined'], "Aniq klass."),
            ("`err instanceof ValidationError` (voris)?", ['true', 'false', 'Xato', 'undefined'], "Meros."),
            ("`this.constructor.name`?", ['Klass nomını beradı', 'Error doim', 'undefined', 'Xato'], "Avtomatik."),
            ("Istisnolarnı o'rash nima?", ['Past xatonı umumiyga o\'rash', 'O\'chirιsh', 'Qayta tashlash', 'finally'], "cause."),
            ("`new Error(msg, {cause})`?", ['ES2022 o\'rnatilgan cause', 'Xato', 'Eski', 'undefined'], "Zamonaviy."),
        ],
    },
]

HOMEWORK = [
    "1) `ValidationError extends Error` yozıb, `name` nı to'g'ri o'rnating.",
    "2) `PropertyRequiredError` qo'shιb, `instanceof` bilan tekshiring.",
    "3) `ReadError` + `cause` bilan istisnonı o'rab ko'ring.",
]

EXTRA = [
    ("`super(message)` siz voris xato?", ['ReferenceError (this yo\'q)', 'Ishlaydı', 'undefined', 'null'], "Majburiy."),
    ("Xatolar ierarxiyası nega foydalı?", ['instanceof umumiy klass ushlaydı', 'Tezroq', 'Qisqa', 'Xato kam'], "Meros."),
    ("Uchinchı tomon xatosı (klass yo'q)?", ['err.name bilan aniqlanadı', 'instanceof doim', 'Imkonsız', 'Xato'], "name."),
    ("`e.cause` nima beradı?", ['Asl (ichki) xatonı', 'Nom', 'Xabar', 'stack'], "Wrapping."),
    ("catch noma'lum xatonı?", ['throw err', 'E\'tiborsız', 'alert', 'cause'], "Qayta tashlash."),
]
