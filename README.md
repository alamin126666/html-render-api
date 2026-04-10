# 🚀 HTML Render API — Railway Deploy Guide
**Developer: @FAHIM_TRADER1**

---

## 📁 Files

| File | কাজ |
|---|---|
| `server.py` | Main Flask API |
| `requirements.txt` | Python packages |
| `Dockerfile` | Railway Docker config |
| `Procfile` | Alternative start command |
| `railway.json` | Railway settings |
| `tpy_commands.py` | Telebot Creator TPY code |

---

## 🌐 Step 1: GitHub Repository

1. [github.com](https://github.com) → New Repository
2. Name: `html-render-api`
3. Public রাখো
4. Create Repository
5. সব files upload করো (server.py, requirements.txt, Dockerfile, Procfile, railway.json)
6. Commit changes

---

## 🚂 Step 2: Railway Deploy

1. [railway.app](https://railway.app) → Login with GitHub
2. New Project → Deploy from GitHub repo
3. `html-render-api` select করো
4. Deploy Now click করো
5. Settings → Networking → Generate Domain
6. URL copy করো:
   ```
   https://html-render-api-xxxx.railway.app
   ```

---

## ⏰ Step 3: UptimeRobot (24/7)

1. [uptimerobot.com](https://uptimerobot.com) → Free account
2. Add New Monitor:
   - Type: HTTP(s)
   - Name: HTML Render API
   - URL: তোমার Railway URL
   - Interval: 5 minutes
3. Save ✅

---

## 🤖 Step 4: Telebot Creator

`tpy_commands.py` file খোলো।
এই line এ তোমার Railway URL বসাও:

```python
API_URL = "https://YOUR-APP.railway.app/render"
```

তারপর ৩টা command বানাও:
- `start` → /start command code
- `check` → check command code  
- `document` → document command code

---

## ✅ Done! Bot Ready!

```
User sends .html file
      ↓
Telebot Creator
      ↓
Railway API (Playwright render)
      ↓
Decrypted HTML file back to user
```
