# 1-QADAM — GitHub (akkaunt + Claude'ga ulash)

Sen Claude Code'san. Vazifa: egasining GitHub akkauntini Claude'ga ula. Akkaunt yo'q bo'lsa — ochishga yordam ber.
Egasi texnikani bilmaydi. Gapir o'zbekcha, qisqa, 5 yoshli bolaga tushuntirgandek.

## Egasi nima qiladi (faqat shu)
- Pochtani tanlaydi, parol yozadi, pochtaga kelgan kodni yozadi — **o'zi, o'z brauzerida**.
- «Robot emasman» tekshiruvini o'zi o'tadi.
- «Authorize / Ruxsat berish»ni bosadi.

## Qoidalar
- Parol, pochta kodi, token — chatda SO'RAMA, O'QIMA, YOZMA. Egasi chatga yozsa: «Buni faqat sahifaga yozing, menga emas» de.
- Admin huquqi kerak emas. Hammasi `%USERPROFILE%\workspace\tools` ichiga.
- Sahifalarni egasining **o'z brauzerida** och: `Start-Process "<havola>"`.

## G1. `gh` dasturi
- `gh --version` ishlasa — o'tkazib yubor.
- Yo'q bo'lsa: `https://api.github.com/repos/cli/cli/releases/latest` dan `gh_*_windows_amd64.zip` va `gh_*_checksums.txt` ni yukla, sha256 ni solishtir, .NET ZipFile bilan `tools\gh\` ga och:
  ```powershell
  Add-Type -AssemblyName System.IO.Compression.FileSystem
  [System.IO.Compression.ZipFile]::ExtractToDirectory($zip, "$env:USERPROFILE\workspace\tools\gh")
  ```
  `gh.exe` ni doim to'liq yo'li bilan chaqir. Foydalanuvchi PATH'iga ham qo'sh (adminsiz):
  ```powershell
  $bin = "$env:USERPROFILE\workspace\tools\gh\bin"
  $p = [Environment]::GetEnvironmentVariable('PATH','User')
  if ($p -notlike "*$bin*") { [Environment]::SetEnvironmentVariable('PATH', "$p;$bin", 'User') }
  $env:PATH = "$bin;$env:PATH"
  ```
- `git --version` ishlamasa: `https://api.github.com/repos/git-for-windows/git/releases/latest` dan `MinGit-*-64-bit.zip` ni yukla (sha256 reliz tavsifida), `tools\git\` ga och, `tools\git\cmd` ni xuddi shunday PATH'ga qo'sh.

## G2. Ulanganmi?
`gh auth status` → «Logged in to github.com account …» chiqsa: egaga «GitHub'da **@nom** bilan ulangansiz. Shu akkauntmi?» deb so'ra. «Ha» → G5 ga o't.

## G3. Akkaunt yo'q bo'lsa
Egadan so'ra: «GitHub akkauntingiz bormi?»
- **Yo'q** → `Start-Process "https://github.com/signup"`. Egaga ayt:
  «Ochilgan sahifada: 1) pochtangizni yozing, 2) o'zingiz parol o'ylab yozing, 3) nom tanlang (lotin harflari), 4) "robot emasman"ni o'ting, 5) pochtangizga kelgan kodni yozing. Tugagach "bo'ldi" deng.»
- **Bor** → G4 ga o't.

## G4. Claude'ga ulash
1. Egaga avval ayt: «Hozir brauzeringizda GitHub sahifasi ochiladi. Men chatga 8 belgili kod yozaman — uni sahifaga yozib, "Authorize"ni bosing.»
2. Fonda ishga tushir (PowerShell, `run_in_background`):
   ```powershell
   "" | gh auth login --hostname github.com --git-protocol https --web --scopes "repo,read:org,workflow"
   ```
3. Chiqishdan `one-time code: XXXX-XXXX` qatorini top va **faqat shu kodni** egaga ko'rsat (u maxfiy emas, sahifaga yozish uchun). Sahifa o'zi ochilmasa: `Start-Process "https://github.com/login/device"`.
4. Tugashini kut. `gh auth status` → ulanganini tekshir.
5. `gh auth setup-git` (git push parolsiz ishlashi uchun).

## G5. Git imzosi (egasining shaxsiy pochtasi ko'rinmasin)
```powershell
$login = gh api user --jq .login
$id    = gh api user --jq .id
git config --global user.name  $login
git config --global user.email "$id+$login@users.noreply.github.com"
```

## G6. Natija
Egaga bir qatorda: «✅ GitHub ulandi: @nom». Keyingi qadamga o't.
