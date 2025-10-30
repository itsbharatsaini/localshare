# 🌐 LocalShare

### ⚡ Simple local file sharing server — access and share files instantly across your Wi-Fi or LAN.

**LocalShare** is a lightweight, dependency-free Python server that lets you share files and folders from your computer to any device on the same network.  
It features a **beautiful responsive UI**, **image thumbnails**, and even integrates into your **Windows right-click menu** for one-click file sharing.

---

## 📸 Preview

*(You can add a screenshot here later)*  

📁 Modern grid view with thumbnails and folder icons.  
🌐 Accessible on any device connected to your Wi-Fi network.

---

## 🚀 Features

- 📂 **Share any folder instantly** — one command, no setup.  
- 📱 **Access from any device** — phone, tablet, or another PC on your Wi-Fi/LAN.  
- 🖼️ **Responsive UI with image thumbnails** for `.png`, `.jpg`, `.jpeg`, `.gif`, `.bmp`, `.webp`, `.svg`.  
- ⚡ **No dependencies** — pure Python (`http.server` based).  
- 🔒 **Local-only** — no files leave your network.  
- 🧩 **Optional Windows right-click integration** (“Open with LocalShare”).  

---

## 📁 Project Structure

```
localshare/
├── localshare.py              # Main Python server script
├── README.md                  # Documentation
├── setup-rightclick.reg       # Adds "Open with LocalShare" option (Windows)
├── remove-rightclick.reg      # Removes context menu entry
├── .gitignore                 # Ignore cache and editor files
└── LICENSE                    # MIT License
```

---

## ⚙️ Installation & Usage

### 🧩 Prerequisites
- **Python 3.7+** installed  
- (Windows only) Make sure `python` is in your PATH  

---

### ▶️ 1. Clone this repository
```bash
git clone https://github.com/<your-username>/localshare.git
cd localshare
```

---

### ▶️ 2. Start the server

Serve the **current directory**:
```bash
python localshare.py
```

Serve a **specific folder**:
```bash
python localshare.py --dir "C:\Users\Bharat\Downloads"
```

Change the **port** (default: 8080):
```bash
python localshare.py --port 8080
```

Restrict access to **localhost only** (not shared on Wi-Fi):
```bash
python localshare.py --host 127.0.0.1
```

---

### 🌍 3. Access from browser
Once started, the terminal will display URLs like:

```
Serving directory: C:\Users\Bharat\Downloads
Accessible at:
  • Local: http://127.0.0.1:8080/
  • On your network: http://192.168.0.101:8080/
```

Open the LAN URL (`192.168.x.x`) from **any device** on the same Wi-Fi to browse and download files.

---

## 🪟 Windows Right-Click Integration

Add **“Open with LocalShare”** to your folder context menu.

### 📦 Setup

1. Edit `setup-rightclick.reg` and replace:
   ```
   C:\Path\To\localshare.py
   ```
   with the **absolute path** to your script (double backslashes required).

2. Double-click `setup-rightclick.reg` → click **Yes** to confirm.

Now, right-click any folder → **Open with LocalShare** → your server starts instantly for that folder.

### 🧹 Remove the menu option
Double-click `remove-rightclick.reg` to remove the context menu entry.

---

## 🔧 Command-Line Options

| Option | Description | Default |
|:-------|:-------------|:--------|
| `--dir`, `-d` | Directory to serve | `.` (current folder) |
| `--port`, `-p` | Port number | `8080` |
| `--host` | Host binding (`127.0.0.1` for local only, blank for all interfaces) | `""` |

---

## 🔒 Security Notes

- LocalShare is designed for **local networks only**.  
- Do **not expose it publicly** on the Internet.  
- For secure remote sharing, use an SSH tunnel or VPN.  

---

## 🧰 Developer Notes

- Built using Python’s built-in `ThreadingHTTPServer` and `SimpleHTTPRequestHandler`.  
- Auto-generates a **responsive HTML** grid for directory listings.  
- Shows **image thumbnails** for supported formats.  
- Easy to extend (add uploads, authentication, or logging if needed).

---

## 🧩 Example Output

When started:

```
Serving directory: C:\Users\Bharat\Downloads
Accessible at:
  • Local: http://127.0.0.1:8080/
  • On your network: http://192.168.0.104:8080/
Press Ctrl+C to stop.
```

---

## 🪪 License

**MIT License © 2025 Bharat**

See the [LICENSE](LICENSE) file for details.

---

## 🏷️ GitHub Topics

python, local-server, file-sharing, wifi, lan, thumbnail, http-server, python3, local-network

---

## ❤️ Credits

Created by **Bharat Saini**  
🚀 *DevOps Engineer | Automation Enthusiast | Builder of useful developer tools*
