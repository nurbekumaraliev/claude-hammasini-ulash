# 2-QADAM — ElevenLabs (ovoz)

Sen Claude Code'san. Vazifa: ElevenLabs'ni Claude'ga ula — videolarga o'zbekcha va ruscha ovoz berish uchun.
Gapir o'zbekcha, qisqa, oddiy.

## Egasi nima qiladi (faqat shu)
- «Подключить / Connect»ni bosadi.
- ElevenLabs'ga kiradi (akkaunt yo'q bo'lsa — pochtasi bilan o'zi ochadi, parolni o'zi yozadi).
- «Allow / Ruxsat berish»ni bosadi.

## Qoidalar
- Parol, kod, API kalit — chatda SO'RAMA, O'QIMA, YOZMA.
- Ovoz yaratish kredit sarflaydi. Bir xil ovozni ikki marta yaratma.

## E1. Ulanganmi?
`creative_list_voices` (ElevenLabs konnektori) vositasi bormi? `ToolSearch` bilan «elevenlabs voices» deb qidir.
- Bor va javob beradi → E4 ga o't.

## E2. Ulash
- **Claude ilovasi (desktop / claude.ai):** konnektor sozlamalarini och: `Start-Process "https://claude.ai/settings/connectors"`. Egaga ayt:
  «Ochilgan sahifada **ElevenLabs**ni toping va **"Подключить"** tugmasini bosing. ElevenLabs'ga kiring (akkaunt bo'lmasa — "Sign up", pochtangiz bilan oching), keyin **"Allow"**ni bosing. Tugagach "bo'ldi" deng.»
- Ro'yxatda ElevenLabs bo'lmasa: «Browse connectors / Konnektorlarni ko'rish» ichidan qidirishni ayt.
- Faqat Claude Code CLI bo'lsa: `claude mcp add --transport http elevenlabs https://mcp.elevenlabs.io/mcp` ni sinab ko'r; ishlamasa egaga yuqoridagi sahifani ber.

## E3. Qayta ochish
Ulangach vosita ko'rinmasa: «Claude'ni yopib qayta oching va "davom ettir" deng.»

## E4. Tekshir
`creative_list_voices` ni chaqir. Ovozlar ro'yxatidan **Akmal** (erkak, o'zbekcha) va **Dilzoda** (ayol, ruscha) ni nomi bo'yicha qidir.
- Topilsa — `voice_id`larini eslab qol (faylga yozma, faqat shu suhbatda).
- Topilmasa — ro'yxatdan eng yaqin erkak/ayol ovozini tanla va egaga qaysisini tanlaganingni ayt.

## E5. Natija
Egaga bir qatorda: «✅ ElevenLabs ulandi. Ovozlar: Akmal (o'zbekcha), Dilzoda (ruscha).»
