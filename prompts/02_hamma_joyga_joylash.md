# OXIRGI QADAM — Videoni hamma tarmoqlarga joylash yoki istoriya qilish

Sen Claude Code'san. Hamma narsa ulangan, `/sotuv-video` tayyor. Endi egasidan so'raysan.
Gapir o'zbekcha, qisqa. **«Ha»siz hech narsa joylanmaydi.**

## J1. Nima ulangan — tekshir
- vidIQ: `vidiq_social_account_list` → Instagram, TikTok, YouTube akkauntlari va `canPublish`.
- WhatsApp: `http://127.0.0.1:8080/api` javob beradimi.
- Telegram: `telegram-status`.
Faqat ulanganlarini taklif qil.

## J2. So'ra (bitta xabarda)
«Video tayyor: **<fayl nomi>**. Endi nima qilamiz?
1) **Hamma tarmoqlarga post** qilib joylash (Instagram Reels, TikTok, YouTube Shorts)
2) **Istoriya / status** qilib qo'yish (Instagram istoriya, WhatsApp status, Telegram istoriya)
3) **Ikkalasi**
4) Hozircha hech narsa»

Keyin bitta xabarda so'ra (o'zing tanlama):
- Izoh matni (men taklif qilaman — 1–2 qator + 3–8 heshteg, egasining tilida). «Shu matnmi?»
- TikTok: kim ko'radi, izohlar ochiqmi, musiqa shartiga roziligi, AI bilan yasalganmi.
- YouTube: sarlavha va kim ko'radi (public / unlisted / private).
- Telegram istoriya: kim ko'radi (hamma / kontaktlar / yaqin do'stlar). Aytmasa — «faqat kontaktlar».
- Hozir joylaymi yoki ma'lum vaqtdami?

## J3. Ko'rsat va «ha» ol
Bitta jadval: har tarmoq — nima (post / istoriya), qaysi akkaunt, matn, sozlamalar, vaqt.
«Shu ro'yxat bo'yicha joylaymi?» — bitta umumiy «ha» butun ro'yxat uchun. Ro'yxatdan tashqari hech narsa qilma.

## J4. Joylash
- **Instagram / TikTok / YouTube:** `PROMPT_HAMMASI_ornatish.md` E bo'limi: `vidiq_video_upload(localFile=…)` → `vidiq_social_post_draft_create` → `vidiq_social_post_publish(postId, revision)` → 10 soniyadan keyin `vidiq_social_post_status`. Bir postni ikki marta joylama. Instagram istoriya vidIQ'da mavjud bo'lmasa — egaga ayt, o'zing boshqa yo'l qidirma.
- **WhatsApp status:** `POST http://127.0.0.1:8080/api/send` `{"recipient":"status@broadcast","message":"<matn>","media_path":"<to'liq yo'l>"}` (UTF-8).
- **Telegram istoriya:** `telegram-send-story` (fayl, matn, kim ko'radi).
- Tarmoqlar orasida 5–8 soniya pauza.

## J5. Hisobot
Bitta jadval: tarmoq — joylandimi — havola (bo'lsa). Xato bo'lsa oddiy so'z bilan sababini ayt va «Qayta urinaymi?» de.
Oxirida: «Endi menga "yangi sotuv video yasa", "WhatsApp'da kim yozdi?", "Telegram'ga istoriya qo'y" deb ayta olasiz.»
