# TELEFONDA SOTUV VIDEOSI (iPhone va Android)

Telefonda ffmpeg yo'q, shuning uchun videoni **ElevenLabs'ning bulutdagi qutisida** (`creative_execute_sandbox`) yig'asan.
Qutida ffmpeg va python3 bor, internet yo'q. Hamma narsa bitta **flow**da bo'lishi shart.
Gapir o'zbekcha, qisqa. Natija: 1080×1920, 20–30 s, kadrlar tez almashadi, matn animatsiya bilan, so'zma-so'z subtitr.

## V1. Ma'lumot yig'ish
`skills/sotuv-video/SKILL.md` ning **1-bo'limini** aynan bajar (shablon, til, raqamni tasdiqlash, «Shu bilan yasaymi?» — «ha»siz boshlama).
Rasm yo'q bo'lsa — «Rasmsiz, rangli fon bilan yasaymi?»

## V2. Matn
`SKILL.md` ning **2-bo'limini** bajar (55–75 so'z, ilgak → yechim → afzalliklar → taklif → chaqiruv). Egaga ko'rsat, «Matn ma'qulmi?»
Videodagi katta yozuvlar uchun 4 ta qisqa matn tayyorla:
- `ilgak` — muammo savoli (6 so'zgacha)
- `narx` — narx va chegirma (masalan «35 000 so'm · −20%»)
- `biznes` — biznes nomi
- `aloqa` — telefon yoki @nom

## V3. Ovoz
1. Ovoz: `creative_list_voices(search="Akmal")` → tili **uz** bo'lgani (o'zbekcha video); `creative_list_voices(search="Dilzoda")` (ruscha video). `voice_id` faqat shu ro'yxatdan olinadi.
2. Narxini ayt (20 soniyalik matn ≈ 300 kredit), keyin **bir marta** chaqir:
   `creative_generate_speech(prompt=<matn>, voice_id, model_id="eleven_v4", generations_count=1)`.
   Javobdagi **`flow_id`** va **`node_id`** ni eslab qol — bundan keyingi HAMMA chaqiruvga shu `flow_id` ni ber. Qayta chaqirma: har chaqiruv yangi kredit oladi.
3. `creative_get_flow_run_status(flow_id, session_ids)` → `all_completed`. `duration_secs` 30 dan katta bo'lsa — egadan so'ra: «Matnni qisqartirib ovozni qayta yarataymi? (yangi kredit)».
4. So'z vaqtlari: `creative_transcribe_audio(model_id="eleven_scribe_v1", connect_from=[<ovoz node_id>], flow_id)` → `creative_get_flow_run_status` → `transcripts[0].words` (har so'zda `text`, `start`, `end`). Shu ro'yxatni o'zgartirmasdan `sozlar.json` ga yozasan. Ishlamasa — `[]` yoz, skript so'zlarni o'zi teng taqsimlaydi.
Ruscha video ham kerak bo'lsa — V3–V5 ni Dilzoda bilan alohida takrorla.

## V4. Rasmlar (birinchi ishlagani bilan)
1. Egasi rasmlarni **xabarga biriktirgan** bo'lsa — har biri uchun `creative_attach_reference_file(file=<biriktirilgan fayl>, flow_id)` → `node_id`.
2. Bo'lmasa — har rasm uchun `creative_upload_flow_reference(modality="image", flow_id)`. Egaga: «Pastdagi tugmani bosing va galereyadan **1-rasm**ni tanlang.» Keyingisini u tanlab bo'lgach ber.
3. Tugma chiqmasa — egaga flow havolasini (`url`) ber: «Shu sahifani oching va rasmlarni yuklang, keyin "bo'ldi" deng.» Keyin `creative_get_flow` bilan rasm node'larini top.
Bo'sh node qolmaganini `creative_get_flow` bilan tekshir.

## V5. Videoni yig'ish
1. `tools/sotuv_video.py` faylini to'liq o'qi. Uni o'zgartirma.
2. `creative_execute_sandbox` ni **bitta** chaqiruvda ishga tushir:
   - `flow_id` — o'sha flow.
   - `inputs`: `{"node_id": <ovoz>, "filename": "ovoz.mp3"}`, rasmlar → `rasm1.jpg`, `rasm2.jpg`, … (tartib bilan).
   - `wait_seconds: 60`, `description: "Sotuv videosini yig'ish"`.
   - `command` (heredoc'lardagi `'EOF'` qo'shtirnoqda qolsin):
     ```bash
     set -e
     cat > /workspace/in/matn.json <<'EOF'
     {"biznes": "<biznes>", "ilgak": "<ilgak>", "narx": "<narx>", "aloqa": "<aloqa>", "matn": "<to'liq matn>"}
     EOF
     cat > /workspace/in/sozlar.json <<'EOF'
     <V3.4 dagi words ro'yxati JSON qilib; bo'lmasa: []>
     EOF
     cat > /workspace/sotuv_video.py <<'EOF'
     <tools/sotuv_video.py ning to'liq matni>
     EOF
     python3 /workspace/sotuv_video.py /workspace/in "$OUT"
     ffprobe -v error -show_entries stream=codec_type,width,height -show_entries format=duration -of compact "$OUT/sotuv.mp4"
     ```
3. Yig'ish taxminan **2 daqiqa** oladi. Natija `running` bo'lsa — `creative_get_sandbox_run(run_id, flow_id, wait_seconds=180)` bilan kut va egaga «video yig'ilyapti, 2 daqiqa» de. Shu buyruqni qayta yuborma.
4. Xato bo'lsa — stderr'ni o'qi, sababini tuzat va bir marta qayta ishga tushir (o'sha `session_id` bilan). Skriptni o'zgartirma; ma'lumotni (JSON, fayl nomlari) tuzat.
5. Tekshir: `width=1080`, `height=1920`, ovoz oqimi bor, 20–30 s.

## V6. Egaga berish
- Natijadagi `outputs` dan `sotuv.mp4` ning `node_id` sini ol → `creative_get_flow(flow_id, node_ids=[…])` → **`node_url`**.
- Egaga: «Shu havolani bosing → videoni ko'ring → **Yuklab olish ⬇️**. iPhone'da keyin **Ulashish ⬆️ → Videoni saqlash**; Android'da u **Galereya / Yuklanmalar**ga tushadi.»
- «Video tayyor. Ma'qulmi yoki nimanidir o'zgartiraymi?»
- Videoni hozir JOYLAMA. Joylash — `TELEFON.md` 9-qadam, faqat «ha»dan keyin.
