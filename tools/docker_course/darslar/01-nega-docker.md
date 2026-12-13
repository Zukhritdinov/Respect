---
title: Nega Docker kerak
module: Nega Docker?
goal: "Mening kompyuterimda ishlayotgandi" muammosini va Docker uni qanday hal qilishini tushunish.
---
Bu kursda siz **Docker**ni noldan o'rganasiz — bitta konteyner ishga tushirishdan to to'liq web-ilovani (backend, ma'lumotlar bazasi, Redis, Nginx) bitta buyruq bilan serverga joylashgacha. Boshlashdan oldin, umuman Docker nega kerakligini tushunib olaylik — chunki muammoni ko'rmasdan yechimning qadriga yetmaysiz.

## "Mening kompyuterimda ishlayotgandi!"

Dasturlashdagi eng mashhur va asabni buzadigan muammolardan biri shu gap bilan boshlanadi: *"It works on my machine"* — "mening kompyuterimda ishlayotgandi-ku!".

Tasavvur qiling, siz bitta FastAPI (yoki Django) loyihasini yozdingiz. U sizning noutbukingizda ajoyib ishlayapti. Sababi — sizda:

- aniq **Python 3.12** versiyasi o'rnatilgan;
- kerakli **kutubxonalar** to'g'ri versiyalarda turibdi;
- ma'lum bir **PostgreSQL** versiyasi ishlab turibdi.

Endi loyihani serverga (masalan, AWS yoki oddiy VPS) yuklaysiz — va u **ishlamay qoladi**. Nega? Chunki serverda boshqa Python versiyasi, eskirgan kutubxonalar yoki umuman boshqa operatsion tizim bo'lishi mumkin. Kodingiz bir xil, lekin **muhit** boshqacha.

::: warn Dependency Hell (qaramliklar jahannami)
Bitta serverda bitta loyiha Python 3.8, boshqasi Python 3.12 talab qilsa — ularni yonma-yon yurgizish bosh og'rig'iga aylanadi. Har xil loyiha har xil versiyadagi kutubxonalarni so'raydi va ular bir-biriga xalal beradi. Bu "dependency hell" deyiladi.
:::

## Docker nima

**Docker** — bu dasturni va u ishlashi uchun kerak bo'lgan **hamma narsani** (kod, runtime, kutubxonalar, sozlamalar) bitta **qutiga** — **konteynerga** — joylab beradigan platforma.

Bu qutining ichida dasturingiz uchun kerakli muhit to'liq mujassam. Shuning uchun konteyner qayerga borishidan qat'i nazar — xoh sizning noutbukingiz, xoh hamkasbingizning kompyuteri, xoh AWS serveri — **doim bir xil muhitda, bir xil ishlaydi**.

::: info Oddiy o'xshatish
Docker konteynerini **ko'chma qutiga** o'xshating. Siz uyingizdagi jihozni qutiga joylab, boshqa shaharga olib borsangiz — qutini ochganingizda ichidagi hammasi joyida. Docker ham dasturingizni "muhiti bilan birga" qadoqlab beradi: ko'chirganda hech narsa buzilmaydi.
:::

## Docker qayerda ishlatiladi

- **Deploy** — ilovani serverga bir xil muhitda, xatosiz chiqarish (eng ko'p shu uchun).
- **Jamoaviy ish** — yangi dasturchi jamoaga qo'shilganda muhitni soat-soatlab sozlamaydi: bitta `docker compose up` yozadi va butun tizim (backend, baza, Redis...) uning kompyuterida ishga tushadi.
- **Turli loyihalarni izolyatsiya qilish** — har bir loyiha o'z qutisida, bir-biriga xalal bermaydi.
- **Bir xil narsani ko'p marta ishga tushirish** — bitta bazadan o'nlab nusxani bemalol ko'tarish.

## Agar Docker ishlatmasak

Agar Docker bo'lmasa, har safar serverga chiqarganda qaramliklar muammosiga duch kelasiz. Xatolar ko'pincha faqat **serverda** — ya'ni eng noqulay paytda — paydo bo'ladi. Muhitni har bir kompyuterda qo'lda sozlash ko'p vaqt oladi va xatoga moyil.

Keyingi darsda Docker **qanday** ishlashini — virtual mashinadan nimasi bilan farq qilishini va nega bunchalik yengilligini ko'ramiz.

@test
? "It works on my machine" muammosi nimadan kelib chiqadi?
+ Kod bir xil bo'lsa ham, kompyuter va server muhiti (versiyalar, OT) har xil bo'lishidan
- Kodning o'zi noto'g'ri yozilganidan
- Internet sekinligidan
- Telegramning yangilanishidan
> Muammo kodda emas — muhitda: versiyalar, kutubxonalar, operatsion tizim farq qiladi.

? Docker asosan nima qiladi?
+ Dasturni muhiti bilan birga bitta konteynerga qadoqlaydi, u hamma joyda bir xil ishlaydi
- Kodni avtomatik yozib beradi
- Internetni tezlashtiradi
- Faqat ma'lumotlar bazasi yaratadi
> Docker kod + runtime + kutubxona + sozlamani bitta qutiga joylaydi.

? "Dependency hell" nima?
+ Turli loyihalar turli versiyadagi qaramliklarni talab qilib, bir-biriga xalal berishi
- Dasturdagi mantiqiy xato
- Serverning o'chib qolishi
- Juda ko'p konteyner ochilishi
> Masalan bitta loyiha Python 3.8, boshqasi 3.12 talab qilsa, ularni yonma-yon yurgizish qiyinlashadi.

? Yangi dasturchi jamoaga qo'shilganda Docker qanday yordam beradi?
+ Bitta `docker compose up` buyrug'i bilan butun muhit uning kompyuterida ishga tushadi
- Unga yangi kompyuter sotib beradi
- Kodni o'zi yozib beradi
- Internetni ulaydi
> Muhitni qo'lda sozlash o'rniga bitta buyruq bilan hammasi ko'tariladi.

? Konteyner boshqa kompyuterga ko'chirilganda nima bo'ladi?
+ Ichidagi muhit saqlanib qoladi va dastur bir xil ishlaydi
- Har safar qaytadan sozlash kerak bo'ladi
- Faqat Windowsda ishlaydi
- Ma'lumotlar o'chib ketadi
> Docker dasturni "muhiti bilan" qadoqlaydi, shuning uchun ko'chirilganda buzilmaydi.

? Docker ishlatmaslikning asosiy kamchiligi nima?
+ Har deployda qaramlik muammosi va faqat serverda chiqadigan xatolar ko'payadi
- Kod umuman ishlamaydi
- Internet o'chadi
- Python kerak bo'lmaydi
> Muhit har joyda qo'lda sozlangani uchun xatolar ko'payadi va ko'pincha serverda bilinadi.
@end
