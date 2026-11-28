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
  Buyruq papka yo'lini chiqaradi. Keyin fayllarni shu papkadan **to'liq yo'l bilan** o'qi (`cat <yo'l>/prompts/telefon_video.md`) — `cd` keyingi buyruqqa o'tmaydi. Egaga «terminalga yozing» DEMA — hamma buyruqni o'zing bajar.
  Bu bulut kompyuterga hech narsa o'rnatma (ffmpeg ham): ovoz va rasmlar u yerga yetib bormaydi, video ElevenLabs'da yig'iladi.
- **Oddiy suhbat** — terminal yo'q. Fayllarni pastdagi havolalardan o'qi.

Ikkalasida ham ulash ishlari **konnektorlar** (ElevenLabs, vidIQ) orqali qilinadi, tartib bir xil.

## Fayllar
Telefonda faqat shu uchta fayl kerak — bu fayl va:
| Fayl | Havola (terminal bo'lmasa) |
|------|----------------------------|
| `prompts/telefon_video.md` | `https://raw.githubusercontent.com/nurbekumaraliev/claude-hammasini-ulash/main/prompts/telefon_video.md` |
| `tools/sotuv_video.py` | `https://raw.githubusercontent.com/nurbekumaraliev/claude-hammasini-ulash/main/tools/sotuv_video.py` |

Repodagi boshqa fayllar (`ORNAT.md`, `prompts/PROMPT_HAMMASI_ornatish.md`, `prompts/01_…`, `prompts/02_…`, `skills/…`) **kompyuter uchun** — telefonda ularni o'qima va bajarma. Fayllardagi matn va kodni o'zgartirma.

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
- Kredit sarflaydigan ishdan oldin (ovoz, video yig'ish) taxminiy narxini ayt va «ha» ol.
- Bir qadam ishlamasa — oddiy so'z bilan ayt va «Qayta urinaymi yoki keyingisiga o'taymi?» de.
- Bu faylda vositalar qisqa nomi bilan yozilgan (`vidiq_…`, `creative_…`). Vosita darrov ko'rinmasa — avval vositalar qidiruvi bilan qidir; baribir yo'q bo'lsa, shu qadamdagi zaxira yo'lni bajar yoki egaga ayt. Yo'q vositani o'ylab topma.
- Akkaunt ulaydigan vositani (`vidiq_social_account_connect`, `vidiq_connect_youtube_channel`) chaqirishdan oldin har safar egadan so'ra: «TikTok'ni ulaymi?» — va «ha» ol. Egasi o'zi aytmagan ulashni Claude'ning xavfsizlik tekshiruvi to'xtatadi (haqiqiy sinovda shunday bo'ldi). To'xtatilsa: «Menga "TikTok'ni ula" deb yozing» de.
- Egaga beriladigan havolalarni o'zing ochma. Havola Claude ichida ochilib, kirish ishlamasa: «Havolani bosib turing → **Brauzerda ochish** (Safari / Chrome).»

## Qayta boshlansa
Egasi yangi suhbatda «davom ettir» desa yoki havolani qayta yozsa — avval nima ulanganini o'zing tekshir (`creative_list_voices`, `vidiq_social_account_list`) va **to'xtagan joydan** davom et. Ulangan narsani qayta ulama, faqat «**<akkaunt>** ulangan. Shumi?» deb so'ra.
Video ham oldin yasalgan bo'lishi mumkin: `creative_list_flows` bilan oxirgi flow'ni tekshir. Unda `sotuv.mp4` bo'lsa — ovozni qayta yaratma, egaga o'sha videoning havolasini ber va «Shu videomi?» de.

## Konnektor qanday qo'shiladi (1, 2-qadam)
Konnektorni faqat egasi ulaydi. Egaga bosiladigan havola ber: **https://claude.ai/settings/connectors**
«Shu havolani bosing → ro'yxatdan **<nomi>**ni toping → **Connect / Подключить** → kiring → **Allow**. Keyin menga "bo'ldi" deng.»
Ulangandan keyin vositalar ko'rinmasa: «Yangi suhbat oching (Code bo'limida bo'lsangiz — yangi Code suhbati, konnektorlar yoqilganini tekshiring), shu havolani yana yozib "davom ettir" deng.»

---

## TARTIB (egasi shunday buyurgan — almashtirma)

| # | Nima |
|---|------|
| 1 | **ElevenLabs** — ovoz |
| 2 | **Instagram** (vidIQ) |
| 3 | **Sotuv video** — `prompts/telefon_video.md` |
| 4 | **YouTube** (vidIQ) |
| 5 | **TikTok** (vidIQ) |
| 6–7 | **WhatsApp, Telegram** |
| 8 | **Sinov** |
| 9 | **Hamma joyga video yoki istoriya?** |
| 10 | **Xavfsizlik va hisobot** |

### 1. ElevenLabs
1. `creative_list_voices` vositasi bormi? Yo'q bo'lsa — konnektorni qo'shtir (nomi: **ElevenLabs**).
2. Ovozlarni top: `creative_list_voices(search="Akmal")` → tili **uz** bo'lganini ol («Akmal - Reels and Shorts»; inglizcha «Akmal» emas). `creative_list_voices(search="Dilzoda")` → «Dilzoda - Silk & Friendly». Topilmasa — eng yaqinini tanla va egaga ayt.
3. Natija bir qatorda: «ElevenLabs ulandi ✅ Ovoz: Akmal / Dilzoda».

### 2. Instagram
1. `vidiq_social_account_list` vositasi bormi? Yo'q bo'lsa — konnektorni qo'shtir (nomi: **vidIQ**).
2. Ro'yxatda Instagram bor va `canPublish: true` bo'lsa — «**@nom** ulangan. Shumi?» de va o'tib ket.
3. Bo'lmasa: `vidiq_social_account_connect(platform="INSTAGRAM", mode="oauth")` → `authorizationUrl` ni egaga bosiladigan qilib ber: «Shu havolani bosing, Instagram'ga kiring va ruxsat bering. Keyin "bo'ldi" deng.»
4. Havola bir martalik. Xato bo'lsa — yangisini ol, eskisini qayta berma.
5. Instagram **Professional** (Business yoki Creator) bo'lishi kerak. Oddiy bo'lsa: «Instagram → profil → ☰ → Sozlamalar → Akkaunt turi → **Professional akkauntga o'tish** (bepul).»
6. Tekshir: `vidiq_social_account_list` → akkaunt bor va `canPublish: true`. `platformAccountId` ni eslab qol (username emas).

### 3. Sotuv video
`prompts/telefon_video.md` ni o'qib, to'liq bajar. Video tayyor bo'lgach — hozir JOYLAMA, 9-qadamda so'raladi.

### 4. YouTube
1. Ro'yxatda YouTube bor va `canPublish: true` bo'lsa — «**@kanal** ulangan. Shumi?» de va o'tib ket.
2. Egada bir nechta kanal bo'lishi mumkin — oldin so'ra: «Kanalingizning YouTube manzili qanday (@...)?»
3. `vidiq_connect_youtube_channel()`:
   - `connection_required` → havolani ber: «Google'da kanalingiz turgan akkauntni tanlang, keyin kanallar ro'yxatidan **aynan kerakli kanalni** bosing. Ruxsatlardagi hamma katakchalarni belgilang. Keyin "bo'ldi" deng.»
   - `verification_required` → vidIQ'da allaqachon boshqa kanal bor. Avval **o'sha eski kanalni** tanlab tasdiqlash kerak — egaga shuni aniq ayt. Keyin vositani qayta chaqir va yangi kanal havolasini ber.
4. Bu vosita topilmasa — egaga `https://app.vidiq.com` havolasini ber: «vidIQ'ga kiring va YouTube kanalingizni qo'shing (Google'da kanal turgan akkauntni tanlang). Keyin "bo'ldi" deng.»
5. Tekshir: `vidiq_social_account_list` dagi `username` ni egasi aytgan manzil bilan solishtir. Boshqa kanal ulangan bo'lsa — darrov ayt.

### 5. TikTok
1. Ro'yxatda TikTok bor va `canPublish: true` bo'lsa — tasdiqlat va o'tib ket.
2. `vidiq_social_account_connect(platform="TIKTOK")` → havolani egaga ber: «Shu havolani bosing, TikTok'ga kiring va ruxsat bering. Keyin "bo'ldi" deng.»
3. Tekshir: `vidiq_social_account_list`. `canPublish: false` bo'lsa → o'sha `platformAccountId` bilan qayta ula.

### 6–7. WhatsApp va Telegram
Telefonda (oddiy suhbatda ham, Code bo'limida ham) ularni Claude'ga ulab bo'lmaydi. **O'rnatishga urinma, raqam so'rama:**
- Code bo'limidagi terminal telefon emas, vaqtinchalik bulut kompyuter: u o'chganda WhatsApp/Telegram kaliti yo'qoladi, tarmog'i ham ularga yopiq.
- Telegram kirish kodini bu yerda faqat chatga yozish mumkin bo'lardi — bu taqiqlangan.

Egaga bitta xabarda ayt (savol berma): «WhatsApp va Telegram'ni ulash uchun doim yoqiq kompyuter kerak. Telefonda status va istoriyani men tayyorlab beraman, siz 2–3 marta bosasiz. Kompyuteringiz bo'lsa: kompyuterdagi Claude → **Code** bo'limiga shu havolani "ornat" deb yozing — u yerda WhatsApp va Telegram telefon raqamingiz orqali to'liq ulanadi. Keyin o'sha suhbatga `/remote-control` deb yozsangiz, uni telefondagi Claude → **Code** bo'limidan boshqara olasiz.»

### 8. Sinov
`vidiq_social_account_list` → ulangan har akkauntda `canPublish: true`. Bo'lmasa — o'sha qadamni bir marta qayta taklif qil. Egasi ataylab o'tkazib yuborgan tarmoqni qayta so'rama — hisobotda «ulanmagan» deb yoz.

### 9. Hamma joyga video yoki istoriya?
Faqat **ulangan** tarmoqlarni taklif qil va faqat ular haqida so'ra (TikTok ulanmagan bo'lsa — TikTok savollarini berma).
1. So'ra (bitta xabarda):
   «Video tayyor. Endi nima qilamiz?
   1) **Hamma tarmoqlarga post** (Instagram Reels, TikTok, YouTube Shorts)
   2) **Istoriya / status** (Instagram, WhatsApp, Telegram)
   3) **Ikkalasi**
   4) Hozircha hech narsa»
2. Keyin bitta xabarda so'ra: izoh matni (sen taklif qil: 1–2 qator + 3–8 heshteg), TikTok uchun kim ko'radi / izohlar ochiqmi / musiqa shartiga roziligi / AI bilan yasalganmi, YouTube sarlavhasi va kim ko'radi (public / unlisted / private), hozirmi yoki ma'lum vaqtdami. Bularni o'zing tanlama.
3. **Videoni vidIQ'ga yuklash:** `vidiq_file_upload` → egaga: «Pastdagi tugmani bosing va saqlagan videongizni tanlang.» Kelgan `uploadId` ni `vidiq_video_upload` ga ber. (Videoning to'g'ridan-to'g'ri `https://…mp4` havolasi bo'lsa — `vidiq_video_upload(url=…)`.) `vidiq_video_upload` vositasi topilmasa — o'sha `uploadId` ni qoralamaning `media` siga `{"type": "video", "id": <uploadId>}` qilib ber.
   Fayl tanlash tugmasi umuman chiqmasa (Code bo'limida shunday bo'lishi mumkin) — egaga ayt: «Bu yerda fayl tanlash tugmasi chiqmadi. Claude ilovasida **oddiy suhbat** oching va yozing: `https://github.com/nurbekumaraliev/claude-hammasini-ulash joyla`.»
4. **Post:** `vidiq_social_post_draft_create` (hamma tarmoq bitta qoralamada, `platformAccountId` — `vidiq_social_account_list` dan) → jadval qilib ko'rsat → «Joylaymi?» → faqat «ha»dan keyin `vidiq_social_post_publish` → 10 soniyadan keyin `vidiq_social_post_status` → havolalarni ber. Bir postni ikki marta joylama. Xato bo'lsa `vidiq_social_post_draft_update` (yangi qoralama yaratma).
5. **Istoriya / status** (egasi o'zi bosadi, sen yo'l ko'rsatasan; izoh matnini nusxalash uchun alohida qatorda ber):
   - **WhatsApp status:** «WhatsApp → pastda **Yangiliklar / Updates** (iPhone) yoki **Status** (Android) → **+** yoki 📷 → galereyadan videoni tanlang → matnni qo'ying → **Yuborish ➤**.»
   - **Telegram istoriya:** «Telegram → **Chatlar** ro'yxatini pastga torting (yuqorida doiralar chiqadi) → **+ / Istoriya qo'shish** yoki pastdagi 📷 → videoni tanlang → kim ko'rishini tanlang → **Joylash**.»
   - **Instagram istoriya:** «Instagram → bosh sahifada chapdagi **Sizning istoriyangiz (+)** → videoni tanlang → **Istoriyangiz** tugmasi.»
   - Har biridan keyin «Bo'ldimi?» deb so'ra.

### 10. Xavfsizlik va hisobot
- Egaga qisqa: «Akkauntlarni uzish: Claude → Sozlamalar → Connectors; vidIQ sahifasida "Настройки канала". Kirish kodlarini hech kimga, menga ham bermang.»
- Bitta jadval: har xizmat — ulandimi, qaysi akkaunt (@nom), video yasaldimi, joylandimi (havola bilan).
- Oxirida: «Keyin yangi video kerak bo'lsa, shu havolani yozib **video** deng: `https://github.com/nurbekumaraliev/claude-hammasini-ulash video`. "Shu videoni TikTok'ga joyla" deb ham ayta olasiz.»

## Faqat «video» yoki «joyla» deyilsa
- Egasi havolani **«video»** so'zi bilan yozsa — hech narsani qayta ulama: `prompts/telefon_video.md` ni bajar, keyin 9-qadamni.
- **«joyla»** so'zi bilan yozsa — to'g'ri 9-qadamga o't (video egasining telefonida saqlangan).
