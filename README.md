# 🚀 Save Restricted Content Bot (Advanced)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12+-blue?logo=python&style=for-the-badge">
  <img src="https://img.shields.io/badge/Library-Pyrofork-yellow?logo=telegram&style=for-the-badge">
  <img src="https://img.shields.io/badge/Database-MongoDB-green?logo=mongodb&style=for-the-badge">
  <img src="https://img.shields.io/badge/Status-Stable-success?style=for-the-badge">
</p>

<p align="center">
<b>A cleaner and improved version of the Save Restricted Content Bot with queue management, dump chat routing, hashtag stats, and smoother batch processing.</b>
</p>

<p align="center">
  <a href="https://github.com/abhinai2244/SAVE-RESTRICT-BOT">
    <img src="https://img.shields.io/badge/View-Original%20Repository-black?style=for-the-badge&logo=github">
  </a>
</p>

---

## 🔗 Quick Links

<p align="center">
  <a href="#-features"><img src="https://img.shields.io/badge/Features-View-blue?style=for-the-badge"></a>
  <a href="#-deployment-tutorial"><img src="https://img.shields.io/badge/Deployment-Tutorial-green?style=for-the-badge"></a>
  <a href="#-commands"><img src="https://img.shields.io/badge/Commands-List-orange?style=for-the-badge"></a>
  <a href="#-support"><img src="https://img.shields.io/badge/Support-Telegram-blue?style=for-the-badge&logo=telegram"></a>
</p>

---

# 🚀 Features

<details open>
<summary><b>📦 Core Features</b></summary>

- **Save Restricted Content** — Download text, photos, videos, audio, documents, and media albums from public or private/restricted channels.
- **Batch & Queue System** — Bulk download message ranges (`t.me/channel/100-150`, including reversed ranges), reuse one session per batch, and manage links with `/queue`, `/dequeue`, `/cancel`, and `/cancelall`.
- **Reliable Cancellation** — `/cancel` cleanly aborts active downloads, uploads, albums, FloodWait pauses, hashtag scans, and login flows; `/cancelall` (`/clearqueue`) stops the active task and clears the queue.
- **User Login** — Login securely with `/login` for private/restricted channel access.
- **FloodWait Auto-Retry** — Automatically pauses and retries on Telegram rate limits.

### ⚙️ Customization & Utilities

- **Dump Chat Routing** — Auto-forward saved files to a target channel/group (`/setchat` / `/setchat clear`).
- **Custom Captions & Thumbnails** — Supports `{filename}` and `{size}` placeholders (`/set_caption`, `/set_thumb`).
- **Word Filters** — Auto-delete and replace words across captions, text messages, and filenames (`/set_del_word`, `/set_repl_word`).
- **Hashtag Stats** — Scan a chat/dump channel and post or refresh `#tag` counts (`/tagstats`, `/tagstats_refresh`).

### 💎 Premium System

- Enforced free tier limits (10 saves/24h per item, 2GB max file size) and timed or permanent premium plans with automatic expiry checks
- Admin-controlled premium access (`/add_premium`, `/remove_premium`)

### 👑 Admin Tools

- Broadcast messages with delivery stats & FloodWait protection (`/broadcast`)
- Enforced Ban / Unban users (`/ban`, `/unban`)
- Export user list (`/users`), force-set dump chats (`/set_dump`), and reboot with restart confirmation (`/reboot`)

### 🧠 Persistent Storage

- MongoDB-based user data, sessions, and settings

### ☁️ Keep Alive

- Built-in Flask health check server (`/` on `PORT`, default `8080`) for Render / Heroku deployments

</details>

---

# 🛠 Deployment Tutorial

## 1. Prerequisites & Credentials

Before deploying, gather the following:

1. **Python 3.10+** (configured for **3.12.9** in `runtime.txt`) or **Docker**
2. **Telegram `API_ID` & `API_HASH`** — Sign in at [my.telegram.org](https://my.telegram.org) → **API development tools** → create an app.
3. **Telegram `BOT_TOKEN`** — Message [@BotFather](https://t.me/BotFather) → `/newbot` → copy the token.
4. **MongoDB `DB_URI`** — Create a free cluster on [MongoDB Atlas](https://www.mongodb.com/atlas), add a database user, allow network access (`0.0.0.0/0` for cloud hosts), and copy the connection string (`mongodb+srv://...`).
5. **`ADMINS` User ID** — Message [@userinfobot](https://t.me/userinfobot) (or similar) to get your numeric Telegram user ID.
6. **`LOG_CHANNEL` ID** — Create a private channel, add your bot as an **Administrator**, and get its `-100...` ID (forward a channel message to `@userinfobot` or `@JsonDumpBot`).

---

## 2. Environment Variables

<details open>
<summary><b>Required & Optional Variables</b></summary>

| Variable        | Required | Default           | Description                                                    |
| --------------- | -------- | ----------------- | -------------------------------------------------------------- |
| `BOT_TOKEN`     | Yes      | —                 | Telegram Bot Token from `@BotFather`                           |
| `API_ID`        | Yes      | —                 | Telegram API ID from `my.telegram.org`                         |
| `API_HASH`      | Yes      | —                 | Telegram API Hash from `my.telegram.org`                       |
| `DB_URI`        | Yes      | —                 | MongoDB connection string                                      |
| `ADMINS`        | Yes      | —                 | Comma-separated numeric admin user IDs (e.g. `123456,789012`)  |
| `LOG_CHANNEL`   | Yes      | `0`               | Private log channel ID (`-100...`) with bot as admin           |
| `DB_NAME`       | No       | `SaveRestricted2` | MongoDB database name                                          |
| `ERROR_MESSAGE` | No       | `True`            | Send error messages to users (`True` / `False`)                |
| `SCAN_ENABLED`        | No       | `True`            | Pre-scan message ranges and upload scan report (`True` / `False`) |
| `DIRECT_PRIVATE_COPY` | No       | `True`            | Fast-copy from unprotected private channels (`noforwards: false`) into dump chat (`True` / `False`) |
| `SUBSCRIPTION`        | No       | Default image URL | Image URL shown on limit/premium screens                       |
| `UPI_ID`              | No       | —                 | UPI ID displayed on payment screens                            |
| `QR_CODE`             | No       | Default image URL | QR code image URL displayed on payment screens                 |
| `PORT`                | No       | `8080`            | HTTP port for `keep_alive.py` health endpoint (`/`)            |

</details>

Create a `.env` file in the project root (for local/Docker runs):

```env
BOT_TOKEN=123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11
API_ID=12345678
API_HASH=0123456789abcdef0123456789abcdef
ADMINS=123456789
DB_URI=mongodb+srv://user:password@cluster.mongodb.net/?retryWrites=true&w=majority
DB_NAME=SaveRestricted2
LOG_CHANNEL=-1001234567890
ERROR_MESSAGE=True
SCAN_ENABLED=True
DIRECT_PRIVATE_COPY=True
PORT=8080
```

---

## 3. Local or VPS Setup

<details open>
<summary><b>Step-by-Step Installation</b></summary>

### 1) Clone the repository

```bash
git clone https://github.com/Cinichi/save-restricted-content-bot.git
cd save-restricted-content-bot
```

### 2) Create a virtual environment & install dependencies

```bash
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt python-dotenv
```

> **Note:** `config.py` imports `python-dotenv`, so include `python-dotenv` alongside `requirements.txt`.

### 3) Configure `.env` and start the bot

```bash
python3 bot.py
```

### 4) Keep running in background on a Linux VPS (optional)

Using `tmux`:

```bash
tmux new -s savebot
source venv/bin/activate && python3 bot.py
# Press Ctrl+B then D to detach; reattach later with: tmux attach -t savebot
```

</details>

---

## 4. Docker Deployment

1. Make sure `.env` is configured in the repository root.
2. Build and run the container:

```bash
docker build -t save-restricted-bot .
docker run -d \
  --name save-restricted-bot \
  --restart unless-stopped \
  -p 8080:8080 \
  --env-file .env \
  save-restricted-bot
```

3. View live logs:

```bash
docker logs -f save-restricted-bot
```

---

## 5. Cloud PaaS (Render / Heroku / Railway / Koyeb)

- **Render (Web Service):**
  1. Connect your GitHub repository (`Cinichi/save-restricted-content-bot`).
  2. Set **Environment** to `Python 3` (uses `runtime.txt`) or `Docker` (uses `Dockerfile`).
  3. Set **Build Command** to `pip install -r requirements.txt python-dotenv` and **Start Command** to `python3 bot.py`.
  4. Add all required **Environment Variables** from Section 2.
  5. `keep_alive.py` automatically serves `200 OK` on `/` using `PORT` (default `8080`), which satisfies health checks and works with UptimeRobot.
- **Heroku / Worker Dynos:**
  - `Procfile` defines `worker: python3 bot.py`. Scale the `worker` dyno to `1` after adding your Config Vars.

---

## 6. Post-Deploy Verification

1. Check your `LOG_CHANNEL` for the `🤖 Bot Successfully Started` message.
2. Open your bot in Telegram and send `/start`.
3. As an admin, send `/cmd` to sync the Telegram command menu.
4. To save from private/restricted channels, run `/login` and follow the phone/OTP prompt.

---

# 📝 Commands

## 👤 User Commands

<details>
<summary><b>Click to Expand</b></summary>

| Command               | Action                              |
| --------------------- | ----------------------------------- |
| `/start`              | Start the bot                       |
| `/help`               | Get help information                |
| `/settings`           | Open settings menu                  |
| `/commands`           | Quick command list                  |
| `/login`              | Login to your Telegram account      |
| `/logout`             | Logout from your account            |
| `/cancel`                    | Cancel current batch, scan, or login     |
| `/cancelall` / `/clearqueue` | Cancel active task and clear the queue   |
| `/queue`              | View your queued links              |
| `/dequeue <number>`   | Remove a link from the queue        |
| `/tagstats`           | Post hashtag stats to dump chat     |
| `/tagstats_refresh`   | Refresh existing hashtag stats      |
| `/myplan`             | Check your current plan & quota     |
| `/premium` / `/plan`  | View premium plans & payment info   |

### ⚙️ Customization

- `/setchat <chat_id>` / `/setchat clear` — Set or clear dump chat
- `/set_caption <text>` / `/see_caption` / `/del_caption` — Manage custom captions
- `/set_thumb` / `/view_thumb` / `/del_thumb` / `/thumb_mode` — Manage custom thumbnails
- `/set_del_word` / `/rem_del_word` — Manage auto-delete word list
- `/set_repl_word` / `/rem_repl_word` — Manage word replacements

</details>

---

## 👑 Admin Commands

<details>
<summary><b>Click to Expand</b></summary>

- `/broadcast` — Reply to a message to broadcast to all users
- `/ban <user_id>` / `/unban <user_id>` — Ban or unban a user
- `/add_premium <user_id> <days>` / `/remove_premium <user_id>` — Manage premium access (`0` days = permanent)
- `/users` — Show user count and export JSON list
- `/set_dump <user_id> <chat_id>` — Force-set a user's dump chat
- `/dblink` — Display configured MongoDB URI
- `/cmd` — Refresh Telegram bot command menu
- `/reboot` — Restart the bot process

</details>

---

# 🤝 Contributors

<p align="center">
  <a href="https://t.me/cantarella_wuwa">
    <img src="https://img.shields.io/badge/Abhi-Telegram-blue?style=for-the-badge&logo=telegram">
  </a>
  &nbsp;
  <a href="https://github.com/LastPerson07/">
    <img src="https://img.shields.io/badge/LastPerson07-GitHub-black?style=for-the-badge&logo=github">
  </a>
</p>

---

# 📞 Support

<p align="center">
  <a href="https://t.me/cantarellabots">
    <img src="https://img.shields.io/badge/cantarella-Official%20Channel-blue?style=for-the-badge&logo=telegram">
  </a>
  <br><br>
  <a href="https://t.me/THEUPDATEDGUYS">
    <img src="https://img.shields.io/badge/Updates-Channel-blue?style=for-the-badge&logo=telegram">
  </a>
</p>

---

<p align="center">
⭐ If this project helped you, consider starring the repository!
</p>
