---
title: Rebase: tarixni tekislash
module: Vetvlar (branch)
goal: Rebase nima ekanini, merge'dan farqini va "yuborilgan commitni rebase qilma" oltin qoidasini tushunish.
---
Bu — branch bobining oxirgi va eng "kuchli" darsi. **Rebase** — branchlarni birlashtirishning merge'ga muqobil yo'li. U tarixни toza va to'g'ri chiziq qilib saqlashga yordam beradi, lekin ehtiyotkorlik talab qiladi.

## Muammo: chalkash tarix

15-darsда ko'rgandek, ikkala branch ham oldinga ketганда, merge **merge commit** yaratadi. Agar jamoада ko'p merge bo'lsa, tarix daraxti chigal, "shox-shoxlangan" ko'rinishga keladi:

```text
*----*----A----M----*----M2----*
 \        /         /
  *----B----*------C
```

Ba'zan dasturchilar tarixни **to'g'ri, bitta chiziq** ko'rinishida saqlashni xohlaydi — o'qish osonroq bo'lsin uchun. Rebase aynan shuни qiladi.

## Rebase nima qiladi

**Rebase** sizning branchingizдaги commitlarni olib, ularни boshqa branch (odatda `main`) ning **oxiriga ko'chiradi** — go'yoki siz ishni endigina, eng so'nggi `main` dan boshlagandek.

Avval:
```text
  *----*----A        (main)
   \
    *----B           (sizning branch: B)
```

`git rebase main` dan keyin:
```text
  *----*----A----B'  (B main'ning oxiriga "ko'chdi")
```

Ko'ryapsizmi — endi tarix **to'g'ri chiziq**, merge commitsiz. `B'` — bu `B` ning yangi joydagi nusxasi.

Buyrug'i:

```bash
git switch xususiyat        # o'z branchingizga o'tasiz
git rebase main             # uni main'ning oxiriga ko'chirasiz
```

## Merge yoki rebase?

Ikkalasi ham branchlarни birlashtiradi, lekin natija boshqacha:

| | Natija |
|---|---|
| **merge** | Tarix asl holida qoladi, merge commit qo'shiladi (nima qachon bo'lgani aniq) |
| **rebase** | Tarix to'g'ri chiziq bo'ladi, toza va o'qish oson (lekin "qayta yozilgan") |

Ikkalasи ham to'g'ri — bu ko'proq **did va jamoa kelishuvi** masalasi. Ba'zi jamoalar har doim merge ishlatadi, ba'zilari rebase bilan tarixни toza saqlaydi.

::: tip Boshlash uchun maslahat
Yangi boshlovchi uchun **merge** xavfsizroq va tushunarliroq — shuни ishlating. Rebase nima ekanини bilib qo'ying, lekin ishonchingiz komil bo'lgунча undан ehtiyot bo'ling. Ayniqsa keyingi oltin qoidани unutmang.
:::

## Oltin qoida: yuborilganni rebase qilma

Bu — rebase bilan ishlashning **eng muhim qoidasi**:

> Serverга **yuborilган** (va boshqalar olган bo'lishi mumkin bo'lган) commitlarни **hech qachon rebase qilmang.**

Sababi: rebase commitlarни **qayta yaratadi** (yangi nusxasини — `B'` — yangi xesh bilan). Agar o'sha commitlarни boshqalar allaqachon olган bo'lsa, ularda eskisi, sizda yangisi bo'lиб qoladi — natijaда butun jamoада jiddiy chalkashlik kelib chiqadi.

Shuning uchun qoida oddiy:

- **faqat o'zingizда, hali hech kimга yubormagan** (lokal) commitlarni rebase qiling — bu xavfsiz;
- **allaqachon yuborilган** commitlarни esa rebase qilmang — ularни merge bilan birlashtiring.

::: warn Bu qoidani jiddiy oling
Bu — Git'ning eng mashhur "o'zini tutish" qoidalaridan biri. Yuborilган commitlarни rebase qilib, keyin majburlab qayta yuborish jamoadoshlaringizning ishини buzishi mumkin. Shubha bo'lsa — rebase emas, merge ishlating.
:::

## Bob yakuni

Tabriklaymiz — branchlar bobини tugatdingiz! Endi siz Git'ning eng kuchli qismини bilasiz:

- branch nima va nega yengil (`git branch`, HEAD);
- branch yaratish va almashish (`git switch -c`);
- birlashtirish (`git merge`, fast-forward va merge commit);
- konfliktlarни hal qilish;
- branchlarни boshqarish va "topic branch" uslubi;
- masofaviy branchlar (`git push -u`, tracking);
- rebase va uning oltin qoidasi.

Keyingi bobда **GitHub** bilan tanishamiz: kodni bulutда saqlash, Pull Request orqali hamkorlik va jamoада professional ishlash.

@test
? Rebase nima qiladi?
+ Branchingizdagi commitlarni boshqa branch (main) ning oxiriga ko'chiradi
- Branchni o'chiradi
- Faylni o'chiradi
- Internetni tezlashtiradi
> Rebase commitlarni "ko'chirib", tarixni to'g'ri chiziq qiladi.

? Merge va rebase natijasi qanday farq qiladi?
+ Merge merge commit qo'shadi (tarix asl holida); rebase tarixni to'g'ri chiziq qiladi (qayta yozadi)
- Ular bir xil natija beradi
- Merge branchni o'chiradi
- Rebase commitlarni yo'qotadi
> Ikkalasi ham birlashtiradi, lekin tarixning ko'rinishi boshqacha.

? Yangi boshlovchi uchun qaysi tavsiya etiladi?
+ Merge — xavfsizroq va tushunarliroq
- Rebase — har doim
- Hech qachon birlashtirmaslik
- Faqat `-D` bilan o'chirish
> Boshlash uchun merge ishlating; rebase'ni bilib qo'ying, lekin ehtiyot bo'ling.

? Rebase'ning oltin qoidasi nima?
+ Serverga yuborilgan (boshqalar olgan bo'lishi mumkin) commitlarni rebase qilmaslik
- Har doim rebase qilish
- Hech qachon merge qilmaslik
- Faqat main'ni rebase qilish
> Yuborilgan commitlarni rebase qilish jamoada jiddiy chalkashlik keltiradi.

? Nega yuborilgan commitlarni rebase qilish xavfli?
+ Chunki rebase commitlarni yangi xesh bilan qayta yaratadi; boshqalarda eskisi qolib, chalkashlik chiqadi
- Chunki rebase internetni o'chiradi
- Chunki rebase fayllarni o'chiradi
- Hech qanday xavf yo'q
> Boshqalar olgan commit qayta yozilsa, ularniki bilan sizniki mos kelmay qoladi.

? Qaysi commitlarni rebase qilish xavfsiz?
+ Faqat o'zingizda, hali hech kimga yubormagan (lokal) commitlarni
- Barcha commitlarni
- Faqat yuborilgan commitlarni
- Boshqalarning commitlarini
> Lokal, yuborilmagan commitlarni rebase qilish xavfsiz; yuborilganlari uchun merge ishlating.

? Shubha bo'lsa — rebase yoki merge?
+ Merge
- Rebase
- Ikkalasini birdan
- Hech qaysi
> Ishonchingiz komil bo'lmasa, xavfsizroq bo'lgan merge'ni tanlang.
@end
