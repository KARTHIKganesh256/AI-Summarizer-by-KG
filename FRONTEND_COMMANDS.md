# Frontend Commands - Quick Start Guide

## 🚀 Quick Start Options

### Option 1: Python HTTP Server (Recommended)

**Windows (PowerShell/CMD):**
```bash
python -m http.server 8080
```

**Mac/Linux:**
```bash
python3 -m http.server 8080
```

Then open: **http://localhost:8080**

---

### Option 2: Node.js HTTP Server

**Install http-server globally (one-time):**
```bash
npm install -g http-server
```

**Run the server:**
```bash
http-server -p 8080
```

Then open: **http://localhost:8080**

---

### Option 3: Using npx (No Installation)

```bash
npx http-server -p 8080
```

Then open: **http://localhost:8080**

---

### Option 4: VS Code Live Server

1. Install "Live Server" extension in VS Code
2. Right-click on `index.html`
3. Select "Open with Live Server"

---

### Option 5: Simple File Opening

**Just double-click `index.html`** - Works for basic viewing, but some features may be limited due to CORS restrictions.

---

## 📝 Quick Commands Reference

### Windows (Batch File)
```bash
start-frontend.bat
```

### Mac/Linux (Shell Script)
```bash
chmod +x start-frontend.sh
./start-frontend.sh
```

### Python (Any OS)
```bash
# Python 3
python -m http.server 8080

# Or specify Python 3 explicitly
python3 -m http.server 8080
```

### Node.js
```bash
# Using npx (no install needed)
npx http-server -p 8080

# Or if installed globally
http-server -p 8080
```

### PHP (if installed)
```bash
php -S localhost:8080
```

---

## 🌐 Access the Website

Once the server is running, open your browser and visit:

- **http://localhost:8080** - Main website
- **http://localhost:8080/index.html** - Landing page
- **http://localhost:8080/summarizer.html** - Summarizer tool

---

## ⚠️ Important Notes

1. **Keep the terminal open** - The server runs while the terminal is active
2. **Press Ctrl+C** to stop the server
3. **Port 8080** - If port 8080 is busy, use a different port (e.g., 3000, 5000)
4. **No backend needed** - Frontend works in demo mode without the API

---

## 🔧 Troubleshooting

### Port Already in Use
```bash
# Use a different port
python -m http.server 3000
```

### Python Not Found
- Install Python from python.org
- Or use Node.js option instead

### CORS Issues
- Always use a local server (not file://)
- The provided commands start a proper HTTP server

---

## 📱 Testing on Mobile

1. Find your computer's IP address:
   - Windows: `ipconfig` (look for IPv4)
   - Mac/Linux: `ifconfig` or `ip addr`

2. Start server with your IP:
   ```bash
   python -m http.server 8080 --bind 0.0.0.0
   ```

3. On mobile, visit: `http://YOUR_IP:8080`

---

**That's it! Your website should now be running locally.** 🎉

