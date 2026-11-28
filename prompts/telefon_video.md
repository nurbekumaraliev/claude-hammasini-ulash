# TELEFONDA SOTUV VIDEOSI (iPhone va Android)

Telefonda ffmpeg yo'q, shuning uchun videoni **ElevenLabs'ning bulutdagi qutisida** (`creative_execute_sandbox`) yig'asan.
Qutida ffmpeg va python3 bor, internet yo'q. Hamma narsa bitta **flow**da bo'lishi shart.
Gapir o'zbekcha, qisqa. Natija: 1080×1920, 20–30 s, kadrlar tez almashadi, matn animatsiya bilan, so'zma-so'z subtitr.

## V1. Ma'lumot yig'ish
`skills/sotuv-video/SKILL.md` ning **1-bo'limini** aynan bajar (shablon, til, raqamni tasdiqlash, «Shu bilan yasaymi?» — «ha»siz boshlama).
Rasmlarni hozir so'rama — V4 da galereyadan tanlatasan. Faqat «Nechta rasm bor? (1–6 ta)» deb so'ra. Rasm yo'q bo'lsa — «Rasmsiz, rangli fon bilan yasaymi?»

## V2. Matn
`SKILL.md` ning **2-bo'limini** bajar (55–75 so'z, ilgak → yechim → afzalliklar → taklif → chaqiruv). Egaga ko'rsat, «Matn ma'qulmi?»
Videodagi katta yozuvlar uchun 4 ta qisqa matn tayyorla:
- `ilgak` — muammo savoli (6 so'zgacha)
- `narx` — narx va chegirma (masalan «35 000 so'm · −20%»)
- `biznes` — biznes nomi
- `aloqa` — telefon yoki @nom

## V3. Ovoz
1. `creative_create_flow` → `flow_id`. Bundan keyingi HAMMA chaqiruvga shu `flow_id` ni ber.
2. `creative_list_voices` → **Akmal** (o'zbekcha) yoki **Dilzoda** (ruscha) `voice_id`.
3. Taxminiy narxni ayt, keyin `creative_generate_speech(prompt=<matn>, voice_id, model_id="eleven_v3", flow_id)`. Qayta chaqirma — har chaqiruv yangi kredit oladi. Egasi oynadan ma'qul variantni tanlaydi; tanlanmasa birinchisini ol.
4. So'z vaqtlari: `creative_transcribe_audio(model_id="eleven_scribe_v1", connect_from=[<ovoz node_id>], flow_id)` → `words` (har so'zga start/end). Bu ishlamasa — o'tkazib yubor, skript so'zlarni o'zi teng taqsimlaydi.
Ruscha video ham kerak bo'lsa — V3 ni Dilzoda bilan alohida takrorla.

## V4. Rasmlar
Har rasm uchun bittadan: `creative_upload_flow_reference(modality="image", flow_id)`.
Egaga: «Pastdagi tugmani bosing va galereyadan **1-rasm**ni tanlang.» Keyingisini u tanlab bo'lgach ber.
Hamma tanlanganini `creative_get_flow` bilan tekshir (bo'sh node qolmasin).

## V5. Videoni yig'ish
1. `tools/sotuv_video.py` faylini to'liq o'qi (havola `TELEFON.md` da). Uni o'zgartirma.
2. `creative_execute_sandbox` ni **bitta** chaqiruvda ishga tushir:
   - `flow_id` — o'sha flow.
   - `inputs`: ovoz node → `filename: "ovoz.mp3"`; rasmlar → `rasm1.jpg`, `rasm2.jpg`, … (tartib bilan).
   - `wait_seconds: 60`, `description: "Sotuv videosini yig'ish"`.
   - `command` (heredoc'lardagi `'EOF'` qo'shtirnoqda qolsin):
     ```bash
     cat > /workspace/in/matn.json <<'EOF'
     {"biznes": "<biznes>", "ilgak": "<ilgak>", "narx": "<narx>", "aloqa": "<aloqa>", "matn": "<to'liq matn>"}
     EOF
     cat > /workspace/in/sozlar.json <<'EOF'
     <V3.4 dagi words ro'yxati JSON qilib; bo'lmasa: []>
     EOF
     cat > /workspace/sotuv_video.py <<'EOF'
     <tools/sotuv_video.py ning to'liq matni>
     EOF
     python3 /workspace/sotuv_video.py /workspace/in "$OUT" && ffprobe -v error -show_entries stream=codec_type,width,height -show_entries format=duration -of compact "$OUT/sotuv.mp4"
     ```
3. Natija `running` bo'lsa — `creative_get_sandbox_run(run_id)` bilan kut. Shu buyruqni qayta yuborma.
4. Xato bo'lsa — stderr'ni o'qi, sababini tuzat va bir marta qayta ishga tushir (o'sha `session_id` bilan). Skriptni o'zgartirma; ma'lumotni (JSON, fayl nomlari) tuzat.
5. Tekshir: 1080×1920, 20–30 s, ovoz bor. 30 s dan uzun bo'lsa — egadan so'ra: «Matnni qisqartirib ovozni qayta yaratamizmi? (yangi kredit)».

## V6. Egaga berish
- Egaga flow havolasini ber: «Shu havolani bosing → **sotuv.mp4** → **Yuklab olish ⬇️**. iPhone'da keyin **Ulashish ⬆️ → Videoni saqlash**; Android'da u **Galereya / Yuklanmalar**ga tushadi.»
- «Video tayyor. Ma'qulmi yoki nimanidir o'zgartiraymi?»
- Videoni hozir JOYLAMA. Joylash — `TELEFON.md` 9-qadam, faqat «ha»dan keyin.
