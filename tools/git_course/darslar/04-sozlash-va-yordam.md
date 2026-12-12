---
title: Birinchi sozlash va yordam olish
module: Boshlash
goal: Git'ni ism va email bilan sozlash, asosiy sozlamalarni ko'rish va Git'dan yordam olishni bilish.
---
Git'ni o'rnatgandan keyin, u bilan ishlashni boshlashdan oldin bir marta **sozlab olish** kerak. Eng muhimi — o'zingizning ism va email'ingizni kiritish. Buni bir marta qilasiz, keyin har safar takrorlash shart emas.

## Nega ism va email kerak

Har safar o'zgarishni saqlaganingizda (commit qilganingizda), Git o'sha commitga **kim qilgani** haqida ma'lumot — ism va email'ni yozib qo'yadi. Shunda keyinchalik tarixga qaraganda, har bir o'zgarishni kim kiritganini bilib olasiz. Shuning uchun sozlashni aynan shundan boshlaymiz.

## Ism va email'ni sozlash

Terminalni (Git Bash) oching va quyidagi ikki buyruqni yozing — o'z ismingiz va email'ingizni qo'yib:

```bash
git config --global user.name "Abduvahob Zuhritdinov"
git config --global user.email "abduvahob@example.com"
```

Bu yerda:

- `git config` — Git sozlamalarini o'zgartiradigan buyruq;
- `--global` — bu sozlama **butun kompyuteringiz** uchun, hamma loyihalarga amal qiladi degani. Shuning uchun uni bir marta qilasiz;
- `user.name` va `user.email` — aynan o'zgartirayotgan sozlama nomlari;
- qo'shtirnoq ichidagisi — siz qo'yadigan qiymat.

::: tip Email qaysi bo'lsin?
Agar keyinchalik GitHub'dan foydalanmoqchi bo'lsangiz, bu yerga GitHub'da ro'yxatdan o'tган email'ingizni yozgan ma'qul. Shunda commitlaringiz GitHub'da sizning hisobingizga to'g'ri bog'lanadi.
:::

## Boshqa foydali sozlamalar

Ikkita yana foydali sozlama bor (ixtiyoriy, lekin tavsiya etiladi).

**Asosiy branch nomi.** Yangi loyiha ochganda, Git birinchi branchga nom beradi. Ko'pchilik uni `main` deb qo'yadi:

```bash
git config --global init.defaultBranch main
```

(Branch nima ekanini keyingi boblarda o'rganamiz — hozircha bu shunchaki sozlama.)

**Matn muharriri.** Git ba'zan sizdan matn (masalan, commit izohi) yozishni so'raganda, muharrir ochadi. Uni o'zingizga qulayiga o'zgartirishingiz mumkin. Masalan, VS Code uchun:

```bash
git config --global core.editor "code --wait"
```

Buni hozir qilish shart emas — standart muharrir ham ishlaydi.

## Sozlamalarni tekshirish

Qilgan sozlamalaringizni ko'rish uchun:

```bash
git config --list
```

Bu buyruq hamma sozlamalarni ro'yxat qilib chiqaradi, masalan:

```text
user.name=Abduvahob Zuhritdinov
user.email=abduvahob@example.com
init.defaultbranch=main
```

Faqat bitta sozlamani ko'rmoqchi bo'lsangiz, uning nomini yozing:

```bash
git config user.name
```

Natijada faqat o'sha qiymat chiqadi:

```text
Abduvahob Zuhritdinov
```

## Yordam olish

Git juda ko'p buyruqqa ega va hammasini yodlash shart emas. Istalgan buyruq haqida to'liq ma'lumotni Git'ning o'zidan olishingiz mumkin. Buning uch yo'li bor:

```bash
git help config
git config --help
git config -h
```

Birinchi ikkitasi bir xil — buyruqning **to'liq qo'llanmasini** ochadi (ba'zan brauzerda). Oxirgisi (`-h`) esa **qisqa yordamni** — asosiy variantlar ro'yxatini terminalning o'zida tezda chiqaradi.

::: info `-h` ni eslab qoling
Amalda eng ko'p ishlatiladigani — `git <buyruq> -h`. Masalan, `git commit -h` yoki `git log -h`. U tez va qisqa, buyruqni qanday ishlatishni darhol eslatadi. Buyruqni unutib qolsangiz, shu yetarli bo'ladi.
:::

## Qisqa xulosa

Git'ni birinchi marta ishlatishdan oldin:

1. ism va email'ni sozlang (`git config --global user.name` va `user.email`);
2. ixtiyoriy: asosiy branch nomi va muharrirni sozlang;
3. tekshiring: `git config --list`;
4. biror narsani unutsangiz: `git <buyruq> -h`.

Shu bilan Git ishlashga to'liq tayyor. Keyingi bobda birinchi loyihamizni ochib, haqiqiy commitlar qilishni boshlaymiz.

@test
? Git'ni o'rnatgandan keyin eng avval nimani sozlash kerak?
+ O'z ism va email'ingizni
- Ekran rangini
- Internet tezligini
- Parolni
> `user.name` va `user.email` har commitga yoziladi, shuning uchun eng avval shular sozlanadi.

? Ism va email har commitga nega yoziladi?
+ Har bir o'zgarishni kim kiritganini bilish uchun
- Git'ni tezlashtirish uchun
- Faylni shifrlash uchun
- Internetga ulanish uchun
> Shunda tarixga qaraganda, kim nima qilganini aniqlaysiz.

? `--global` sozlama nimani bildiradi?
+ Sozlama butun kompyuteringizga, hamma loyihalarga amal qiladi
- Sozlama faqat shu bitta faylga amal qiladi
- Sozlamani internetga yuboradi
- Sozlamani o'chiradi
> `--global` sozlamani bir marta qilib, hamma loyihalarda ishlatish imkonini beradi.

? Hamma sozlamalarni ro'yxat qilib ko'rish uchun qaysi buyruq?
+ `git config --list`
- `git config --all`
- `git show config`
- `git list`
> `git config --list` joriy sozlamalarning hammasini chiqaradi.

? Faqat `user.name` qiymatini ko'rish uchun nima yozasiz?
+ `git config user.name`
- `git config --list user.name`
- `git name`
- `git show user.name`
> Sozlama nomini yozsangiz, Git faqat o'sha qiymatni chiqaradi.

? Biror buyruq haqida tez, qisqa yordamni terminalда olish uchun qaysi variant ishlatiladi?
+ `git <buyruq> -h`
- `git <buyruq> --full`
- `git find <buyruq>`
- `git ? <buyruq>`
> `-h` qisqa yordamni darhol chiqaradi; `--help` esa to'liq qo'llanmani ochadi.

? Yangi loyihalarda asosiy branch nomini `main` qilib qo'yadigan sozlama qaysi?
+ `git config --global init.defaultBranch main`
- `git config --global branch.name main`
- `git main`
- `git set branch main`
> `init.defaultBranch` yangi repozitoriyning birinchi branch nomini belgilaydi.
@end
