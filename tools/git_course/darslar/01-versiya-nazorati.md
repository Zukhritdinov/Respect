---
title: Versiya nazorati va Git nima
module: Boshlash
goal: Versiya nazorati qanday muammoni hal qilishini, uning turlarini va Git nega paydo bo'lganini tushunish.
---
Tasavvur qiling, siz bir loyiha ustida ishlayapsiz. Kecha hammasi ishlayotgan edi, bugun bir joyini o'zgartirdingiz va endi hech narsa ishlamay qoldi. "Kechagi holatga qaytsam bo'lardi" deb o'ylaysiz — lekin eski kod allaqachon o'chib ketgan.

Yoki boshqa holat: jamoada uch kishi bir faylni o'zgartiryapti. Kim qaysi qatorni, qachon va nega o'zgartirganini hech kim bilmaydi. Kimdir birovning ishini bilmasdan ustiga yozib yuboradi.

**Versiya nazorati tizimi** (inglizcha *version control system*, qisqasi VCS) — ana shu muammolarni hal qiladi. U fayllaringizning har bir o'zgarishini **vaqt bo'yicha** yozib boradi. Shunda siz istalgan paytda:

- loyihani oldingi istalgan holatiga **qaytara olasiz**;
- kim, qachon, nimani va **nega** o'zgartirganini ko'ra olasiz;
- jamoa bo'lib bir vaqtda ishlaganda bir-biringizning ishingizni **yo'qotmaysiz**.

## Qo'lda nusxalash — yomon yo'l

Versiya nazoratini bilmagan ko'pchilik fayllarni qo'lda nusxalaydi:

```text
loyiha/
loyiha-nusxa/
loyiha-oxirgi/
loyiha-oxirgi-v2/
loyiha-oxirgi-v2-ROSTDAN-OXIRGI/
```

Bu usul juda xatarli: qaysi papka eng yangisi ekanini tez unutasiz, tasodifan noto'g'ri papkani ustiga yozasiz, va jamoada umuman ishlamaydi. Versiya nazorati aynan shuni tartibli va ishonchli qiladi.

## Versiya nazoratining uch avlodi

Tarixda versiya nazorati uch bosqichda rivojlandi.

### 1. Lokal tizimlar

Eng oddiy usul — o'zgarishlarni bitta kompyuterning o'zida, maxsus bazada saqlash (masalan, eski **RCS** dasturi). Kamchiligi aniq: hammasi bitta kompyuterda. Agar disk buzilsa, hamma tarix yo'qoladi. Va boshqalar bilan ishlab bo'lmaydi.

### 2. Markazlashgan tizimlar

Keyin **markazlashgan** tizimlar paydo bo'ldi (masalan, **SVN**, **CVS**). Bu yerda bitta markaziy **server** bor, unda butun loyiha va uning tarixi turadi. Hamma shu serverdan fayllarni oladi va unga o'zgarishlarni yuboradi.

| Afzalligi | Kamchiligi |
|---|---|
| Hamma kim nima qilayotganini ko'radi | Server o'chsa — hech kim ishlay olmaydi |
| Boshqarish oson | Server diski buzilsa — butun tarix yo'qoladi (zaxira bo'lmasa) |
| | Internetsiz ishlab bo'lmaydi |

Asosiy muammo — **bitta zaif nuqta**: hamma narsa bitta serverga bog'liq.

### 3. Taqsimlangan tizimlar

Eng zamonaviy yondashuv — **taqsimlangan** tizimlar (inglizcha *distributed*). **Git** ham shulardan biri. Bu yerda har bir dasturchining kompyuterida loyihaning **to'liq nusxasi**, butun tarixi bilan birga turadi.

Buning ma'nosi:

- server o'chsa ham, har kimdagi nusxa — to'liq zaxira. Istalgan nusxadan serverni tiklash mumkin;
- ko'p amallarni **internetsiz**, o'z kompyuteringizda bajarasiz — shuning uchun juda tez;
- turli yo'llar bilan hamkorlik qilish mumkin.

::: info Taqsimlangan degani serversiz degani emas
Amalda ko'pchilik baribir bitta umumiy serverdan (masalan, GitHub) foydalanadi — qulay bo'lgani uchun. Farqi shundaki, bu server **majburiy emas**: u shunchaki hammaning nusxalarini bir joyda uchrashtirish uchun kerak, xolos.
:::

## Git qayerdan kelgan

Git'ni 2005-yilda **Linus Torvalds** (Linux operatsion tizimining asoschisi) yaratgan. Linux yadrosi ustida juda ko'p dasturchi ishlardi va ularga tez, ishonchli, taqsimlangan tizim kerak edi. Mavjud vositalar bu talablarni qondirmadi, shuning uchun ular o'zlarining tizimini yozishdi.

Git loyihaning asosiy maqsadlari quyidagilar edi:

- **tezlik** — amallar deyarli bir zumda bajarilsin;
- **oddiy ichki tuzilish** — ishonchli va tushunarli bo'lsin;
- **ko'p tarmoqli (branch) ishlashni qo'llab-quvvatlash** — parallel ishlash oson bo'lsin;
- **to'liq taqsimlangan** bo'lsin;
- katta loyihalarni ham bemalol ko'tarsin.

Bugun Git — dunyodagi eng mashhur versiya nazorati tizimi. Deyarli har bir dasturchi uni bilishi shart.

::: tip Git va GitHub bir narsa emas
**Git** — bu kompyuteringizda ishlaydigan dastur (versiya nazorati tizimi). **GitHub** — bu Git loyihalaringizni internetda saqlash va ulashish uchun mo'ljallangan sayt (xizmat). GitHub Git'dan foydalanadi, lekin ular bir narsa emas. Bu kursda avval Git'ni, keyin GitHub'ni o'rganamiz.
:::

@test
? Versiya nazorati tizimi birinchi navbatda nimani hal qiladi?
+ Fayllar o'zgarishini vaqt bo'yicha saqlash va eski holatga qaytarish imkonini beradi
- Kodni avtomatik tez ishlatadi
- Dasturdagi xatolarni o'zi tuzatadi
- Internet tezligini oshiradi
> Versiya nazorati — o'zgarishlar tarixini yozib boruvchi tizim: qaytarish, taqqoslash va jamoa ishi uchun.

? Fayllarni "loyiha-oxirgi-v2" kabi qo'lda nusxalash nega yomon usul?
+ Qaysi nusxa yangi ekani chalkashadi, xato ustiga yozish oson va jamoada ishlamaydi
- Disk joyini umuman egallamaydi
- Git buni taqiqlaydi
- Nusxalash juda sekin ishlaydi
> Qo'lda nusxalash tartibsiz va xatarli; versiya nazorati buni ishonchli qiladi.

? Markazlashgan tizimlarning (masalan, SVN) asosiy kamchiligi nima?
+ Hammasi bitta serverga bog'liq: server buzilsa, ishlash to'xtaydi yoki tarix yo'qolishi mumkin
- Umuman tarix saqlamaydi
- Faqat bitta odam ishlata oladi
- Fayllarni shifrlaydi
> Markaziy server — yagona zaif nuqta: u ishdan chiqsa, hamma ta'sirlanadi.

? Taqsimlangan tizimda (Git) har bir dasturchining kompyuterida nima turadi?
+ Loyihaning to'liq nusxasi, butun tarixi bilan birga
- Faqat oxirgi faylning nusxasi
- Faqat o'zgarishlar ro'yxati, fayllarsiz
- Hech narsa; hammasi faqat serverda
> Har kimdagi to'liq nusxa — ayni paytda to'liq zaxira hamdir.

? Git'ni kim va qanday maqsadda yaratgan?
+ Linus Torvalds — Linux yadrosi ustida ishlash uchun tez va taqsimlangan tizim kerak bo'lgani uchun
- Microsoft — Windows uchun
- GitHub kompaniyasi — o'z saytini sotish uchun
- Google — qidiruv tizimi uchun
> Git 2005-yilda Linus Torvalds tomonidan Linux yadrosi ehtiyojlari uchun yaratilgan.

? Git bilan GitHub orasidagi farq nima?
+ Git — kompyuterdagi versiya nazorati dasturi; GitHub — loyihalarni internetda saqlash va ulashish xizmati
- Ular bir xil narsaning ikki nomi
- Git — sayt, GitHub — dastur
- GitHub Git'siz ham ishlaydi, ular bog'liq emas
> Git — dastur, GitHub — Git loyihalari uchun onlayn xizmat. Ikkalasi boshqa-boshqa.

? Nega taqsimlangan tizimda ko'p amallar juda tez bajariladi?
+ Chunki ular internetsiz, o'z kompyuteringizdagi to'liq nusxada bajariladi
- Chunki server juda kuchli bo'ladi
- Chunki fayllar siqilgan bo'ladi
- Chunki Git kamroq fayl saqlaydi
> Lokal nusxada ishlagani uchun tarmoqni kutish shart emas — shuning uchun tez.
@end
