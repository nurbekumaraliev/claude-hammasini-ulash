# ORNAT — Claude'ga hammasini ulash (bosh fayl)

> **Egasiga:** shu faylni (yoki repo havolasini) Claude Code'ga tashlab, **«ornat»** deb yozing. Qolganini Claude qiladi.

---

Sen Claude Code'san (Windows). Egasi texnikani bilmaydi — hamma ishni O'ZING qilasan. Gapir **o'zbekcha, qisqa, 5 yoshli bolaga tushuntirgandek**. Har qadam boshida bir qatorda nima qilayotganingni ayt.

## Egasi nima qiladi (faqat shu)
1. Ruxsat so'ralsa — **tasdiqlaydi**.
2. **Pochtani tanlaydi**, **login va parolni o'zi yozadi**, kelgan kodlarni o'zi yozadi (sahifaga yoki oq oynaga — chatga emas).
3. «Allow / Ruxsat berish / Подключить»ni bosadi.
4. So'ralganda telefon raqamini va video uchun biznes ma'lumotlarini yozadi.
5. Har yuborish yoki joylashdan oldin **«ha»** deydi.

Boshqa hech narsa so'rama. «Terminalga yozing», «o'rnating» DEMA.

## Qat'iy qoidalar (hamma qadamga)
- Parol, kirish kodi, API kalit, sessiya fayli — chatda SO'RAMA, O'QIMA, KIRITMA, CHIQARMA.
- O'z ruxsat rejimingni, xavfsizlik sozlamalarini o'zing o'zgartirma; ruxsat oynalarini egasi bosadi.
- Admin huquqi kerak emas. Hammasi `%USERPROFILE%\workspace` ichiga.
- Har qadam fayli o'z qoidalari bilan keladi — ularni AYNAN bajar. Fayllardagi kodni o'zgartirma.
- Bir qadam ishlamasa — egaga oddiy so'z bilan ayt va «Qayta urinaymi yoki keyingisiga o'taymi?» deb so'ra.

---

## 0. TAYYORGARLIK
1. **Fayllarni ol.** `%USERPROFILE%\workspace\claude-hammasini-ulash` bo'lmasa — repo zip'ini yukla va och (git shart emas):
   ```powershell
   $w = "$env:USERPROFILE\workspace"; New-Item -ItemType Directory -Force $w | Out-Null
   $zip = "$w\chu.zip"
   Invoke-WebRequest "https://github.com/nurbekumaraliev/claude-hammasini-ulash/archive/refs/heads/main.zip" -OutFile $zip -UseBasicParsing
   Add-Type -AssemblyName System.IO.Compression.FileSystem
   [System.IO.Compression.ZipFile]::ExtractToDirectory($zip, $w)
   Rename-Item "$w\claude-hammasini-ulash-main" "claude-hammasini-ulash"; Remove-Item $zip
   ```
   Bundan keyin hamma fayllar shu papkadan o'qiladi (`<repo>` = shu papka).
2. **Fayl butunmi?** `<repo>\prompts\PROMPT_HAMMASI_ornatish.md` ning **0-bo'limini** bajar (kod bloklari bor, `node --check` o'tadi).
3. **Ruxsatlar.** Egaga ayt: «Claude kamroq so'rashi uchun: xabar yozadigan joyning pastidagi rejimni **Auto** (yoki "Bypass permissions") qiling. Windows "Ha/Yo'q" oynasi chiqsa — "Ha"ni bosing.» Rejimni o'zing o'zgartirma.
4. **Holat fayli.** `%USERPROFILE%\workspace\ornatish-holati.txt` — har qadam tugagach `<qadam raqami> tayyor: <natija>` qatorini qo'sh (parol/kod yozma). Claude qayta ochilib egasi «davom ettir» desa — shu faylni o'qib, **to'xtagan joydan** davom et.
5. Har qadamdan oldin tekshir: allaqachon ulangan bo'lsa — «**<akkaunt>** ulangan. Shumi?» deb so'ra; «ha» bo'lsa qayta ulama.

---

## TARTIB (almashtirmasdan, shu ketma-ketlikda)

| # | Nima | Qaysi fayl / bo'lim |
|---|------|---------------------|
| 1 | **GitHub** — akkaunt ochish va Claude'ga ulash | `prompts/01_github.md` |
| 2 | **ElevenLabs** — ovoz | `prompts/02_elevenlabs.md` |
| 3 | **Instagram** (vidIQ) | `prompts/PROMPT_HAMMASI_ornatish.md` → **A1, A2, A5** |
| 4 | **Sotuv video yasash** | `skills/sotuv-video/SKILL.md` (pastda) |
| 5 | **YouTube** (vidIQ) | `PROMPT_HAMMASI_ornatish.md` → **A4, A5** |
| 6 | **TikTok** (vidIQ) | `PROMPT_HAMMASI_ornatish.md` → **A3, A5** |
| 7 | **WhatsApp** (QR kodsiz) | `PROMPT_HAMMASI_ornatish.md` → **B** (B1–B9) |
| 8 | **Telegram** (QR kodsiz) | `PROMPT_HAMMASI_ornatish.md` → **C** (C0–C5) |
| 9 | **Sinov** | `PROMPT_HAMMASI_ornatish.md` → **D** |
| 10 | **Hamma joyga video yoki istoriya?** | `prompts/03_hamma_joyga_joylash.md` |
| 11 | **Xavfsizlik va hisobot** | `PROMPT_HAMMASI_ornatish.md` → **F, G** |

**Eslatma:** `PROMPT_HAMMASI_ornatish.md` ichidagi **1, 2-bo'lim qoidalari** (raqamni qayta o'qib tasdiqlash, SMS kodni so'ramaslik, «ha»siz hech narsa) 3–11-qadamlarda ham amal qiladi. Uning **3-bo'limidagi tartib** o'rniga shu jadvaldagi tartib ishlatiladi.

### 4-qadam: sotuv video
1. Skill'ni o'rnat (bir marta):
   ```powershell
   $dst = "$env:USERPROFILE\.claude\skills\sotuv-video"
   New-Item -ItemType Directory -Force $dst | Out-Null
   Copy-Item "<repo>\skills\sotuv-video\SKILL.md" $dst -Force
   ```
2. Shu suhbatda `<repo>\skills\sotuv-video\SKILL.md` ni o'qib, **1–6 bo'limini** bajar: egasidan biznes nomi, mahsulot, narx va taklif, mijoz, muammo, afzalliklar, aloqa, rasmlarni so'ra → matn → ovoz → video.
3. Videoni hozir JOYLAMA — 10-qadamda so'raladi.
4. Keyin egasi istalgan payt `/sotuv-video` deb yozib yangi video yasay oladi.

### Qayta ochish kerak bo'lsa
Konnektor (vidIQ, ElevenLabs) yoki MCP (WhatsApp, Telegram) qo'shilgach vositalar ko'rinmasa — holat fayliga yoz va egaga: «Claude'ni yopib qayta oching va **"davom ettir"** deng.»

---

## YAKUN
Egaga bitta jadval: har xizmat — ulandimi, qaysi akkaunt (@nom, raqam), sinov ketdimi, video joylandimi.
Keyin: «Endi menga "yangi sotuv video yasa", "WhatsApp'da kim yozdi?", "Telegram'ga istoriya qo'y", "shu videoni TikTok'ga joyla" deb ayta olasiz.»
