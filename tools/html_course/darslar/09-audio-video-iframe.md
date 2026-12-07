---
title: Audio, video va iframe
module: Havolalar va media
goal: audio va video elementlarini atributlari (controls, autoplay, muted, loop, poster) bilan qo'llash, source va track, iframe orqali boshqa sahifani joylash.
mdn: Learn_web_development/Core/Structuring_content/HTML_video_and_audio, Web/HTML/Element/video, Web/HTML/Element/audio, Web/HTML/Element/iframe
---
Ilgari sahifaga video qo'yish uchun qo'shimcha plaginlar kerak edi. Bugun HTML ning o'zida `<video>` va `<audio>` bor.

## video

```html
<video src="dars.mp4" controls width="640" height="360" poster="muqova.jpg">
  Brauzeringiz videoni qo'llamaydi. <a href="dars.mp4">Yuklab oling</a>.
</video>
```

| Atribut | Vazifasi |
|---|---|
| `controls` | o'ynatish, pauza, ovoz tugmalarini ko'rsatadi |
| `poster` | video boshlanmaguncha ko'rinadigan rasm |
| `autoplay` | o'zi boshlanadi (ko'p brauzer faqat `muted` bilan ruxsat beradi) |
| `muted` | ovozsiz |
| `loop` | tugagach qaytadan boshlanadi |
| `preload` | oldindan qancha yuklash: `none`, `metadata`, `auto` |
| `playsinline` | telefonda to'liq ekranga o'tmasdan o'ynaydi |

`<video>` ichidagi matn faqat videoni umuman qo'llamaydigan eski brauzerlarda ko'rinadi.

@demo 220
<video controls width="320" height="180" poster="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' width='320' height='180'><rect width='320' height='180' fill='%230f172a'/><text x='95' y='98' font-size='20' fill='white' font-family='sans-serif'>Video muqovasi</text></svg>">
  Brauzeringiz videoni qo'llamaydi.
</video>
<p>(Bu misolda video fayl yo'q — faqat pleer va muqova ko'rinadi.)</p>
@end

## Bir nechta format: source

Har brauzer har formatni ochavermaydi. `<source>` bilan bir nechta variant beriladi, brauzer birinchi tushunganini oladi:

```html
<video controls>
  <source src="dars.webm" type="video/webm">
  <source src="dars.mp4" type="video/mp4">
</video>
```

## Subtitrlar: track

```html
<video controls src="dars.mp4">
  <track kind="subtitles" src="uz.vtt" srclang="uz" label="O'zbekcha" default>
</video>
```

Subtitrlar `.vtt` (WebVTT) faylida bo'ladi. Ular eshitishda qiynaladiganlar va ovozsiz tomosha qiladiganlar uchun muhim.

## audio

`<audio>` — xuddi `<video>` kabi, faqat tasvirsiz:

@demo 110
<audio controls>
  <source src="qoshiq.mp3" type="audio/mpeg">
  Brauzeringiz audioni qo'llamaydi.
</audio>
@end

## iframe — boshqa sahifani joylash

`<iframe>` sahifa ichida boshqa sahifani ko'rsatadi: YouTube video, xarita, boshqa sayt. Joylash kodini odatda servisning o'zi beradi ("Embed" / "Встроить").

```html
<iframe src="https://www.youtube.com/embed/VIDEO_ID"
        width="560" height="315" title="HTML darsi videosi"
        allowfullscreen loading="lazy"></iframe>
```

- `title` — ekran o'quvchilar uchun iframe nima ekanini aytadi (shart);
- `allowfullscreen` — to'liq ekranga ruxsat;
- `loading="lazy"` — iframe ko'rinish maydoniga yaqinlashganda yuklanadi;
- `sandbox` — joylangan sahifaning huquqlarini cheklaydi (xavfsizlik).

::: warn Xavfsizlik
Faqat ishonchli manbalarni iframe'ga joylang. Ko'p saytlar o'zini iframe ichida ochishni taqiqlaydi — bunday holda bo'sh oyna ko'rinadi.
:::

@task Video pleer
Videoga boshqaruv tugmalarini (`controls`) va muqova rasmini (`poster="muqova.jpg"`) qo'shing.
--- html
<video src="dars.mp4" width="400" height="225"></video>
--- yechim-html
<video src="dars.mp4" width="400" height="225" controls poster="muqova.jpg"></video>
--- tekshir
video | @attr:controls | !yo'q
video | @attr:poster | =muqova.jpg
@end

@task Fon videosi
Bu video sahifa fonida ovozsiz, o'zi boshlanib, takrorlanib tursin: `autoplay`, `muted`, `loop` atributlarini qo'shing.
--- html
<video src="fon.mp4"></video>
--- yechim-html
<video src="fon.mp4" autoplay muted loop></video>
--- tekshir
video | @attr:autoplay | !yo'q
video | @attr:muted | !yo'q
video | @attr:loop | !yo'q
@end

@amaliyot Dars sahifasi
Video dars sahifasini tayyorlaymiz.
--- html
<h2>1-dars: HTML ga kirish</h2>
--- qadam
`<video controls>` qo'shing va ichiga ikkita `<source>` yozing: `dars.webm` (`type="video/webm"`) va `dars.mp4` (`type="video/mp4"`).
--- tekshir
video[controls] > source | @soni | 2
video > source[type="video/mp4"] | @attr:src | =dars.mp4
--- qadam
Videoga o'zbekcha subtitr qo'shing: `<track kind="subtitles" src="uz.vtt" srclang="uz" label="O'zbekcha">`.
--- tekshir
video > track | @attr:srclang | =uz
--- qadam
Video ostiga xaritani `<iframe>` bilan joylang (`src` istalgan), unga `title` bering.
--- tekshir
iframe | @attr:title | !yo'q
--- yechim-html
<h2>1-dars: HTML ga kirish</h2>
<video controls width="400">
  <source src="dars.webm" type="video/webm">
  <source src="dars.mp4" type="video/mp4">
  <track kind="subtitles" src="uz.vtt" srclang="uz" label="O'zbekcha">
</video>
<iframe src="xarita.html" title="O'quv markazi xaritasi" width="400" height="200" loading="lazy"></iframe>
@end

@test
? Videoda o'ynatish tugmalari chiqishi uchun qaysi atribut kerak?
+ `controls`
- `buttons`
- `play`
- `autoplay`
> controls — boshqaruv paneli.

? `poster` atributi nima?
+ Video boshlanmaguncha ko'rinadigan rasm
- Video sarlavhasi
- Subtitr fayli
- Video eni
> Muqova rasmi.

? Bir nechta video formatini qanday taklif qilamiz?
+ `<video>` ichida bir nechta `<source>`
- Bir nechta `<video>` yonma-yon
- `src` ga vergul bilan
- `<track>` bilan
> Brauzer birinchi tushunganini oladi.

? Subtitrlar qaysi element bilan ulanadi?
+ `<track>`
- `<source>`
- `<caption>`
- `<sub>`
> `.vtt` fayl, `kind="subtitles"`.

? iframe ga `title` nima uchun yoziladi?
+ Ekran o'quvchilar iframe mazmunini bilishi uchun
- Iframe'ni kattalashtirish uchun
- Xavfsizlik uchun
- Yuklashni tezlashtirish uchun
> Accessibility talabi.
@end
