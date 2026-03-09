# Run Animake Studios Website Locally

## ⚠️ IMPORTANT: You MUST use a web server!

**DO NOT** double-click `index.html` to open it directly - this won't work properly due to browser security restrictions.

---

## 🚀 EASIEST WAY: Double-click `run.bat`

Just **double-click the `run.bat` file** in this folder. It will:
1. Start the server automatically
2. Open your browser at http://localhost:3000

**To stop:** Close the terminal window or press `Ctrl+C`

---

## Option 1: Python (Manual)

1. Open **PowerShell** or **Command Prompt**
2. Navigate to this folder:
   ```powershell
   cd "C:\Users\saura\OneDrive\Desktop\animakestudios\animakestudios"
   ```
3. Run:
   ```bash
   python -m http.server 3000
   ```
4. Open browser: **http://localhost:3000**
5. Stop with **Ctrl+C**

**If Python not found:** Install Python from python.org or use Option 2

---

## Option 2: Node.js

If you have Node.js installed:

```bash
cd "C:\Users\saura\OneDrive\Desktop\animakestudios\animakestudios"
npx serve -l 3000
```

Then open: **http://localhost:3000**

---

## Option 3: VS Code Live Server

If you use VS Code:
1. Install "Live Server" extension
2. Right-click `index.html` → "Open with Live Server"

---

## Troubleshooting

**"Python not found" or "python: command not found"**
- Install Python from python.org
- Or use `py -m http.server 3000` instead of `python`
- Or use Option 2 (Node.js)

**"Port 3000 already in use"**
- Use a different port: `python -m http.server 8080`
- Then open: http://localhost:8080

**Page loads but looks broken**
- Check browser console (F12) for errors
- Make sure all files are in the correct folders
- Images folder exists (even if empty)

**Still not working?**
- Make sure you're in the `animakestudios` folder (the one with `index.html`)
- Try opening `test.html` first to verify server works
