# APK Scanner

A simple desktop GUI to scan `.apk` files for viruses/malware using [ClamAV](https://www.clamav.net/), with live scan output, a progress indicator, and a dark mode toggle.

![Python](https://img.shields.io/badge/python-3.x-blue) ![Platform](https://img.shields.io/badge/platform-Windows-lightgrey)

## Features

- 📂 Pick any `.apk` file via a native file picker
- 🔍 Scans it using ClamAV's `clamscan` engine
- 📜 Streams scan output live, line by line, as it happens
- ⏳ Animated progress bar while scanning
- 🌙 Light / Dark mode toggle
- ✅ / ⚠️ Clear clean-or-infected verdict when done

## Requirements

- **Python 3** (comes with `tkinter` built in — no extra packages needed)
- **[ClamAV for Windows](https://www.clamav.net/downloads)** — download the `x64` `.msi` installer matching your system

## Setup

1. Install ClamAV using the official Windows installer (default install path: `C:\Program Files\ClamAV`).
2. Update the virus definitions (one-time, and periodically after):
   ```
   "C:\Program Files\ClamAV\freshclam.exe"
   ```
   > First run may show a config error — if so, create a minimal config first:
   > ```
   > echo DatabaseMirror database.clamav.net > "C:\Program Files\ClamAV\freshclam.conf"
   > ```
3. If you installed ClamAV somewhere other than the default path, update `CLAMSCAN_PATH` at the top of `apk_scanner.py`.

## Usage

```
python apk_scanner.py
```

Click **Choose APK to Scan**, select a `.apk` file, and watch the results stream in. The status label will show **✅ Clean** or **⚠️ Malware detected!** once the scan finishes.

## How it works

- Uses `subprocess.Popen` to run ClamAV's `clamscan -v` and stream its output in real time.
- Runs the scan on a background `threading.Thread` so the GUI never freezes.
- Parses ClamAV's summary output to determine the final verdict.

## Limitations

- ClamAV is signature-based — it reliably catches known malware but may miss novel or heavily obfuscated threats.
- For a second opinion, you can manually upload the same file to [VirusTotal](https://www.virustotal.com) (free), which checks against 70+ antivirus engines.
- Currently built and tested for Windows only.

## License

PERSONAL USAGE ONLY
