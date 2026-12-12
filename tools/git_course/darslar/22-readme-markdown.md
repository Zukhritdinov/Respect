---
title: README va loyiha sahifasi (Markdown)
module: GitHub va hamkorlik
goal: README fayli nima uchun kerakligini va uni Markdown bilan yozishni bilish.
---
GitHub'даги har bir yaxshi loyihада **README** degan fayl bo'ladi. Bu — loyihangizning "yuzi". Bu darsда README nima uchun kerakligини va uни chiroyli qilib yozish usulини (Markdown) o'rganamiz.

## README nima

**README** (o'qing-meni) — loyihангиз haqида asosiy ma'lumotни beradigan fayl. Fayl nomi odatda `README.md` bo'ladi (katta harflar bilan). GitHub bu faylни loyiha sahifasида **avtomatik chiroyli ko'rsatadi** — kimdir loyihангизни ochganda, birinchi o'qiydigani shu.

Yaxshi README'да odatda shular bo'ladi:

- loyiha **nomи** va qisqa **tavsifi** (nima qiladi?);
- **qanday o'rnatish/ishga tushirish** kerakligi;
- **qanday ishlatish** (misollar);
- kim yozgani, aloqa.

::: info Nega README muhim?
README — loyihangizning birinchi taassuroti. Kimdir (ish beruvchi, hamkasb, foydalanuvchi) loyihангизни ochganда, kod emas, avval README'ни o'qiydi. Yaxshi README bo'lса, loyiha professional va tushunarli ko'rinadi. README'siz loyiha esa "tashlab qo'yilgan" taassurot qoldiradi.
:::

## Markdown nima

README'лар **Markdown** degan oddiy belgilash tiliда yoziladi. Markdown — oddiy matnни chiroyli formatlashning juda sodda usuli. `.md` kengaytmasи aynan "Markdown" degani.

G'oyasи: siz oddiy belgilar (`#`, `*`, `-`) qo'shasiz, GitHub ularни chiroyli ko'rinishga (sarlavha, qalin matn, ro'yxat) aylantiradi.

## Markdown asoslari

**Sarlavhalar** — `#` belgisи bilan. Nechta `#` bo'lса, sarlavha shuncha kichik:

```text
# Katta sarlavha (loyiha nomi)
## O'rta sarlavha (bo'lim)
### Kichik sarlavha
```

**Qalin va qiya matn:**

```text
**qalin matn**
*qiya matn*
```

**Ro'yxatlar** — har qatorда `-` bilan:

```text
- birinchi element
- ikkinchi element
- uchinchi element
```

**Kod** — teskari apostroflar (`` ` ``) orasида:

```text
`git status` kabi kichik kod matn ichida.
```

Kattaroq kod bloklари uch teskari apostrof orasида:

````text
```
git add .
git commit -m "Izoh"
```
````

**Havolalar:**

```text
[havola matni](https://example.com)
```

## Namuna README

Mana oddiy loyiha uchun to'liq README namunasи:

```text
# Mening Loyiham

Bu loyiha talabalarning davomatini hisoblaydi.

## O'rnatish

```
git clone https://github.com/men/loyiha.git
cd loyiha
```

## Ishlatish

Dasturни ishga tushirish uchun:

```
python main.py
```

## Muallif

Abduvahob — [GitHub profili](https://github.com/abduvahob)
```

## README'ni qo'shish

README — bu oddiy fayl, shuning uchun uni odatdagidek qo'shasiz (6-darsни eslang):

```bash
# README.md faylini matn muharririda yozdingiz
git add README.md
git commit -m "README qo'shildi"
git push
```

Push qilgandан keyin GitHub loyiha sahifangizда README'ни chiroyli ko'rinishда ko'rsatadi.

::: tip Markdown faqat README uchun emas
Markdown GitHub'ning hamma joyida ishlaydi — Issue'лар, Pull Request izohlari, kommentlarда ham. Shuningдek, bu Git kursining darslari ham Markdown bilan yozilgan! Bir marta o'rgansangiz, ko'p joyда asqotadi.
:::

@test
? README fayli nima uchun kerak?
+ Loyiha haqida asosiy ma'lumot berish uchun (loyihaning "yuzi")
- Kodni ishga tushirish uchun
- Parollarni saqlash uchun
- Fayllarni o'chirish uchun
> README — loyihani ochgan kishi birinchi o'qiydigan, uni tushuntiruvchi fayl.

? README fayli odatda qanday nomlanadi?
+ `README.md`
- `readme.txt` (majburan)
- `index.html`
- `main.py`
> `.md` — Markdown; GitHub `README.md` ni loyiha sahifasida chiroyli ko'rsatadi.

? Markdown nima?
+ Oddiy matnni sodda belgilar bilan chiroyli formatlash tili
- Dasturlash tili
- Git buyrug'i
- Rasm formati
> Markdown'да `#`, `*`, `-` kabi belgilar matnni sarlavha, qalin, ro'yxatga aylantiradi.

? Markdown'da katta sarlavha qanday yoziladi?
+ `# Sarlavha` (bitta `#` eng katta)
- `*Sarlavha*`
- `-Sarlavha`
- `(Sarlavha)`
> `#` lar soni ortgan sari sarlavha kichikroq bo'ladi.

? Markdown'da `**matn**` qanday ko'rinadi?
+ Qalin (bold) matn
- Qiya matn
- O'chirilgan matn
- Havola
> `**...**` qalin, `*...*` qiya matn qiladi.

? Markdown'da ro'yxat elementi qanday boshlanadi?
+ `- ` (chiziqcha va bo'sh joy) bilan
- `# ` bilan
- `* *` bilan
- `1# ` bilan
> Har qatorda `- element` ro'yxat yaratadi.

? Markdown GitHub'ning qayerida ishlaydi?
+ Deyarli hamma joyda — README, Issue, Pull Request, kommentlar
- Faqat README'да
- Faqat kod fayllarида
- Hech qayerда, faqat ko'rsatish uchun
> Markdown'ни bir marta o'rgansangiz, GitHub'ning ko'p joyida asqotadi.
@end
