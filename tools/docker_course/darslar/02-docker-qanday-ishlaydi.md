---
title: Docker qanday ishlaydi
module: Nega Docker?
goal: Konteyner va virtual mashina farqini, Docker nega yengilligini hamda Image va Container tushunchalarini bilish.
---
O'tgan darsda Docker nega kerakligini ko'rdik. Endi u **qanday** ishlashini tushunamiz — ayniqsa nega u virtual mashinadan ancha yengil ekanini.

## Virtual mashina (VM) yo'li

An'anaviy usulda har bir izolyatsiya qilingan muhit uchun alohida **Virtual Mashina** ko'tariladi. Har bir VM ning o'zining to'liq **operatsion tizimi** (Guest OS) bo'ladi — ya'ni butun boshli Windows yoki Linux har bir ilova uchun qaytadan yuklanadi.

Natijada:

- har bir muhit juda ko'p **xotira (RAM) va protsessor (CPU)** yeydi;
- ishga tushishi **sekin** — operatsion tizim to'liq boot bo'lishi kerak;
- bitta serverda ko'p VM yurgizish qiyin.

## Docker (konteyner) yo'li

Docker esa butun operatsion tizimni qaytadan yuklamaydi. U kompyuteringizning (Host OS) **yadrosini — kernelini — ulashgan holda** ishlatadi. Ya'ni konteynerlar bitta umumiy yadro ustida, lekin bir-biridan izolyatsiya qilingan holda ishlaydi.

Shuning uchun konteyner:

- **yengil** — ortiqcha operatsion tizim yo'q, faqat ilova va uning qaramliklari;
- **tez** — soniyalar (ba'zan sekundning ulushi) ichida ishga tushadi;
- **zich** — bitta serverda o'nlab konteynerlarni bemalol yurgizish mumkin.

::: info VM — alohida uylar, konteyner — bitta binodagi xonalar
Virtual mashina har bir ilovaga **alohida uy** qurgandek: har birining o'z poydevori, devori, kommunikatsiyasi (OT) bor — qimmat va og'ir. Konteyner esa bitta binodagi **alohida xonalar** kabi: devor (izolyatsiya) bor, lekin poydevor va kommunikatsiya (kernel) umumiy — arzon va tez.
:::

## Image nima

**Docker Image** — bu sizning dasturingiz va u ishlashi uchun kerak bo'lgan hamma narsaning **"retsepti" yoki chizmasi**.

- Bu faqat **o'qish uchun** (read-only) shablon — uni o'zgartirib bo'lmaydi.
- Masalan: ilovangizning kodi, Python 3.12 muhiti va operatsion tizimning minimal qismi bitta Image ichida saqlanishi mumkin.
- Image'lar ketma-ket **qatlamlardan (layers)** tashkil topadi. Har bir Dockerfile buyrug'i bitta qatlam qo'shadi — bu keyinroq (Dockerfile mavzusida) muhim bo'ladi.

## Container nima

**Docker Container** — bu Image'ning **jonli, ishlab turgan nusxasi**. Agar Image arxitektura chizmasi bo'lsa, Container shu chizma asosida qurilgan tayyor uydir.

- Bitta Image'dan **xohlagancha** Container yaratish mumkin.
- Container'ni ishga tushirish, to'xtatish, o'chirish va qayta tiklash mumkin.
- Masalan, PostgreSQL uchun bitta Image yuklab olib, undan bir nechta alohida ishlab turgan ma'lumotlar bazasi (Container) ko'tarishingiz mumkin.

::: warn Container o'chsa, ichidagi ma'lumot ham o'chadi
Container to'xtatilsa ham turadi, lekin **o'chirilsa** — ichidagi hamma ma'lumot (masalan, bazadagi yozuvlar) yo'qoladi. Buni oldini olish uchun **Volumes** (ma'lumotni tashqarida saqlash) ishlatiladi — alohida mavzuda o'rganamiz.
:::

## Qisqacha: Image va Container

| | Image | Container |
|---|---|---|
| Nima | Chizma / retsept | Jonli nusxa |
| Holati | O'zgarmas (read-only) | Ishlab turadi, o'zgaradi |
| Nechta | Bitta | Bir Image'dan ko'p |
| O'xshatish | Oshpaz retsepti | Tayyorlangan ovqat |

Keyingi mavzuda Docker'ni kompyuterga o'rnatib, birinchi konteynerni haqiqatda ishga tushiramiz.

@test
? Virtual mashina (VM) har bir muhit uchun nimani qaytadan yuklaydi?
+ To'liq operatsion tizimni (Guest OS)
- Faqat ilovaning kodini
- Internet brauzerini
- Hech narsani
> Shu sababli VM ko'p resurs yeydi va sekin ishga tushadi.

? Docker konteyneri nimani ulashib ishlatadi va shu bilan yengil bo'ladi?
+ Host operatsion tizimning yadrosini (kernel)
- Boshqa kompyuterning protsessorini
- Internet tezligini
- Foydalanuvchi parolini
> Kernel umumiy bo'lgani uchun ortiqcha OT yuklanmaydi — konteyner yengil va tez.

? Docker Image nima?
+ Dastur va qaramliklarning o'qish uchun mo'ljallangan (read-only) chizmasi
- Ishlab turgan jonli dastur
- Ma'lumotlar bazasining o'zi
- Internet sahifasi
> Image — retsept/chizma; uni o'zgartirib bo'lmaydi.

? Docker Container nima?
+ Image'ning jonli, ishlab turgan nusxasi
- Dasturning chizmasi
- Operatsion tizimning nomi
- Faqat matn fayli
> Image chizma bo'lsa, Container shu chizma asosidagi tayyor, ishlayotgan nusxa.

? Bitta Image'dan nechta Container yaratish mumkin?
+ Xohlagancha — ko'p
- Faqat bitta
- Faqat ikkita
- Hech qanaqa
> Bitta Image'dan (masalan PostgreSQL) ko'p alohida Container ko'tarish mumkin.

? Nega konteyner virtual mashinadan tez ishga tushadi?
+ Butun OT boot bo'lmaydi — faqat ilova va qaramliklar ishga tushadi
- Internet tezroq bo'lgani uchun
- Kodi kamroq bo'lgani uchun
- Protsessor kuchliroq bo'lgani uchun
> VM OT ni to'liq yuklaydi, konteyner esa mavjud kernel ustida darhol ishga tushadi.

? Container o'chirilsa, ichidagi ma'lumotga nima bo'ladi?
+ Yo'qoladi — agar Volume ishlatilmagan bo'lsa
- Avtomatik saqlanib qoladi
- Internetga yuklanadi
- Image'ga ko'chadi
> Ma'lumotni saqlab qolish uchun Volumes ishlatiladi (keyingi mavzularda).
@end
