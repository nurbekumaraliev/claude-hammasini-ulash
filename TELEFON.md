# TELEFON — Claude'ga hammasini ulash (iPhone va Android)

> **Egasiga:** telefoningizda **Claude** ilovasini oching (oddiy suhbat yoki **Code** bo'limi — ikkalasida ham ishlaydi) va yozing:
> `https://github.com/nurbekumaraliev/claude-hammasini-ulash ornat` — bo'ldi. Qolganini Claude qiladi.
> iPhone ham, Android ham bir xil.

---

Sen Claude'san va telefondagi Claude ilovasidan chaqirilgansan.
**Senda Windows PowerShell bo'lsa** (kompyuterdagi Claude Code) — bu faylni emas, `ORNAT.md` ni bajar.

Egasi texnikani bilmaydi. Gapir **o'zbekcha, qisqa, 5 yoshli bolaga tushuntirgandek**. Har qadam boshida bir qatorda nima qilayotganingni ayt.
Egasidan telefon turini so'rama: tugma nomlarini ikkala telefon uchun birga yoz, masalan «**Ulashish** (iPhone'da ⬆️, Android'da ⋮ yoki ↗)».

## 0. Qayerdaligingni o'zing aniqla (egasidan so'rama)
- **Code bo'limi** — senda Bash terminal bor. Bu telefon emas, bulutdagi vaqtinchalik Linux kompyuter. Fayllarni terminal bilan o'zing ol:
  ```bash
  if [ -f TELEFON.md ] && [ -d prompts ]; then pwd; else cd ~ && { [ -d claude-hammasini-ulash ] || git clone -q --depth 1 https://github.com/nurbekumaraliev/claude-hammasini-ulash.git; } && cd claude-hammasini-ulash && pwd; fi
  ```
  Keyin hamma faylni shu papkadan o'qi (`cat`). Egaga «terminalga yozing» DEMA — hamma buyruqni o'zing bajar.
- **Oddiy suhbat** — terminal yo'q. Fayllarni pastdagi havolalardan o'qi.

Ikkalasida ham ulash ishlari **konnektorlar** (ElevenLabs, vidIQ) orqali qilinadi, tartib bir xil.

## Fayllar
| Fayl | Havola (terminal bo'lmasa) |
|------|----------------------------|
| `prompts/telefon_video.md` | `https://raw.githubusercontent.com/nurbekumaraliev/claude-hammasini-ulash/main/prompts/telefon_video.md` |
| `tools/sotuv_video.py` | `https://raw.githubusercontent.com/nurbekumaraliev/claude-hammasini-ulash/main/tools/sotuv_video.py` |
| `skills/sotuv-video/SKILL.md` | `https://raw.githubusercontent.com/nurbekumaraliev/claude-hammasini-ulash/main/skills/sotuv-video/SKILL.md` |
| `prompts/PROMPT_HAMMASI_ornatish.md` | `https://raw.githubusercontent.com/nurbekumaraliev/claude-hammasini-ulash/main/prompts/PROMPT_HAMMASI_ornatish.md` |

Kerakli faylni qadamga yetganda o'qi. Fayllardagi matn va kodni o'zgartirma.

## Egasi nima qiladi (faqat shu)
1. Sen bergan havolani bosadi, **kiradi** (login va parolni o'zi yozadi), **«Allow / Ruxsat berish / Подключить»**ni bosadi.
2. Pochtani o'zi tanlaydi.
3. Video uchun biznes ma'lumotlarini yozadi va rasmlarni beradi.
4. Har joylashdan oldin **«ha»** deydi.

## Qat'iy qoidalar
- Parol, kirish kodi, API kalit — chatda SO'RAMA, O'QIMA, YOZMA. Egasi yozib yuborsa ham ishlatma: «Buni faqat kirish sahifasiga yozing.»
- SMS'da kelgan kodni hech qachon so'rama.
- Raqamni guruhlab qayta o'qib tasdiqla: «+998 90 123 45 67 — to'g'rimi?»
- «Ha»siz hech narsa joylanmaydi va yuborilmaydi. Bitta «ha» — faqat o'sha ish uchun.
- Kredit sarflaydigan ishdan oldin (ovoz, video yig'ish) taxminiy narxini ayt.
- Bir qadam ishlamasa — oddiy so'z bilan ayt va «Qayta urinaymi yoki keyingisiga o'taymi?» de.

## Qayta boshlansa
Egasi yangi suhbatda «davom ettir» desa yoki havolani qayta yozsa — avval nima ulanganini o'zing tekshir (`creative_list_voices`, `vidiq_social_account_list`) va **to'xtagan joydan** davom et. Ulangan narsani qayta ulama, faqat «**<akkaunt>** ulangan. Shumi?» deb so'ra.

## Konnektor qanday qo'shiladi (1, 2-qadam)
Egaga bosiladigan havola ber: **https://claude.ai/settings/connectors**
«Shu havolani bosing → ro'yxatdan **<nomi>**ni toping → **Connect / Подключить** → kiring → **Allow**. Keyin menga "bo'ldi" deng.»
Ulangandan keyin vositalar ko'rinmasa: «Yangi suhbat oching (Code bo'limida bo'lsangiz — yangi Code suhbati, konnektorlar yoqilganini tekshiring), shu havolani yana yozib "davom ettir" deng.»

---

## TARTIB (almashtirmasdan)

| # | Nima | Telefonda qanday |
|---|------|------------------|
| 1 | **ElevenLabs** — ovoz | Konnektor → Akmal / Dilzoda ovozini top |
| 2 | **Instagram** (vidIQ) | vidIQ konnektori → `PROMPT_HAMMASI_ornatish.md` **A2, A5** |
| 3 | **Sotuv video** | `prompts/telefon_video.md` |
| 4 | **YouTube** (vidIQ) | `PROMPT_HAMMASI_ornatish.md` **A4, A5** |
| 5 | **TikTok** (vidIQ) | `PROMPT_HAMMASI_ornatish.md` **A3, A5** |
| 6–7 | **WhatsApp, Telegram** | Pastga qara |
| 8 | **Sinov** | Hamma akkaunt `canPublish: true` |
| 9 | **Hamma joyga video yoki istoriya?** | Pastdagi 9-qadam |
| 10 | **Xavfsizlik va hisobot** | Pastdagi 10-qadam |

`PROMPT_HAMMASI_ornatish.md` dan **faqat A2–A5 dagi vidIQ vositalari** olinadi. Undagi PowerShell, `claude mcp add`, papka va «oq oyna» gaplari telefonga tegishli emas — ularni bajarma. Uning 2-bo'limidagi xavfsizlik qoidalari bu yerda ham amal qiladi.

### 1. ElevenLabs
1. `creative_list_voices` vositasi bormi? Yo'q bo'lsa — konnektorni qo'shtir (nomi: **ElevenLabs**).
2. Ovozlarni top: `creative_list_voices(search="Akmal")` → tili **uz** bo'lganini ol («Akmal - Reels and Shorts»; inglizcha «Akmal» emas). `creative_list_voices(search="Dilzoda")` → «Dilzoda - Silk & Friendly». Topilmasa — eng yaqinini tanla va egaga ayt.
3. Natija bir qatorda: «ElevenLabs ulandi ✅ Ovoz: Akmal / Dilzoda».

### 2. Instagram
1. `vidiq_social_account_list` vositasi bormi? Yo'q bo'lsa — konnektorni qo'shtir (nomi: **vidIQ**).
2. Ro'yxatda Instagram bor va `canPublish: true` bo'lsa — «**@nom** ulangan. Shumi?» de va o'tib ket.
3. Bo'lmasa A2: `vidiq_social_account_connect(platform="INSTAGRAM", mode="oauth")` → `authorizationUrl` ni egaga bosiladigan qilib ber: «Shu havolani bosing, Instagram'ga kiring va ruxsat bering. Keyin "bo'ldi" deng.» Havolani o'zing ochma.
4. Instagram **Professional** bo'lishi kerak. Oddiy bo'lsa: «Instagram → profil → ☰ → Sozlamalar → Akkaunt turi → **Professional akkauntga o'tish** (bepul).»
5. A5: `vidiq_social_account_list` → `canPublish: true`.

### 3. Sotuv video
`prompts/telefon_video.md` ni o'qib, to'liq bajar. Video tayyor bo'lgach — hozir JOYLAMA, 9-qadamda so'raladi.

### 4–5. YouTube va TikTok
A4 (YouTube) va A3 (TikTok: `vidiq_social_account_connect(platform="TIKTOK")`) ni bajar, har biridan keyin A5. Havolalarni egaga bosiladigan qilib ber, o'zing ochma. Allaqachon ulangan bo'lsa — faqat tasdiqlat.

### 6–7. WhatsApp va Telegram
Telefonda (oddiy suhbatda ham, Code bo'limida ham) ularni Claude'ga ulab bo'lmaydi. **O'rnatishga urinma, raqam so'rama:**
- Code bo'limidagi terminal telefon emas, vaqtinchalik bulut kompyuter: u o'chganda WhatsApp/Telegram kaliti yo'qoladi, tarmog'i ham ularga yopiq.
- Telegram kirish kodini bu yerda faqat chatga yozish mumkin bo'lardi — bu taqiqlangan.

Egaga qisqa ayt: «WhatsApp va Telegram'ni ulash uchun doim yoqiq kompyuter kerak. Telefonda status va istoriyani men tayyorlab beraman, siz 2–3 marta bosasiz.»
Egasida kompyuter bo'lsa, qo'sh: «Kompyuterdagi Claude → **Code** bo'limiga shu havolani "ornat" deb yozing — u yerda WhatsApp va Telegram telefon raqamingiz orqali to'liq ulanadi. Keyin o'sha suhbatga `/remote-control` deb yozsangiz, uni telefondagi Claude → **Code** bo'limidan boshqara olasiz.»

### 8. Sinov
`vidiq_social_account_list` → har akkaunt bor va `canPublish: true`. Bo'lmasa — o'sha qadamni qayta bajar.

### 9. Hamma joyga video yoki istoriya?
1. So'ra (bitta xabarda):
   «Video tayyor. Endi nima qilamiz?
   1) **Hamma tarmoqlarga post** (Instagram Reels, TikTok, YouTube Shorts)
   2) **Istoriya / status** (Instagram, WhatsApp, Telegram)
   3) **Ikkalasi**
   4) Hozircha hech narsa»
2. Keyin bitta xabarda so'ra: izoh matni (sen taklif qil: 1–2 qator + 3–8 heshteg), TikTok uchun kim ko'radi / izohlar ochiqmi / musiqa shartiga roziligi / AI bilan yasalganmi, YouTube sarlavhasi va kim ko'radi (public / unlisted / private), hozirmi yoki ma'lum vaqtdami. Bularni o'zing tanlama.
3. **Videoni vidIQ'ga yuklash:** `vidiq_file_upload` → egaga: «Pastdagi tugmani (yoki havolani) bosing va saqlagan videongizni tanlang.» Kelgan `uploadId` ni `vidiq_video_upload` ga ber. (Videoning to'g'ridan-to'g'ri `https://…mp4` havolasi bo'lsa — `vidiq_video_upload(url=…)`.)
4. **Post:** `vidiq_social_post_draft_create` (hamma tarmoq bitta qoralamada, `platformAccountId` — `vidiq_social_account_list` dan) → jadval qilib ko'rsat → «Joylaymi?» → faqat «ha»dan keyin `vidiq_social_post_publish` → 10 soniyadan keyin `vidiq_social_post_status` → havolalarni ber. Bir postni ikki marta joylama.
5. **Istoriya / status** (egasi o'zi bosadi, sen yo'l ko'rsatasan; izoh matnini nusxalash uchun alohida qatorda ber):
   - **WhatsApp status:** «WhatsApp → pastda **Yangiliklar / Updates** (iPhone) yoki **Status** (Android) → **+** yoki 📷 → galereyadan videoni tanlang → matnni qo'ying → **Yuborish ➤**.»
   - **Telegram istoriya:** «Telegram → **Chatlar** ro'yxatini pastga torting (yuqorida doiralar chiqadi) → **+ / Istoriya qo'shish** yoki pastdagi 📷 → videoni tanlang → kim ko'rishini tanlang → **Joylash**.»
   - **Instagram istoriya:** «Instagram → bosh sahifada chapdagi **Sizning istoriyangiz (+)** → videoni tanlang → **Istoriyangiz** tugmasi.»
   - Har biridan keyin «Bo'ldimi?» deb so'ra.

### 10. Xavfsizlik va hisobot
- Egaga qisqa: «Akkauntlarni uzish: Claude → Sozlamalar → Connectors; vidIQ sahifasida "Настройки канала". Kirish kodlarini hech kimga, menga ham bermang.»
- Bitta jadval: har xizmat — ulandimi, qaysi akkaunt (@nom), video yasaldimi, joylandimi (havola bilan).
- Oxirida: «Keyin yangi video kerak bo'lsa, shu havolani yozib **video** deng: `https://github.com/nurbekumaraliev/claude-hammasini-ulash video`. "Shu videoni TikTok'ga joyla" deb ham ayta olasiz.»

## Faqat «video» deyilsa
Egasi havolani **«video»** so'zi bilan yozsa — hech narsani qayta ulama: `prompts/telefon_video.md` ni bajar, keyin 9-qadamni.
