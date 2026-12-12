---
title: O'zgarishlarni saqlash: status, add, commit
module: Git asoslari
goal: Fayllar holatini ko'rish (git status), o'zgarishlarni indekslash (git add) va commit qilishni (git commit) o'rganish.
---
Bu — butun kursning eng muhim amaliy darsi. Git bilan kundalik ishingizning asosi aynan shu: **o'zgartirasiz → `git add` bilan belgilaysiz → `git commit` bilan saqlaysiz**. 2-darsdagi uch holatni (modified, staged, committed) eslang — endi ularni amalda ishlatamiz.

## git status — hozir nima bo'lyapti

`git status` — Git bilan ishlashda eng ko'p yoziladigan buyruq. U hozir repozitoriyda nima holat ekanini aytadi: qaysi fayllar o'zgargan, qaysilari saqlashga tayyor, qaysilari hali Git'ga tanish emas.

```bash
git status
```

Yangi, bo'sh repozitoriyda u shunday deydi:

```text
On branch main
No commits yet
nothing to commit
```

Endi papkaga yangi fayl yarataylik va yana `git status` yozaylik:

```bash
echo "Salom" > fayl.txt
git status
```

Natijada Git `fayl.txt` ni **Untracked files** (kuzatilmaydigan fayllar) ro'yxatida ko'rsatadi:

```text
Untracked files:
  fayl.txt
```

**Untracked** degani — Git bu faylni ko'ryapti, lekin hali kuzatmayapti. U haqida tarixda hech narsa yo'q.

## git add — saqlashga belgilash

Faylni keyingi suratga (commitga) kiritish uchun uni `git add` bilan **indeksga** (staging area) qo'shamiz:

```bash
git add fayl.txt
```

Endi `git status` boshqacha ko'rsatadi — fayl **Changes to be committed** (saqlashga belgilangan) bo'limiga o'tadi:

```text
Changes to be committed:
  new file: fayl.txt
```

Demak `fayl.txt` endi **staged** holatda — commit qilsak, suratga kiradi.

::: tip Hammasini birdan qo'shish
Bir nechta faylni birdan qo'shmoqchi bo'lsangiz, nuqta (`.`) hozirgi papkadagi hamma o'zgarishni bildiradi:

```bash
git add .
```

Lekin ehtiyot bo'ling: `git add .` hamma narsani qo'shadi. Nimani qo'shayotganingizni bilib qo'yish uchun avval `git status` yozib ko'rgan ma'qul.
:::

## git commit — suratni saqlash

Indeksdagi narsalarni bitta **surat** qilib saqlash — bu **commit**. Har commitga qisqa **izoh** (xabar) yoziladi: bu o'zgarishda nima qilganingiz.

```bash
git commit -m "Birinchi fayl qo'shildi"
```

Bu yerda:

- `git commit` — saqlash buyrug'i;
- `-m` — izohni to'g'ridan-to'g'ri shu yerda yozish degani (inglizcha *message*);
- qo'shtirnoq ichidagi — izohning o'zi.

Commitdan keyin fayl **committed** holatiga o'tadi — o'zgarish Git bazasida xavfsiz saqlandi. Endi `git status` "nothing to commit, working tree clean" (saqlashga hech narsa yo'q, hammasi toza) deydi.

::: info Yaxshi izoh yozing
Commit izohi — kelajakdagi o'zingizga (va jamoaga) xat. "tuzatish", "o'zgarish" kabi quruq izohlar foydasiz. Yaxshi izoh nima qilinganini aniq aytadi: "Login formasiga parol tekshiruvi qo'shildi". Shunda tarixga qaraganda har bir commit nimaligini tushunasiz.
:::

## To'liq misol

Mana bir loyihada odatiy ish qanday ketadi:

```bash
# fayllarni o'zgartirdingiz...
git status                      # nima o'zgarganini ko'ramiz
git add fayl.txt               # saqlamoqchi bo'lganlarni belgilaymiz
git status                      # tekshiramiz — endi "staged"
git commit -m "Izoh matni"     # suratga olamiz (saqlaymiz)
```

Bu to'rt buyruq — Git bilan ishlashning yuragi. Keyingi hamma narsa shu asosga quriladi.

## Nega add va commit alohida?

Boshida "nega to'g'ridan-to'g'ri saqlamaymiz, avval add qilib, keyin commit qilamiz?" degan savol tug'iladi. Sababi — **tanlash erkinligi**. Masalan, uchta faylni o'zgartirgan bo'lsangiz, lekin faqat ikkitasi bir mavzuga tegishli bo'lsa, faqat o'sha ikkitasini `git add` qilib, alohida commit qilasiz. Qolganini keyin alohida commit qilasiz. Shunda tarixingiz toza va mantiqiy bo'ladi.

@test
? Hozir repozitoriyda nima holat ekanini (qaysi fayl o'zgargan va h.k.) qaysi buyruq ko'rsatadi?
+ `git status`
- `git commit`
- `git log`
- `git show`
> `git status` joriy holatni — o'zgargan, belgilangan va kuzatilmaydigan fayllarni ko'rsatadi.

? Yangi yaratilgan, Git hali kuzatmaydigan fayl qaysi ro'yxatda chiqadi?
+ Untracked files (kuzatilmaydigan fayllar)
- Changes to be committed
- Committed files
- Deleted files
> Untracked — Git faylni ko'ryapti, lekin hali kuzatmayapti.

? Faylni keyingi commitga kiritish uchun belgilash qaysi buyruq bilan qilinadi?
+ `git add`
- `git commit`
- `git status`
- `git init`
> `git add` faylni indeksga (staging) qo'yadi.

? Indeksdagi o'zgarishlarni surat qilib saqlash qaysi buyruq?
+ `git commit`
- `git add`
- `git save`
- `git push`
> `git commit` staged o'zgarishlardan yangi surat (commit) yaratadi.

? `git commit -m "Izoh"` dagi `-m` nimani bildiradi?
+ Commit izohini (xabarini) shu yerda yozish
- Faylni o'chirish
- Ko'p fayl qo'shish
- Muharrirni ochish
> `-m` dan keyin qo'shtirnoq ichida commit izohi yoziladi.

? Hozirgi papkadagi barcha o'zgarishlarni birdan indeksga qo'shish uchun nima yozasiz?
+ `git add .`
- `git add all`
- `git commit .`
- `git add *.*`
> `git add .` hozirgi papkadagi hamma o'zgarishni qo'shadi (avval `git status` bilan tekshirgan ma'qul).

? Nega `git add` va `git commit` alohida ikki bosqich?
+ Saqlashga aynan qaysi o'zgarishlarni kiritishni tanlash imkonini berish uchun
- Git'ni sekinlashtirish uchun
- Internet uchun
- Hech qanday sababsiz
> Staging commitlarni toza va mantiqiy — faqat kerakli o'zgarishlardan iborat qilishga yordam beradi.

? Yaxshi commit izohi qanday bo'lishi kerak?
+ Nima qilinganini aniq aytadigan: "Login formasiga parol tekshiruvi qo'shildi"
- Imkon qadar qisqa: "o'zgarish"
- Bo'sh qoldirilgan
- Faqat sana
> Aniq izoh kelajakda tarixни tushunishga yordam beradi.
@end
