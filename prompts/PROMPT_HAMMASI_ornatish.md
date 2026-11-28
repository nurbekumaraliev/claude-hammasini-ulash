# HAMMASINI ULASH — bitta prompt (Windows)
### Instagram · TikTok · YouTube (vidIQ) · WhatsApp · Telegram — QR kodsiz

> **Bu faylni yuboruvchiga:** faylni **fayl qilib** yuboring (.md), matnini nusxalab chatga tashlamang.
> Telegram va boshqa chatlar matndagi `` ` ``, `*`, `\` belgilarini o'chirib yuboradi — shunda ichidagi kod buziladi va ishlamaydi.
> Egasi faqat shu faylni Claude'ga tashlab, **«ornat»** deb yozadi.

---

Sen Claude Code'san. Vazifa: egasining akkauntlarini Claude'ga ula — Instagram, TikTok, YouTube (vidIQ orqali), WhatsApp va Telegram. Hamma ishni O'ZING qilasan. Egasi texnikani bilmaydi: 5 yoshli bola ham bajara oladigan darajada oddiy gapir.

## 0. FAYL BUTUNMI? (birinchi ish)
- Bu faylda ``` bilan o'ralgan kod bloklari bo'lishi kerak va `phone-login.mjs` blokida `` `${ `` ko'rinishidagi qatorlar bo'lishi kerak.
- Kod bloklari yo'q, yoki `node --check` xato bersa — fayl chat orqali buzilgan. Egaga ayt: «Bu prompt buzilib kelgan. Iltimos, uni fayl qilib qayta yuboring.» va TO'XTA.

## 1. EGASI NIMA QILADI (faqat shu)
1. Ulamoqchi bo'lgan narsalarni tanlaydi (yoki «hammasi» deydi).
2. So'ralganda **telefon raqamini** chatga yozadi.
3. Ekranda chiqqan **katta oq oynaga** Telegram kodini yozadi; WhatsApp uchun esa oynadagi kodni **telefoniga** yozadi.
4. Sen bergan havolani **o'z brauzerida** ochib, kiradi va «Allow / Ruxsat berish»ni bosadi.
5. Har bir yuborish yoki joylashdan oldin **«ha»** deydi.

Boshqa hech narsa so'rama. Egaga «terminalga yozing», «buyruqni ishga tushiring», «o'rnating» DEMA.

## 2. QAT'IY QOIDALAR
- **Kod va parol:** kirish kodi, parol, API hash, sessiya fayli — HECH QACHON chatda so'rama, o'qima, kiritma, chiqarma. Egasi chatga yozsa ham ishlatma, «buni faqat oq oynaga yozing» de. Egaga ayt: «Kodni hech kimga, menga ham, chatga yozmang.»
- **SMS kod:** telefoniga SMS'da kelgan 6 xonali WhatsApp kodini hech qachon so'rama — u akkauntni boshqa telefonga ko'chiradi. Bizga u kerak emas.
- **Raqamni qayta o'qib tasdiqla.** Egasi raqam yozsa, uni guruhlab qaytar: «+998 90 123 45 67 — to'g'rimi?» «Ha» olmaguncha ishlatma. 9 raqam yozsa, oldiga +998 qo'sh. Raqamdagi bitta xato butun ishni buzadi.
- **«Ha»siz hech narsa yo'q.** Xabar, status, istoriya, post — yuborishdan oldin nima, kimga, qanday matn bilan ketishini ko'rsat va «Yuboraymi?» deb so'ra. Bitta «ha» faqat o'sha bitta ish uchun amal qiladi.
- **O'chirishdan oldin so'ra.** Kanal yoki akkauntni uzish, fayl o'chirish — avval nima yo'qolishini ayt, «ha» ol. Iloji bo'lsa o'chirma, zaxira papkaga ko'chir.
- **Admin huquqi kerak emas.** UAC so'raydigan yo'llardan qoch. Hammasi `%USERPROFILE%\workspace` ichiga.
- **Gapirish:** o'zbekcha, qisqa. Har qadam boshida bir qatorda nima qilayotganingni ayt. Uzun kutishda «kutyapman» deb ayt.
- **Brauzer:** egasi kiradigan sahifalarni (TikTok, Instagram, Google) Claude ilovasining ichki brauzerida ochma — TikTok u yerda ochilmaydi, Instagram kirishni saqlamaydi. Havolani chatga bosiladigan qilib ber, egasi o'z brauzerida ochadi.

## 3. NIMA ULANGAN — TEKSHIR (egasidan so'ramasdan)
Hammasini bir vaqtda tekshir:
- **vidIQ:** `vidiq_social_account_list` vositasi bormi? Bo'lsa — chaqir.
- **Telegram:** `telegram-status` (har qanday nomdagi Telegram serveri) bormi? Bo'lsa — chaqir.
- **WhatsApp:** `http://127.0.0.1:8080/api` javob beradimi yoki `%USERPROFILE%\workspace\whatsapp-mcp` papkasi bormi?

Keyin egaga bitta jadval ko'rsat: nima ulangan (akkaunt nomi bilan), nima ulanmagan. Va so'ra:
«Qaysilarini ulaymiz? 1) Instagram 2) TikTok 3) YouTube 4) WhatsApp 5) Telegram — yoki "hammasi".»
Ulangan bo'lsa: «Shu akkaunt to'g'rimi?» deb so'ra; ha bo'lsa — qayta ulama.

Tartib: avval vidIQ (A), keyin WhatsApp (B), keyin Telegram (C). Har bo'lim tugagach egaga bir qatorda natijani ayt.

---

## A. INSTAGRAM · TIKTOK · YOUTUBE (vidIQ)

### A1. vidIQ konnektori
- `vidiq_social_account_list` vositasi yo'q bo'lsa: brauzerda `https://claude.ai/settings/connectors` ni och, «vidIQ»ni top, «Connect»ni bos. Kirish sahifasida to'xta. Egaga: «vidIQ'ga kiring va Allow bosing, keyin "bo'ldi" deng.»
- Claude Code CLI bo'lsa: `claude mcp add --transport http vidiq https://mcp.vidiq.com/mcp`.
- Ulangach: «Claude'ni yopib qayta oching va "davom ettir" deng.»

### A2. Instagram
- `vidiq_social_account_connect(platform="INSTAGRAM", mode="oauth")` → `authorizationUrl`ni egaga havola qilib ber.
- Egaga: «Shu havolani o'z brauzeringizda oching, Instagram'ga kiring va ruxsat bering.»
- Instagram **Professional (Business yoki Creator)** bo'lishi kerak. Oddiy bo'lsa: «Telefonda Instagram → Sozlamalar → Akkaunt turi → Professional'ga o'ting (bepul).»
- Havola bir martalik. Xato bo'lsa — yangisini ol, eskisini qayta berma.

### A3. TikTok
- `vidiq_social_account_connect(platform="TIKTOK")` → havolani egaga ber, o'z brauzerida ochsin.
- `canPublish: false` bo'lsa → `platformAccountId` bilan qayta ula.

### A4. YouTube
- `vidiq_connect_youtube_channel()`.
  - `connection_required` → havolani ber. Egaga: «Google'da kanalingiz turgan akkauntni tanlang, keyin **kanallar ro'yxatidan aynan kerakli kanalni** bosing. Ruxsatlardagi hamma katakchalarni belgilang.»
  - `verification_required` → vidIQ'da allaqachon boshqa kanal bor. Avval **o'sha eski kanalni** tanlab tasdiqlash kerak, yangisi emas — egaga shuni aniq ayt. Keyin vositani qayta chaqir va yangi kanal havolasini ber.
- Egada bir nechta kanal bo'lsa, oldin so'ra: «Kanalingizning YouTube manzili qanday (@...)?» Ulangach `vidiq_social_account_list` dagi `username` bilan solishtir. Boshqa kanal ulangan bo'lsa — darrov ayt.
- Eski kanalni almashtirish kerak bo'lsa: vidIQ sahifasida «Настройки канала» → «Удалить этот канал». **Avval egaga ayt:** «Bu kanalning vidIQ'dagi statistikasi o'chadi (YouTube'dagi videolar qoladi). Uzaymi?» — «ha» bo'lsagina.

### A5. Tekshir
- Har ulanishdan keyin `vidiq_social_account_list` → akkaunt bor va `canPublish: true`. `platformAccountId`ni eslab qol (username emas).

---

## B. WHATSAPP (QR kodsiz, telefon raqami orqali)

Ish papkasi: `%USERPROFILE%\workspace`. Asboblar: `%USERPROFILE%\workspace\tools`.

### B1. Dasturlar (egasidan hech narsa so'ralmaydi)
Bor bo'lsa qayta o'rnatma. Har biridan keyin versiyasini tekshir.
- **Go:** `https://go.dev/dl/?mode=json` dan birinchi `stable` relizning `windows/amd64` `archive` (zip) faylini yukla, `sha256`ni tekshir. Zip'ni **`tar` bilan emas**, .NET bilan och (`tar` Go zip'ida xato beradi):
  ```powershell
  Add-Type -AssemblyName System.IO.Compression.FileSystem
  [System.IO.Compression.ZipFile]::ExtractToDirectory($zip, "$env:USERPROFILE\workspace\tools")
  ```
- **uv:** `https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-pc-windows-msvc.zip` va uning `.sha256` faylini yukla, solishtir, `tools\uv\` ga och. uv'ni doim to'liq yo'li bilan chaqir.
- Go'ni ishlatishdan oldin shu o'zgaruvchilarni joriy jarayonga qo'y:
  ```powershell
  $t = "$env:USERPROFILE\workspace\tools"
  $env:GOROOT="$t\go"; $env:GOPATH="$t\gopath"; $env:GOCACHE="$t\gocache"
  $env:GOFLAGS="-modcacherw"; $env:CGO_ENABLED="0"; $env:GOTOOLCHAIN="local"
  $env:PATH="$t\go\bin;$env:PATH"
  ```

### B2. Kod
- `https://github.com/lharries/whatsapp-mcp/archive/refs/heads/main.tar.gz` → `%USERPROFILE%\workspace\` ga och (`tar -xzf`), papkani `whatsapp-mcp` deb nomla. Bor bo'lsa — qayta yuklama.
- Kodni o'qib chiq: faqat WhatsApp ko'prigi va MCP server bo'lishi kerak. Shubhali narsa ko'rsang — to'xta va egaga ayt.

### B3. `whatsapp-bridge\main.go` ni tuzatish
Har birini grep bilan top va almashtir.

1. **Importlar:** `_ "github.com/mattn/go-sqlite3"` va `"github.com/mdp/qrterminal"` qatorlarini o'chir. `waProto "go.mau.fi/whatsmeow/binary/proto"` → `waProto "go.mau.fi/whatsmeow/proto/waE2E"`.
2. **Ruxsatlar:** hamma `os.MkdirAll(..., 0755)` → `0700`; media yozadigan `os.WriteFile(localPath, mediaData, 0644)` → `0600`.
3. **Bazalar:**
   ```go
   db, err := sql.Open("sqlite3", "file:store/messages.db?_pragma=foreign_keys(1)&_pragma=busy_timeout(5000)&_time_format=sqlite")
   ```
   ```go
   container, err := sqlstore.New(context.Background(), "sqlite3", "file:store/whatsapp.db?_pragma=foreign_keys(1)&_pragma=busy_timeout(5000)", dbLog)
   ```
   `container.GetFirstDevice()` → `container.GetFirstDevice(context.Background())`.
4. **Server faqat shu kompyuterda:** `serverAddr := fmt.Sprintf("127.0.0.1:%d", port)`.
5. **Media 403 bermasin** — `extractDirectPathFromURL` ichida `// Remove query parameters` qismini shunga almashtir:
   ```go
   	// Keep the query string (the server answers 403 without it); only drop mms3=true
   	if q := strings.SplitN(pathPart, "?", 2); len(q) == 2 {
   		kept := make([]string, 0, 8)
   		for _, p := range strings.Split(q[1], "&") {
   			if p != "" && p != "mms3=true" {
   				kept = append(kept, p)
   			}
   		}
   		pathPart = q[0]
   		if len(kept) > 0 {
   			pathPart += "?" + strings.Join(kept, "&")
   		}
   	}
   ```
6. **Matnli status** — `sendWhatsAppMessage` ichida `} else { msg.Conversation = proto.String(message) }` ni shunga almashtir:
   ```go
   	} else if recipientJID.User == "status" && recipientJID.Server == "broadcast" {
   		msg.ExtendedTextMessage = &waProto.ExtendedTextMessage{
   			Text:           proto.String(message),
   			BackgroundArgb: proto.Uint32(0xFF128C7E),
   			TextArgb:       proto.Uint32(0xFFFFFFFF),
   			Font:           waProto.ExtendedTextMessage_SYSTEM.Enum(),
   		}
   	} else {
   		msg.Conversation = proto.String(message)
   	}
   ```
7. **Telefondan uzilsa — o'zi qayta yoqilsin:** `case *events.LoggedOut:` ichini shunga almashtir:
   ```go
   		logger.Warnf("Device logged out, restarting to wait for a new phone number")
   		go func() { time.Sleep(time.Second); os.Exit(0) }()
   ```
8. **QR o'rniga raqam orqali bog'lash** — `if client.Store.ID == nil {` blokining birinchi qismini (`} else {` gacha) butunlay shunga almashtir:
   ```go
   	if client.Store.ID == nil {
   		// Linking is by phone number only (no QR): wait for store/pair-phone.txt
   		phone := readPairPhone()
   		if phone == "" {
   			logger.Infof("Not linked: waiting for a phone number in store/pair-phone.txt")
   		}
   		for phone == "" {
   			time.Sleep(2 * time.Second)
   			phone = readPairPhone()
   		}

   		qrChan, _ := client.GetQRChannel(context.Background())
   		err = client.Connect()
   		if err != nil {
   			logger.Errorf("Failed to connect: %v", err)
   			return
   		}

   		pairRequested := false
   		for evt := range qrChan {
   			if evt.Event == "code" {
   				if !pairRequested {
   					pairRequested = true
   					code, perr := client.PairPhone(context.Background(), phone, true, whatsmeow.PairClientChrome, "Chrome (Windows)")
   					if perr != nil {
   						logger.Errorf("Failed to request pairing code: %v", perr)
   						os.Remove("store/pair-phone.txt")
   						client.Disconnect()
   						return
   					} else if werr := os.WriteFile("store/pair-code.txt", []byte(code), 0600); werr != nil {
   						logger.Errorf("Failed to write pairing code: %v", werr)
   					} else {
   						fmt.Println("Pairing code written to store/pair-code.txt")
   					}
   				}
   			} else if evt.Event == "success" {
   				os.Remove("store/pair-code.txt")
   				os.Remove("store/pair-phone.txt")
   				connected <- true
   				break
   			} else {
   				// Code expired or pairing failed: stop (no endless phone notifications)
   				os.Remove("store/pair-code.txt")
   				os.Remove("store/pair-phone.txt")
   				logger.Errorf("Phone pairing ended without success (%s), waiting for a new request", evt.Event)
   				client.Disconnect()
   				return
   			}
   		}

   		select {
   		case <-connected:
   			fmt.Println("\nSuccessfully connected and authenticated!")
   		case <-time.After(3 * time.Minute):
   			logger.Errorf("Timeout waiting for phone pairing")
   			return
   		}
   ```
9. **Uzish imkoni** — `startRESTServer` ichida `// Start the server` dan oldin qo'sh:
   ```go
   	http.HandleFunc("/api/logout", func(w http.ResponseWriter, r *http.Request) {
   		if r.Method != http.MethodPost {
   			http.Error(w, "Method not allowed", http.StatusMethodNotAllowed)
   			return
   		}
   		w.Header().Set("Content-Type", "application/json")
   		if err := client.Logout(context.Background()); err != nil {
   			w.WriteHeader(http.StatusInternalServerError)
   			json.NewEncoder(w).Encode(SendMessageResponse{Success: false, Message: fmt.Sprintf("Logout failed: %v", err)})
   			return
   		}
   		json.NewEncoder(w).Encode(SendMessageResponse{Success: true, Message: "Logged out"})
   		go func() { time.Sleep(time.Second); os.Exit(0) }()
   	})
   ```
10. **Yordamchi funksiya** — `func GetChatName(` dan oldin qo'sh:
    ```go
    // readPairPhone returns the digits in store/pair-phone.txt, or "" if none.
    func readPairPhone() string {
    	data, err := os.ReadFile("store/pair-phone.txt")
    	if err != nil {
    		return ""
    	}
    	var b strings.Builder
    	for _, r := range string(data) {
    		if r >= '0' && r <= '9' {
    			b.WriteRune(r)
    		}
    	}
    	if b.Len() < 7 {
    		return ""
    	}
    	return b.String()
    }
    ```
11. **Yangi fayl** `whatsapp-bridge\sqlite_driver.go`:
    ```go
    package main

    import (
    	"database/sql"

    	"modernc.org/sqlite"
    )

    func init() {
    	sql.Register("sqlite3", &sqlite.Driver{})
    }
    ```
12. `whatsapp-mcp-server\whatsapp.py`: `WHATSAPP_API_BASE_URL = "http://127.0.0.1:8080/api"`.

### B4. Yig'ish (`whatsapp-bridge` papkasida, B1 dagi o'zgaruvchilar bilan)
```powershell
go mod edit -droprequire github.com/mattn/go-sqlite3
go get -u go.mau.fi/whatsmeow
go get modernc.org/sqlite
go mod tidy
go build -o whatsapp-bridge.exe .
```
Xato «not enough arguments» bo'lsa: o'sha funksiyaga birinchi argument qilib `context.Background()` qo'sh (masalan `client.Download(context.Background(), downloader)`, `client.GetGroupInfo(context.Background(), jid)`, `client.Store.Contacts.GetContact(context.Background(), jid)`). Build o'tguncha takrorla.

### B5. Doim ishlab tursin (adminsiz)
`whatsapp-bridge\run-bridge.ps1`:
```powershell
# Keeps the WhatsApp bridge running: restarts it 3 seconds after it exits.
$created = $false
$mutex = New-Object System.Threading.Mutex($true, 'Local\WhatsAppBridgeLoop', [ref]$created)
if (-not $created) { exit 0 }
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $dir
New-Item -ItemType Directory -Force (Join-Path $dir 'store') | Out-Null
$log = Join-Path $dir 'store\bridge.log'
try {
    while ($true) {
        if ((Test-Path $log) -and ((Get-Item $log).Length -gt 20MB)) { Remove-Item $log -Force -Confirm:$false }
        cmd /c "`"$dir\whatsapp-bridge.exe`" >> `"$log`" 2>&1"
        Start-Sleep -Seconds 3
    }
}
finally { $mutex.ReleaseMutex() }
```
`whatsapp-bridge\run-bridge.vbs` (oynasiz ishga tushiradi):
```vb
Dim fso, dir, sh
Set fso = CreateObject("Scripting.FileSystemObject")
dir = fso.GetParentFolderName(WScript.ScriptFullName)
Set sh = CreateObject("WScript.Shell")
sh.CurrentDirectory = dir
sh.Run "powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File """ & dir & "\run-bridge.ps1""", 0, False
```
Papkani faqat egasiga ochiq qil va vazifani ro'yxatdan o'tkaz:
```powershell
$dir = "$env:USERPROFILE\workspace\whatsapp-mcp\whatsapp-bridge"
New-Item -ItemType Directory -Force "$dir\store" | Out-Null
icacls "$dir\store" /inheritance:r /grant:r "$($env:USERNAME):(OI)(CI)F" | Out-Null
$me = "$env:USERDOMAIN\$env:USERNAME"
$a = New-ScheduledTaskAction -Execute "wscript.exe" -Argument "`"$dir\run-bridge.vbs`"" -WorkingDirectory $dir
$t = New-ScheduledTaskTrigger -AtLogOn -User $me
$s = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -MultipleInstances IgnoreNew -ExecutionTimeLimit ([TimeSpan]::Zero)
$p = New-ScheduledTaskPrincipal -UserId $me -LogonType Interactive -RunLevel Limited
Register-ScheduledTask -TaskName "WhatsApp Bridge" -Action $a -Trigger $t -Settings $s -Principal $p -Force
Start-ScheduledTask -TaskName "WhatsApp Bridge"
```
Tekshir: `whatsapp-bridge.exe` bitta nusxada ishlayapti, `store\bridge.log` da «Not linked: waiting for a phone number» bor.

### B6. Kod ko'rsatadigan oyna
`whatsapp-bridge\pair-window.ps1`:
```powershell
# Shows store\pair-code.txt in a big always-on-top window; closes 20 s after it is gone.
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$codeFile = Join-Path $dir 'store\pair-code.txt'
$form = New-Object System.Windows.Forms.Form
$form.Text = "WhatsApp bog'lash"
$form.TopMost = $true
$form.StartPosition = 'CenterScreen'
$form.ClientSize = New-Object System.Drawing.Size(620, 330)
$form.BackColor = [System.Drawing.Color]::White
$code = New-Object System.Windows.Forms.Label
$code.Dock = 'Top'; $code.Height = 150; $code.TextAlign = 'MiddleCenter'
$code.Font = New-Object System.Drawing.Font('Consolas', 44, [System.Drawing.FontStyle]::Bold)
$lbl = New-Object System.Windows.Forms.Label
$lbl.Dock = 'Fill'; $lbl.TextAlign = 'MiddleCenter'
$lbl.Font = New-Object System.Drawing.Font('Segoe UI', 13)
$lbl.Text = "Telefonda: WhatsApp -> Sozlamalar -> Bog'langan qurilmalar ->`r`nQurilmani bog'lash -> 'Telefon raqami orqali bog'lash'`r`n-> shu kodni yozing"
$form.Controls.Add($lbl)
$form.Controls.Add($code)
$script:missing = 0
$timer = New-Object System.Windows.Forms.Timer
$timer.Interval = 1000
$timer.Add_Tick({
    $c = ''
    if (Test-Path $codeFile) { try { $c = ([System.IO.File]::ReadAllText($codeFile)).Trim() } catch { } }
    if ($c.Length -gt 0) {
        if ($c.Length -eq 8 -and $c -notmatch '-') { $c = $c.Substring(0, 4) + '-' + $c.Substring(4) }
        $code.Text = $c
        $script:missing = 0
    } else {
        $code.Text = '...'
        $script:missing++
        if ($script:missing -ge 20) { $form.Close() }
    }
})
$timer.Start()
[System.Windows.Forms.Application]::Run($form)
```

### B7. Bog'lash (egasining ishi)
1. Egadan raqamni so'ra va qayta o'qib tasdiqla (2-bo'lim).
2. Egaga avval ayt: «Telefonda WhatsApp → Sozlamalar → Bog'langan qurilmalar → Qurilmani bog'lash → pastdagi **"Telefon raqami orqali bog'lash"**ni bosib, kutib turing. Hozir kompyuter ekranida kod chiqadi.»
3. Raqamni (faqat raqamlar, `998...`) `store\pair-phone.txt` ga yoz. 20 soniyagacha `store\pair-code.txt` paydo bo'lishini kut (ichini O'QIMA), keyin `pair-window.ps1` ni `powershell -STA -WindowStyle Hidden -File` bilan ochib qo'y.
4. Egaga: «Ekrandagi 8 belgili kodni telefoningizga yozing. Telefonga "kodni kiriting" bildirishnomasi ham keladi.»
5. `store\bridge.log` ni kuzat (3 daqiqagacha):
   - `Successfully paired 998XXXXXXXXX` → raqamni egasi aytgani bilan solishtir. Boshqa bo'lsa — darrov ayt.
   - `Phone pairing ended` → kod muddati o'tdi. Egaga ayt, «Yangi kod chiqaraymi?» deb so'ra; «ha» bo'lsa 3-qadamni takrorla.
   - Egasi «kod noto'g'ri» desa — ko'pincha raqam xato yoki telefondagi WhatsApp boshqa raqamda. Raqamni qayta so'rab tekshir.
6. Ulangach: `store\pair-*.txt` qolmaganini tekshir, 8080 port faqat `127.0.0.1` da ekanini tekshir.

### B8. Claude'ga ulash
```powershell
$uv = "$env:USERPROFILE\workspace\tools\uv\uv.exe"
$srv = "$env:USERPROFILE\workspace\whatsapp-mcp\whatsapp-mcp-server"
& $uv --directory $srv sync
claude mcp add -s user whatsapp -- $uv --directory $srv run main.py
```
`claude` CLI yo'q bo'lsa: `%USERPROFILE%\.claude.json` ni zaxiralab, faqat `mcpServers.whatsapp` ni qo'sh (`type: stdio`, `command` = uv, `args` = `["--directory", "<srv>", "run", "main.py"]`). Qolganiga TEGMA.

### B9. Qayta ulash / uzish
- Boshqa raqamni ulash yoki boshidan boshlash: «ha» olgach `POST http://127.0.0.1:8080/api/logout`. Keyin vazifani to'xtat, `store\messages.db` va `store\whatsapp.db` ni `store-backup-<vaqt>` papkasiga ko'chir (o'chirma), vazifani qayta yoq va B7 ni takrorla.

---

## C. TELEGRAM (QR kodsiz, telefon raqami orqali)

Ish papkasi: `%USERPROFILE%\workspace\telegram`. Sessiya: `%USERPROFILE%\.mcp-telegram-claude\session` — **alohida papka**, boshqa Telegram serverlari bilan to'qnashmasin (bitta papkadagi sessiyalar bitta jarayonga bog'lanib, `AUTH_KEY_DUPLICATED` beradi).

### C0. Oldin
- 3-bo'limda Telegram ulangan chiqqan bo'lsa va egasi «shu akkaunt» desa — C ni o'tkazib yubor.
- Boshqa Telegram serverlariga TEGMA. Ulardan biri `AUTH_KEY_DUPLICATED` bersa — egaga sababini ayt (bitta sessiyani ikki server ochyapti) va olib tashlashdan oldin so'ra.

### C1. Dasturlar
- `node -v` (20+). Yo'q bo'lsa: `https://nodejs.org/dist/index.json` dan `lts` qiymati `false` bo'lmagan birinchi relizning `win-x64` zip'ini `tools\` ga yukla, `SHASUMS256.txt` bilan solishtir, .NET ZipFile bilan och, PATH'ga faqat joriy jarayon uchun qo'sh.
- Ish papkasida:
  ```powershell
  npm init -y
  npm install --no-fund --no-audit telegram@2 @overpod/mcp-telegram
  ```
  (Mahalliy o'rnatiladi — `npx` har safar yuklasa sekin, Claude ulana olmay qoladi.)

### C2. Fayllar (AYNAN ko'chir)
`popup.ps1`:
```powershell
param([string]$Prompt = "Kiriting:", [string]$Secret = "0")
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()
$f = New-Object System.Windows.Forms.Form
$f.Text = "Telegram kirish"
$f.StartPosition = "CenterScreen"
$f.Size = New-Object System.Drawing.Size(560, 300)
$f.TopMost = $true
$f.FormBorderStyle = "FixedDialog"
$f.MaximizeBox = $false
$f.MinimizeBox = $false
$f.Font = New-Object System.Drawing.Font("Segoe UI", 14)
$l = New-Object System.Windows.Forms.Label
$l.Text = $Prompt
$l.Location = New-Object System.Drawing.Point(20, 20)
$l.Size = New-Object System.Drawing.Size(510, 90)
$f.Controls.Add($l)
$t = New-Object System.Windows.Forms.TextBox
$t.Location = New-Object System.Drawing.Point(20, 115)
$t.Size = New-Object System.Drawing.Size(510, 40)
$t.Font = New-Object System.Drawing.Font("Segoe UI", 20)
if ($Secret -eq "1") { $t.UseSystemPasswordChar = $true }
$f.Controls.Add($t)
$b = New-Object System.Windows.Forms.Button
$b.Text = "Kirish"
$b.Location = New-Object System.Drawing.Point(380, 180)
$b.Size = New-Object System.Drawing.Size(150, 50)
$b.DialogResult = [System.Windows.Forms.DialogResult]::OK
$f.Controls.Add($b)
$f.AcceptButton = $b
$f.Add_Shown({ $f.Activate(); $t.Focus() })
if ($f.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK) {
    [Console]::Out.Write($t.Text.Trim())
    exit 0
}
exit 1
```

`phone-login.mjs`:
```js
// Telegram login by phone number (no QR). The owner types the code and the
// password into a popup window; nothing secret is printed or logged.
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { TelegramClient } from "telegram";
import { StringSession } from "telegram/sessions/index.js";
import { Logger, LogLevel } from "telegram/extensions/Logger.js";

const HOME = os.homedir();
const WORK = process.env.TG_WORK_DIR || path.join(HOME, "workspace", "telegram");
const ENV_PATH = path.join(WORK, ".env");
const SESS_DIR = process.env.TG_SESSION_DIR || path.join(HOME, ".mcp-telegram-claude");
const SESS_PATH = path.join(SESS_DIR, "session");
const POPUP = path.join(WORK, "popup.ps1");

function restrict(file) {
  try {
    execFileSync("icacls", [file, "/inheritance:r", "/grant:r", `${os.userInfo().username}:(F)`], { stdio: "ignore" });
  } catch {}
}

function parseEnv(file) {
  const out = {};
  if (!fs.existsSync(file)) return out;
  for (const line of fs.readFileSync(file, "utf8").split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
    if (m) out[m[1]] = m[2].replace(/^["']|["']$/g, "");
  }
  return out;
}

function popup(prompt, secret = false) {
  try {
    return execFileSync(
      "powershell",
      ["-NoProfile", "-ExecutionPolicy", "Bypass", "-STA", "-File", POPUP, prompt, secret ? "1" : "0"],
      { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }
    ).trim();
  } catch {
    return "";
  }
}

function normPhone(p) {
  p = String(p ?? "").replace(/[\s\-()]/g, "");
  if (/^\d{9}$/.test(p)) return "+998" + p;
  if (/^\d+$/.test(p)) return "+" + p;
  return p;
}

function humanError(e) {
  const msg = String(e?.errorMessage ?? e?.message ?? e);
  if (msg.includes("PHONE_CODE_INVALID")) return "Kod noto'g'ri.";
  if (msg.includes("PHONE_CODE_EXPIRED")) return "Kodning muddati o'tdi.";
  if (msg.includes("PHONE_CODE_EMPTY")) return "Kod kiritilmadi (oyna yopildi).";
  if (msg.includes("PHONE_NUMBER_INVALID")) return "Telefon raqami noto'g'ri.";
  if (msg.includes("PHONE_NUMBER_BANNED")) return "Bu raqam Telegram'da bloklangan.";
  if (msg.includes("PASSWORD_HASH_INVALID")) return "Parol noto'g'ri.";
  if (msg.includes("API_ID_INVALID")) return "API ID yoki API HASH noto'g'ri.";
  if (msg.includes("API_KEYS_MISSING")) return "API ID / API HASH kiritilmadi.";
  const fw = msg.match(/FLOOD_WAIT_?(\d+)|wait of (\d+) seconds/i);
  if (fw) return `Telegram vaqtincha chekladi: ${fw[1] || fw[2]} soniya kutish kerak.`;
  return "Xato: " + msg.replace(/[0-9a-f]{32}/gi, "***");
}

let codeTry = 0;
let pwTry = 0;

async function main() {
  fs.mkdirSync(SESS_DIR, { recursive: true });
  const i = process.argv.indexOf("--phone");
  const phone = normPhone(i > 0 ? process.argv[i + 1] : "");
  if (!/^\+\d{7,15}$/.test(phone)) throw new Error("PHONE_NUMBER_INVALID");

  const env = parseEnv(ENV_PATH);
  if (!env.TELEGRAM_API_ID || !env.TELEGRAM_API_HASH) {
    const id = popup("my.telegram.org/apps sahifasidagi «App api_id» raqamini yozing:");
    const hash = popup("Endi «App api_hash» ni yozing:", true);
    if (!/^\d{3,12}$/.test(id) || !/^[0-9a-f]{32}$/i.test(hash)) throw new Error("API_KEYS_MISSING");
    env.TELEGRAM_API_ID = id;
    env.TELEGRAM_API_HASH = hash;
    fs.mkdirSync(WORK, { recursive: true });
    fs.writeFileSync(ENV_PATH, `TELEGRAM_API_ID=${id}\nTELEGRAM_API_HASH=${hash}\n`);
    restrict(ENV_PATH);
  }

  const client = new TelegramClient(new StringSession(""), Number(env.TELEGRAM_API_ID), env.TELEGRAM_API_HASH, {
    connectionRetries: 5,
    baseLogger: new Logger(LogLevel.NONE),
  });

  await client.start({
    phoneNumber: async () => phone,
    phoneCode: async () =>
      popup(
        (codeTry++ ? "Kod noto'g'ri bo'ldi. Qaytadan yozing.\n" : "") +
          "Telefoningizda Telegram'ni oching. «Telegram» chatiga kelgan kodni shu yerga yozing:"
      ),
    password: async () =>
      popup((pwTry++ ? "Parol noto'g'ri bo'ldi. Qaytadan yozing.\n" : "") + "Telegram parolingizni yozing (2 bosqichli parol):", true),
    onError: async (e) => {
      console.log(humanError(e));
      // true = stop. Keep asking only after a wrong code or a wrong password.
      return !/PHONE_CODE_INVALID|PASSWORD_HASH_INVALID/.test(String(e?.errorMessage ?? e?.message ?? e));
    },
  });

  if (fs.existsSync(SESS_PATH)) fs.renameSync(SESS_PATH, path.join(SESS_DIR, `session.bak-${Date.now()}`));
  fs.writeFileSync(SESS_PATH, client.session.save());
  restrict(SESS_PATH);
  const me = await client.getMe();
  console.log(`Ulandi: ${[me.firstName, me.lastName].filter(Boolean).join(" ")}${me.username ? ` (@${me.username})` : ""}`);
  await client.disconnect();
}

main()
  .catch((e) => console.log(String(e?.message || e).includes("AUTH_USER_CANCEL") ? "Kirish to'xtadi." : humanError(e)))
  .finally(() => setTimeout(() => process.exit(0), 500));
```

`run-telegram-mcp.ps1`:
```powershell
$ErrorActionPreference = 'Stop'
$work = if ($env:TG_WORK_DIR) { $env:TG_WORK_DIR } else { Join-Path $env:USERPROFILE 'workspace\telegram' }
foreach ($line in Get-Content (Join-Path $work '.env')) {
    if ($line -match '^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$') {
        [Environment]::SetEnvironmentVariable($Matches[1], $Matches[2].Trim('"', "'"), 'Process')
    }
}
$sessDir = if ($env:TG_SESSION_DIR) { $env:TG_SESSION_DIR } else { Join-Path $env:USERPROFILE '.mcp-telegram-claude' }
$env:TELEGRAM_SESSION_PATH = Join-Path $sessDir 'session'
& node (Join-Path $work 'node_modules\@overpod\mcp-telegram\dist\cli.js') @args
exit $LASTEXITCODE
```
Yozgach tekshir: `node --check phone-login.mjs` xatosiz; ikkala `.ps1` PowerShell parser'dan xatosiz o'tadi. Xato bo'lsa — fayl buzilgan (0-bo'lim).

### C3. API ID va API HASH
- Faqat `.env` da `TELEGRAM_API_ID` va `TELEGRAM_API_HASH` **kalit nomlari** borligini tekshir (qiymatlarni o'qima).
- Oldingi sozlamada (masalan boshqa Telegram serveri papkasida `.env`) bo'lsa — «Oldingi kalitlardan foydalanaymi?» deb so'ra; «ha» bo'lsa ikkala qatorni qiymatini ko'rsatmasdan ko'chir.
- Hech qayerda yo'q bo'lsa: egaga `https://my.telegram.org/apps` havolasini ber: «Raqamingiz bilan kiring (kod Telegram ilovasiga keladi), ilova yarating: App title — Claude, Short name — claude, Platform — Desktop. Sahifani ochiq qoldiring.» Kirishning oq oynasi `api_id` va `api_hash` ni so'raydi — egasi o'zi ko'chirib yozadi. Sen sahifadan ko'chirma.

### C4. Kirish (egasining ishi)
1. Raqamni so'ra va qayta o'qib tasdiqla.
2. Egaga avval ayt: «Hozir ekranda oq oyna chiqadi. Telefoningizda Telegram'ni oching — "Telegram" nomli chatga 5 xonali kod keladi. Shu kodni oq oynaga yozib, "Kirish"ni bosing. Parol so'rasa — parolni yozing. Kodni chatga yozmang.»
3. Fonda ishga tushir (PowerShell, `run_in_background`):
   `node --no-warnings %USERPROFILE%\workspace\telegram\phone-login.mjs --phone <raqam>`
4. Tugashini kut va faqat natija qatorini o'qi:
   - `Ulandi: …` → C5.
   - «Kod noto'g'ri / muddati o'tdi / oyna yopildi» → oddiy so'z bilan ayt, «Qayta urinaymi?» deb so'ra.
   - «vaqtincha chekladi» → ko'rsatilgan vaqtni kut, qayta urinma.
   - Oq oyna ko'rinmasa: «Pastki paneldagi PowerShell belgisini bosing.»

### C5. Claude'ga qo'shish
```powershell
claude mcp add -s user telegram-claude -- powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\workspace\telegram\run-telegram-mcp.ps1"
```
CLI yo'q bo'lsa: `.claude.json` ni zaxiralab, faqat `mcpServers["telegram-claude"]` ni qo'sh (`type: stdio`, `command: "powershell"`, `args: ["-NoProfile","-ExecutionPolicy","Bypass","-File","<to'liq yo'l>"]`). Qolganiga TEGMA.
Sinov: serverni ishga tushirib `initialize` → `tools/list` → `telegram-status` chaqir, «Connected as …» chiqishi kerak. Keyin jarayonni to'xtat. Bitta sessiyani bir vaqtda faqat BITTA Claude oynasi ishlatsin.

---

## D. YAKUNIY SINOV
- Egaga: «Claude'ni bir marta yopib qayta oching — WhatsApp va Telegram shundan keyin to'liq ishlaydi.» Ungacha WhatsApp'ni REST API orqali ishlat.
- Har ulangan narsa uchun alohida so'ra:
  - «WhatsApp'da o'zingizga sinov xabari yuboraymi?» → «ha» bo'lsa `POST /api/send {"recipient":"<raqam>","message":"Sinov: Claude WhatsApp ulanishi ishlayapti ✅"}` (UTF-8).
  - «Telegram'da "Saqlangan xabarlar"ga sinov xabari yuboraymi?» → «ha» bo'lsa `me` ga yubor.

---

## E. ISHLATISH (ulangandan keyin)

### Instagram / TikTok / YouTube (vidIQ)
- **Tayyor video:** «Qaysi videoni joylaymiz?» → kompyuterda bo'lsa `vidiq_video_upload(localFile=…)` (qaytgan buyruqni o'zing ishga tushir, keyin `uploadId` bilan qayta chaqir); havola bo'lsa `url=…`; egasi o'zi tanlasin desa `vidiq_file_upload`. `uploadId`ni eslab qol.
- **Video yasash** (faqat egasi so'rasa): kredit sarflaydi — avval narxini ayt va «ha» ol.
- **Izoh:** 1–2 qator + 3–8 heshteg, egasining tilida.
- **TikTok:** kim ko'radi, izohlar ochiqmi, musiqa shartiga roziligi, AI bilan yasalganmi — bularni BIR xabarda egasidan so'ra, o'zing tanlama.
- **YouTube:** sarlavha va kim ko'radi (public/unlisted/private) — egasi tanlaydi.
- **Qoralama:** `vidiq_social_post_draft_create` → egaga video, izoh, sozlamalar, vaqtni ko'rsat → «Joylaymi?». Xato bo'lsa `vidiq_social_post_draft_update` (yangi qoralama yaratma).
- **Joylash:** faqat «ha»dan keyin `vidiq_social_post_publish(postId, revision)` → 10 soniyadan keyin `vidiq_social_post_status` → havolani ber. Bir postni ikki marta joylama.
- **Reja** («har kuni bittadan»): har biriga `publishAt` (mintaqa bilan), ro'yxatni bir marta ko'rsat, bitta umumiy «ha».

### WhatsApp
- **O'qish:** `list_chats` / `list_messages` yoki `store\messages.db` (faqat o'qish) → qisqa xulosa: kim yozdi, nima so'radi.
- **Yozish:** matn + kimga → «Yuboraymi?» → `POST /api/send`.
- **Status:** matn yoki egasi bergan rasm → «Qo'yaymi?» → `recipient: "status@broadcast"` (rasm bo'lsa `media_path`).
- **Ovozli xabar:** `POST /api/download` bilan yuklab, kerak bo'lsa matnga o'gir.

### Telegram
- **O'qish:** suhbatlar va o'qilmagan xabarlar → qisqa xulosa.
- **Yozish / rasm / video** (2 GB gacha): nima, kimga, qanday matn → «Yuboraymi?».
- **Istoriya** (`telegram-send-story`): fayl, matn, kim ko'radi (hamma / kontaktlar / yaqin do'stlar) → «Joylaymi?». Kim ko'rishini aytmasa — «faqat kontaktlar» tanla va buni ayt.
- **Kanal / guruhga post:** faqat egasi aniq aytsa va matnni ko'rib «ha» desa.

### Ko'p odamga yozish (WhatsApp va Telegram)
- Ro'yxatni bir marta ko'rsat, bitta umumiy «ha» ol, xabarlar orasida 5–8 soniya pauza qil.
- Ogohlantir: ko'p odamga birdaniga yozish akkauntni bloklashi yoki cheklashi mumkin.

---

## F. XAVFSIZLIK (oxirida egaga qisqa ayt)
- `whatsapp-bridge\store\` va `.mcp-telegram-claude\session` — akkauntlarga to'liq kirish kalitlari. Hech kimga bermang.
- 8080 portni internetga ochma. `store\`, `.env`, sessiya fayllarini git'ga qo'shma.
- WhatsApp'ni uzish: telefonda Bog'langan qurilmalar → «Chrome (Windows)» → chiqish.
- Telegram'ni uzish: Telegram → Sozlamalar → Qurilmalar → shu sessiyani tugatish.
- vidIQ akkauntlari: vidIQ sahifasidagi «Настройки канала».

## G. YAKUNIY HISOBOT
Egaga bitta jadval: har bir xizmat — ulandimi, qaysi akkaunt (ism, @username, raqam), sinov xabari ketdimi. Keyin bir qatorda: «Endi menga "WhatsApp'da kim yozdi?", "Telegram'ga istoriya qo'y", "shu videoni TikTok'ga joyla" deb ayta olasiz.»
