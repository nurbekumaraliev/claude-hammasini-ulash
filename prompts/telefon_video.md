# TELEFONDA SOTUV VIDEOSI (iPhone va Android)

Videoni **ElevenLabs'ning bulutdagi qutisida** (`creative_execute_sandbox`) yig'asan — oddiy suhbatda ham, Code bo'limida ham (Code bo'limidagi terminalga ffmpeg o'rnatma: ovoz va rasmlar u yerga yetib bormaydi).
Qutida ffmpeg va python3 bor, internet yo'q. Hamma narsa bitta **flow**da bo'lishi shart.
Gapir o'zbekcha, qisqa. Natija: 1080×1920, 20–30 s, kadrlar tez almashadi, matn animatsiya bilan, so'zma-so'z subtitr.
Bu fayl o'zi yetarli — boshqa faylni (SKILL.md va h.k.) o'qish shart emas.

## V1. Ma'lumot yig'ish
Egasi quyidagi shablonni to'ldirib yuborgan bo'lsa — undan ol. Bo'lmasa shablonni **bitta xabarda** yubor: «Shuni nusxalab, o'zingiznikini yozib yuboring.»

```
Biznes nomi: [masalan: Lazzat Kafe]
Mahsulot: [masalan: ofisga tushlik yetkazib berish]
Narx va taklif: [masalan: 35 000 so'm, birinchi buyurtmaga 20% chegirma]
Mijoz: [masalan: ofis xodimlari]
Muammo: [masalan: tushlikka vaqt yo'q, mazali taom topish qiyin]
Afzalliklar: [masalan: 30 daqiqada yetkazamiz, uy taomi, bepul yetkazish]
Aloqa: [masalan: +998 90 123 45 67 yoki @lazzat_kafe]
Rasmlar: [rasmlarni shu xabarga biriktiring, 1–6 ta]
```

- Ovoz va uslub tayyor, so'rama: o'zbekcha videoda **Akmal** (erkak), ruscha videoda **Dilzoda** (ayol); jonli, kadrlar tez almashadi, matn animatsiya bilan, so'zma-so'z subtitr, 9:16, 20–30 soniya.
- Yetishmay qolganini keyin birma-bir so'ra (misoli bilan).
- So'ra: «Qaysi tilda? 1) O'zbekcha 2) Ruscha 3) Ikkalasi»
- Rasm yo'q bo'lsa — «Rasmsiz, rangli fon bilan yasaymi?»
- Aloqa raqamini guruhlab qayta o'qib tasdiqla: «+998 90 123 45 67 — to'g'rimi?»
- Hammasi yig'ilgach, bitta ro'yxat qilib ko'rsat va «Shu bilan yasaymi?» de. «Ha»siz boshlama.

## V2. Matn (ssenariy)
20–30 soniya ≈ 55–75 so'z. Tuzilishi:
1. **Ilgak (0–3 s):** muammoni savol qilib ayt («Tushlikka vaqt yo'qmi?»).
2. **Yechim (3–10 s):** biznes nomi + mahsulot.
3. **Afzalliklar (10–20 s):** 2–3 ta, qisqa.
4. **Taklif (20–25 s):** narx + chegirma (raqamlarni so'z bilan yoz: «o'ttiz besh ming so'm»).
5. **Chaqiruv (25–30 s):** «Hoziroq yozing!»

Ruscha video uchun matnni tabiiy ruschaga o'gir (so'zma-so'z emas). Matnni egaga ko'rsat, «Matn ma'qulmi?» — tuzatish bo'lsa tuzat.
Videodagi katta yozuvlar uchun 4 ta qisqa matn tayyorla:
- `ilgak` — muammo savoli (6 so'zgacha)
- `narx` — narx va chegirma (masalan «35 000 so'm · −20%»)
- `biznes` — biznes nomi
- `aloqa` — telefon yoki @nom

## V3. Ovoz
1. Ovoz: `creative_list_voices(search="Akmal")` → tili **uz** bo'lgani (o'zbekcha video); `creative_list_voices(search="Dilzoda")` (ruscha video — bu ovoz ruscha matnni ham o'qiydi). `voice_id` faqat shu ro'yxatdan olinadi.
2. Egaga narxini ayt va «ha» ol: «Ovoz ≈ 300 kredit (20 soniya), video yig'ish ≈ 2 daqiqa ishlaydi va yana biroz kredit oladi. Boshlaymi?» Keyin **bir marta** chaqir:
   `creative_generate_speech(prompt=<matn>, voice_id, model_id="eleven_v4", generations_count=1)`.
   `generations_count=1` — ataylab: ikkinchi variant ikki baravar kredit oladi va video uchun bitta ovoz kerak. Javobdagi **`flow_id`** va **`node_id`** ni eslab qol — bundan keyingi HAMMA chaqiruvga shu `flow_id` ni ber. Qayta chaqirma: har chaqiruv yangi kredit oladi.
3. Keyingi qadamga natija kerak, shuning uchun holatni o'zing tekshir: `creative_get_flow_run_status(flow_id, session_ids)` → `all_completed`. `duration_secs` 30 dan katta bo'lsa — egadan so'ra: «Matnni qisqartirib ovozni qayta yarataymi? (yangi kredit)».
4. So'z vaqtlari (sinovda 0 kredit): `creative_transcribe_audio(model_id="eleven_scribe_v1", connect_from=[<ovoz node_id>], flow_id)` → `creative_get_flow_run_status` → `transcripts[0].words` (har so'zda `text`, `start`, `end`). Shu ro'yxatni o'zgartirmasdan `sozlar.json` ga yozasan. Ishlamasa — `[]` yoz, skript so'zlarni o'zi teng taqsimlaydi.
Ruscha video ham kerak bo'lsa — V3–V5 ni Dilzoda bilan alohida takrorla.

## V4. Rasmlar (birinchi ishlagani bilan)
1. Egasi rasmlarni **xabarga biriktirgan** bo'lsa va ilova ularni vositaga fayl qilib bera olsa — har biri uchun `creative_attach_reference_file(file=<biriktirilgan fayl>, flow_id)` → `node_id`. `file` ni o'zing to'qib yozma; xato bersa — 2-yo'lga o't.
2. Bo'lmasa — har rasm uchun `creative_upload_flow_reference(modality="image", flow_id)`. Egaga: «Pastdagi tugmani bosing va galereyadan **1-rasm**ni tanlang.» Keyingisini u tanlab bo'lgach ber.
3. Tugma chiqmasa — egaga flow havolasini (`url`) ber: «Shu sahifani oching va rasmlarni yuklang, keyin "bo'ldi" deng.» Keyin `creative_get_flow` bilan rasm node'larini top.
Bo'sh node qolmaganini `creative_get_flow` bilan tekshir. Rasm formati muhim emas (JPG, PNG, WebP, iPhone HEIC) — skript o'zi to'g'rilaydi va yonboshlab qolgan rasmni tik qiladi.

## V5. Videoni yig'ish
1. `tools/sotuv_video.py` faylini to'liq o'qi. Uni o'zgartirma.
2. `creative_execute_sandbox` ni **bitta** chaqiruvda ishga tushir:
   - `flow_id` — o'sha flow.
   - `inputs`: `{"node_id": <ovoz>, "filename": "ovoz.mp3"}`, rasmlar → `rasm1.jpg`, `rasm2.jpg`, … (egasi bergan tartibda; nomdagi `.jpg` shart, ichidagi format har xil bo'lsa ham).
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
5. Tekshir: `width=1080`, `height=1920`, ovoz oqimi bor, 20–30 s. Skript natijasidagi `"rasm"` soni egasi bergan rasmlar soniga teng bo'lsin; kam bo'lsa — qaysi rasm o'qilmaganini egaga ayt.

## V6. Egaga berish
- Natijadagi `outputs` dan `sotuv.mp4` ning `node_id` sini ol → `creative_get_flow(flow_id, node_ids=[…])` → **`node_url`**.
- Egaga: «Shu havolani bosing → videoni ko'ring → **Yuklab olish ⬇️**. iPhone'da keyin **Ulashish ⬆️ → Videoni saqlash**; Android'da u **Galereya / Yuklanmalar**ga tushadi. Sahifa kirishni so'rasa — ElevenLabs akkauntingiz bilan kiring.»
- «Video tayyor. Ma'qulmi yoki nimanidir o'zgartiraymi?»
- Videoni hozir JOYLAMA. Joylash — `TELEFON.md` 9-qadam, faqat «ha»dan keyin.
