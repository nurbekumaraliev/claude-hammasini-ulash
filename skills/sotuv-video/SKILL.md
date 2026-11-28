---
name: sotuv-video
description: Biznes uchun 20–30 soniyalik sotuv videosi (9:16) yasaydi — egasidan biznes ma'lumotlarini so'raydi, ElevenLabs ovozi (o'zbekcha Akmal, ruscha Dilzoda), jonli kadrlar, animatsiyali matn va so'zma-so'z subtitr bilan. "/sotuv-video", "sotuv videosi", "reklama video yasa" deganda ishlat.
---

# /sotuv-video — sotuv videosi yasash

Gapir o'zbekcha, qisqa, oddiy. Egasi texnikani bilmaydi.

## 1. Ma'lumot yig'ish
Egasi quyidagi shablonni to'ldirib yuborgan bo'lsa — undan ol. Bo'lmasa, **birma-bir** so'ra (har savolda misolni ko'rsat):

```
/sotuv-video

Biznes nomi: [masalan: Lazzat Kafe]
Mahsulot: [masalan: ofisga tushlik yetkazib berish]
Narx va taklif: [masalan: 35 000 so'm, birinchi buyurtmaga 20% chegirma]
Mijoz: [masalan: ofis xodimlari]
Muammo: [masalan: tushlikka vaqt yo'q, mazali taom topish qiyin]
Afzalliklar: [masalan: 30 daqiqada yetkazamiz, uy taomi, bepul yetkazish]
Aloqa: [masalan: +998 90 123 45 67 yoki @lazzat_kafe]

Ovoz: o'zbekcha videoda Akmal (erkak), ruscha videoda Dilzoda (ayol)
Video: jonli bo'lsin, kadrlar tez almashsin, matn animatsiya bilan chiqsin, so'zma-so'z subtitr, 9:16, 20–30 soniya
Rasmlar: [rasmlarni shu xabarga biriktiring]
```

- **Ovoz** va **Video** qatorlari tayyor — so'rama, shundayligicha ishlat.
- Oxirida so'ra: «Qaysi tilda? 1) O'zbekcha 2) Ruscha 3) Ikkalasi»
- Rasmlar: egasidan chatga biriktirishni yoki kompyuterdagi papkani aytishni so'ra. Rasm bo'lmasa — «Rasmsiz, matn va rangli fon bilan yasaymi?» deb so'ra.
- Aloqa raqamini guruhlab qayta o'qib tasdiqla: «+998 90 123 45 67 — to'g'rimi?»
- Hammasi yig'ilgach, bitta ro'yxat qilib ko'rsat va «Shu bilan yasaymi?» de. «Ha»siz boshlama.

## 2. Matn (ssenariy)
20–30 soniya ≈ 55–75 so'z. Tuzilishi:
1. **Ilgak (0–3 s):** muammoni savol qilib ayt («Tushlikka vaqt yo'qmi?»).
2. **Yechim (3–10 s):** biznes nomi + mahsulot.
3. **Afzalliklar (10–20 s):** 2–3 ta, qisqa.
4. **Taklif (20–25 s):** narx + chegirma.
5. **Chaqiruv (25–30 s):** «Hoziroq yozing:» + aloqa.

Ruscha video uchun matnni tabiiy ruschaga o'gir (so'zma-so'z emas). Matnni egaga ko'rsat, «Matn ma'qulmi?» — tuzatish bo'lsa tuzat.

## 3. Ovoz (ElevenLabs)
- `creative_list_voices` dan **Akmal** (o'zbekcha) / **Dilzoda** (ruscha) `voice_id`sini nomi bo'yicha ol. Yo'q bo'lsa eng yaqinini tanla va ayt.
- `creative_generate_speech` bilan ovoz yarat. Bir marta chaqir — qayta urinish yangi kredit oladi.
- Tayyor audioni `%USERPROFILE%\workspace\video\<biznes>\ovoz_<til>.mp3` ga saqla.
- So'zma-so'z vaqtlar uchun: `creative_transcribe_audio` (yoki faster-whisper, `word_timestamps=True`).

## 4. Asboblar (bir marta, adminsiz)
- **ffmpeg:** `ffmpeg -version` ishlamasa — `https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip` va `.sha256` ni yukla, solishtir, .NET ZipFile bilan `%USERPROFILE%\workspace\tools\ffmpeg\` ga och. To'liq yo'li bilan chaqir.
- Shrift: `C:\Windows\Fonts\arialbd.ttf` (lotin va kirill harflari bor).

## 5. Video yig'ish (1080×1920, 30 fps)
- **Kadrlar:** har rasm 1.5–2.5 s (tez almashsin). Har kadrda sekin zoom/siljish (`zoompan`), orasida qisqa o'tish (`xfade`, 0.3 s). Rasmlar kam bo'lsa — takrorla, lekin har safar boshqa zoom bilan.
- **Fon:** rasm 9:16 bo'lmasa — xira (blur) fon ustiga markazga joyla, qora chiziq qolmasin.
- **Animatsiyali matn:** har bo'limda katta sarlavha (ilgak, narx, aloqa) — paydo bo'lishi (fade + yuqoriga siljish yoki kattalashish). Narx va chegirma — yorqin rangli plashka ustida.
- **So'zma-so'z subtitr:** ASS fayl yasa — so'z vaqtlari bo'yicha, ekranning pastki uchdan bir qismida, oq matn + qora chegara, hozir aytilayotgan so'z sariq rangda. `subtitles=` filtri bilan yoq.
- **Ovoz:** ovoz fayli asosiy. Fon musiqasi faqat egasi bersa yoki ruxsat bersa (−20 dB).
- **Oxirgi 3 s:** biznes nomi + aloqa katta harfda, harakatsiz turadi.
- Uzunlik ovozga teng (20–30 s). 30 s dan oshsa — matnni qisqartirib ovozni qayta yaratishdan oldin egadan so'ra.
- Chiqish: `%USERPROFILE%\workspace\video\<biznes>\sotuv_<til>.mp4` (H.264, yuv420p, AAC, `+faststart`).

## 6. Tekshir va ko'rsat
- `ffprobe` bilan: 1080×1920, 20–30 s, ovoz bor.
- 3–4 ta kadrni rasm qilib olib, o'zing ko'r: matn ekrandan chiqib ketmaganmi, subtitr o'qiladimi, kirill/o'zbek harflari (oʻ, gʻ) to'g'ri chiqqanmi.
- Videoni egaga fayl qilib yubor va papkasini ochib ber: `Start-Process explorer.exe "<papka>"`.
- «Video tayyor. Ma'qulmi yoki nimanidir o'zgartiraymi?» de.

## 7. Joylash
Bu skill videoni **joylamaydi**. Joylash faqat egasi «ha» degandan keyin, `ORNAT.md` dagi oxirgi qadam yoki `PROMPT_HAMMASI_ornatish.md` E bo'limi bo'yicha.
