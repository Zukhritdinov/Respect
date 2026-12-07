"""31-mavzu: asyncio asoslari.

STYLE = 2. Manbalar: Lutz "Learning Python" (6-nashr) 20-bob (Asynchronous Functions), Python hujjati (asyncio). Vaqt misollari solishtirish bilan tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 31,
    "group": "4-daraja: Professional Python",
    "title": "asyncio asoslari",
    "emoji": "⚡",
    "description": "async/await, vazifalar, TaskGroup, vaqt chegarasi, navbat, semafor va xatolar — FastAPI va aiogram kurslariga ko'prik.",
}

LESSONS = [
    {
        "id": "31.1",
        "title": "async, await va vazifalar",
        "body": [
            ("p", "Dastur serverdan javob **kutayotganda** hech narsa qilmay turadi. `asyncio` shu kutish vaqtida boshqa ishni bajarish imkonini beradi. FastAPI va aiogram (Telegram bot) shunga qurilgan."),
            ("life", "Bitta oshpaz: qozon qaynaguncha salat to'g'raydi. Ikkita odam kerak emas — **kutishdan** foydalandi."),
            ("code", {
                "code": '''import asyncio
import time


async def taom(nom, sekund):
    print(nom, "boshlandi")
    await asyncio.sleep(sekund)
    print(nom, "tayyor")
    return nom.upper()


async def main():
    boshi = time.perf_counter()
    natija = await asyncio.gather(taom("osh", 0.2), taom("salat", 0.05), taom("choy", 0.1))
    print(natija, "0.3 dan tez:", time.perf_counter() - boshi < 0.3)


asyncio.run(main())''',
                "out": '''osh boshlandi
salat boshlandi
choy boshlandi
salat tayyor
choy tayyor
osh tayyor
['OSH', 'SALAT', 'CHOY'] 0.3 dan tez: True''',
                "lines": [(5, "`async def` — **korutina** funksiya. Chaqirilganda bajarilmaydi, korutina obyektini beradi."),
                          (7, "`await` — \"kutyapman, boshqalar ishlasin\". `asyncio.sleep` — kutishning o'rinbosari (tarmoq, baza)."),
                          (14, "`gather` uchalasini birga boshlaydi. Natijalar **yozilgan** tartibda qaytadi, tayyor bo'lgan tartibda emas."),
                          (18, "Asinxron dunyoning eshigi: bir marta chaqiriladi.")],
            }),
            ("warn", "`time.sleep()` va `requests.get()` `async` ichida **hammani** to'xtatadi. `await asyncio.sleep()` va async kutubxonalar (`httpx.AsyncClient`) ishlating. Batafsil — FastAPI kursining 2-mavzusi."),
            ("h", "Ketma-ket await — birga emas"),
            ("code", {
                "code": '''import asyncio
import time


async def sorov(n):
    await asyncio.sleep(0.1)
    return n * n


async def main():
    t = time.perf_counter()
    a = [await sorov(i) for i in range(3)]
    ketma_ket = time.perf_counter() - t

    t = time.perf_counter()
    async with asyncio.TaskGroup() as guruh:
        vazifalar = [guruh.create_task(sorov(i)) for i in range(3)]
    birga = time.perf_counter() - t
    print(a, [v.result() for v in vazifalar], "birga kamida 2 baravar tez:", ketma_ket > 2 * birga)


asyncio.run(main())''',
                "out": '''[0, 1, 4] [0, 1, 4] birga kamida 2 baravar tez: True''',
                "lines": [(12, "Har biri tugagach keyingisi boshlanadi: 0.3 soniya."),
                          (16, "`TaskGroup` (3.11+): ichida boshlangan hamma vazifalar `with` tugaguncha kutiladi."),
                          (17, "`create_task` — vazifani **darrov** fonda boshlaydi.")],
            }),
            ("summary", [
                "`async def` + `await`; kirish eshigi — `asyncio.run(main())`.",
                "Ketma-ket `await` — navbat; `gather`/`TaskGroup` — birga.",
                "Bloklovchi kod hammani to'xtatadi.",
            ]),
        ],
        "exercises": [
            ("Korutinani kutish kalit so'zi?", ["await"]),
            ("Natija nima?\n`import asyncio`\n`async def f(): return 5`\n`print(asyncio.run(f()))`", ["5"], "import asyncio\nasync def f(): return 5\nprint(asyncio.run(f()))"),
            ("Bir nechtasini birga kutuvchi `asyncio` funksiyasi?", ["gather", "asyncio.gather"]),
        ],
        "quiz": [
            ("`async def f()` ni `f()` deb chaqirish?", ["Korutina obyekti", "Natija", "None", "Xato"], "await kerak."),
            ("asyncio nimani tezlashtiradi?", ["Kutishni", "Hisoblashni", "Diskni", "Hammasini"], "I/O."),
            ("`async` ichida `time.sleep(5)`?", ["Hamma vazifa to'xtaydi", "Faqat shu", "Xato", "Tezroq"], "Bloklaydi."),
            ("`gather` natijalari tartibi?", ["Yozilgan tartibda", "Tugash tartibida", "Tasodifiy", "Teskari"], "Argumentlar."),
            ("Ketma-ket uch `await` (har biri 1 s)?", ["~3 s", "~1 s", "0", "9 s"], "Navbat."),
            ("`create_task` qachon boshlaydi?", ["Darrov (fonda)", "await da", "Oxirida", "Hech qachon"], "Keyingi bo'shliqda."),
        ],
    },
    {
        "id": "31.2",
        "title": "Vaqt chegarasi, navbat, xatolar va bekor qilish",
        "body": [
            ("h", "Vaqt chegarasi va cheklash"),
            ("code", {
                "code": '''import asyncio

hozir = eng_kop = 0


async def yukla(n, cheklov):
    global hozir, eng_kop
    async with cheklov:
        hozir += 1
        eng_kop = max(eng_kop, hozir)
        await asyncio.sleep(0.02)
        hozir -= 1
        return n


async def main():
    try:
        async with asyncio.timeout(0.05):
            await asyncio.sleep(1)
    except TimeoutError:
        print("juda uzoq, voz kechdik")
    cheklov = asyncio.Semaphore(3)
    natija = await asyncio.gather(*(yukla(i, cheklov) for i in range(10)))
    print(sum(natija), "bir vaqtda ko'pi:", eng_kop)


asyncio.run(main())''',
                "out": '''juda uzoq, voz kechdik
45 bir vaqtda ko'pi: 3''',
                "lines": [(18, "0.05 soniyada tugamasa — `TimeoutError`, ichidagi vazifa bekor qilinadi. Tarmoq ishlarida **har doim** chegara qo'ying."),
                          (22, "Semafor: bir vaqtda ko'pi bilan 3 ta. Serverni yoki saytni yuklab yubormaslik uchun.")],
            }),
            ("h", "Navbat: ishlab chiqaruvchi va iste'molchi"),
            ("code", {
                "code": '''import asyncio


async def ishchi(nom, navbat, natija):
    while True:
        n = await navbat.get()
        await asyncio.sleep(0.01)
        natija.append(n * n)
        navbat.task_done()


async def main():
    navbat, natija = asyncio.Queue(maxsize=5), []
    ishchilar = [asyncio.create_task(ishchi(f"i{i}", navbat, natija)) for i in range(3)]
    for n in range(8):
        await navbat.put(n)
    await navbat.join()
    for i in ishchilar:
        i.cancel()
    await asyncio.gather(*ishchilar, return_exceptions=True)
    print(sorted(natija))


asyncio.run(main())''',
                "out": '''[0, 1, 4, 9, 16, 25, 36, 49]''',
                "lines": [(6, "Navbat bo'sh bo'lsa — kutadi, boshqalar ishlayveradi."),
                          (13, "`maxsize=5` — to'lsa, qo'shuvchi kutadi: xotira to'lib ketmaydi."),
                          (17, "Hamma ish tugaguncha kutish."),
                          (19, "Ishchilar cheksiz siklda — bekor qilamiz."),
                          (20, "`return_exceptions=True` — bekor bo'lish xatosi natija sifatida qaytsin.")],
            }),
            ("h", "Xatolar"),
            ("code", {
                "code": '''import asyncio


async def ish(n):
    await asyncio.sleep(n / 100)
    if n == 2:
        raise ValueError(f"{n}-ish buzildi")
    return n


async def main():
    print(await asyncio.gather(ish(1), ish(2), ish(3), return_exceptions=True))
    try:
        async with asyncio.TaskGroup() as g:
            v = [g.create_task(ish(i)) for i in (1, 2, 30)]
    except* ValueError as guruh:
        print([str(x) for x in guruh.exceptions], [x.cancelled() for x in v])


asyncio.run(main())''',
                "out": '''[1, ValueError('2-ish buzildi'), 3]
['2-ish buzildi'] [False, False, True]''',
                "lines": [(12, "Xatolar natijalar orasida qaytadi, qolgan ishlar davom etadi."),
                          (16, "`TaskGroup` da bitta xato — qolganlari **bekor**: uzun (30) ish kutilmadi. `except*` — xatolar guruhidan ushlash.")],
            }),
            ("h", "Async iteratsiya va oddiy funksiya"),
            ("code", {
                "code": '''import asyncio
import time


async def xabarlar(n):
    for i in range(n):
        await asyncio.sleep(0.005)
        yield f"xabar-{i}"


def eski_kutubxona(x):
    time.sleep(0.05)
    return x + 1


async def main():
    print([x async for x in xabarlar(3)])
    t = time.perf_counter()
    r = await asyncio.gather(*(asyncio.to_thread(eski_kutubxona, i) for i in range(3)))
    print(r, time.perf_counter() - t < 0.13)


asyncio.run(main())''',
                "out": '''['xabar-0', 'xabar-1', 'xabar-2']
[1, 2, 3] True''',
                "lines": [(5, "Async generator: `async for` bilan o'qiladi — masalan, jonli xabarlar oqimi."),
                          (19, "Bloklovchi eski funksiyani alohida **oqimga** yuboramiz — asosiy sikl bo'sh qoladi.")],
            }),
            ("summary", [
                "`asyncio.timeout(s)` — chegara; `Semaphore(n)` — cheklash.",
                "`Queue` — ishlab chiqaruvchi/iste'molchi.",
                "`gather(return_exceptions=True)` yoki `TaskGroup` + `except*`.",
                "Bloklovchi kod — `asyncio.to_thread`.",
            ]),
        ],
        "exercises": [
            ("Vaqt chegarasi kontekst menejeri: `asyncio.____(5)`", ["timeout"]),
            ("Bir vaqtdagi ishlar sonini cheklovchi klass: `asyncio.____(3)`", ["Semaphore"]),
            ("Bloklovchi funksiyani oqimga yuborish: `asyncio.____(f)`", ["to_thread"]),
        ],
        "quiz": [
            ("`asyncio.timeout` tugasa?", ["TimeoutError", "None", "Kutadi", "Dastur o'chadi"], "Ichidagisi bekor."),
            ("Semafor nima uchun?", ["Bir vaqtdagi ishni cheklash", "Tezlatish", "Xato ushlash", "Saralash"], "Serverni asrash."),
            ("TaskGroup'da bitta xato?", ["Qolganlari bekor", "Davom etadi", "Jim", "Qayta urinadi"], "Xavfsiz."),
            ("`Queue(maxsize=5)` to'lsa `put`?", ["Kutadi", "Xato", "Eskisini o'chiradi", "Kengayadi"], "Bosim."),
            ("`async for` nima bilan?", ["Async generator", "list", "range", "dict"], "await qadamlar."),
            ("`return_exceptions=True`?", ["Xatolar natija sifatida qaytadi", "Xato yashiriladi", "To'xtaydi", "Log"], "Qolgani davom etadi."),
        ],
    },
]

HOMEWORK = [
    "1) 10 ta soxta sayt (`asyncio.sleep` turli vaqt) — hammasini semafor (3) va har biriga 2 soniya chegara bilan \"yuklang\"; natijalarni jadvalda chiqaring.",
    "2) Async navbat bilan \"restoran\": 2 ofitsiant buyurtma qo'shadi, 3 oshpaz pishiradi.",
    "3) Telegram bot skeletini o'ylang: xabarlar async generatordan kelsin, har biri alohida vazifada qayta ishlansin.",
]

EXTRA = [
    ("`await` qayerda ishlaydi?", ["async def ichida", "Hamma joyda", "Klassda", "Modulda"], "Boshqa joyda SyntaxError."),
    ("asyncio nechta oqimda?", ["Bitta", "CPU soni", "40", "Cheksiz"], "Event loop."),
    ("Og'ir hisob uchun asyncio?", ["Yordam bermaydi", "Tezlatadi", "Shart", "Xato"], "Jarayon kerak."),
    ("`task.cancel()`?", ["Vazifani bekor qiladi", "Kutadi", "Natija oladi", "Boshlaydi"], "CancelledError."),
    ("FastAPI nimaga qurilgan?", ["asyncio (ASGI)", "Flask", "Django", "threading yolg'iz"], "Ko'prik."),
    ("`asyncio.run` necha marta?", ["Odatda bir marta", "Har funksiyada", "Siklda", "Hech qachon"], "Kirish eshigi."),
]
