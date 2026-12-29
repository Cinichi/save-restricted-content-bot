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
  <a href="#-deployment"><img src="https://img.shields.io/badge/Deployment-Setup-green?style=for-the-badge"></a>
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

# 🛠 Deployment

## ✅ Prerequisites

- Python **3.10+** (configured for **3.12.9** in `runtime.txt`)
- MongoDB Database
- Telegram API ID & Hash
- Bot Token

---

## ⚙️ Environment Variables

<details>
<summary><b>Click to Expand</b></summary>

| Variable        | Description                                            |
| --------------- | ------------------------------------------------------ |
| `BOT_TOKEN`     | Telegram Bot Token from BotFather                      |
| `API_ID`        | Telegram API ID                                        |
| `API_HASH`      | Telegram API Hash                                      |
| `ADMINS`        | Comma-separated Admin User IDs                         |
| `DB_URI`        | MongoDB Connection String                              |
| `DB_NAME`       | Database Name (default: `SaveRestricted2`)             |
| `LOG_CHANNEL`   | Channel ID for logging users, scans, and startup info  |
| `ERROR_MESSAGE` | Send error messages to users (default: `True`)         |
| `SUBSCRIPTION`  | Optional image URL for premium/subscription prompts    |
| `UPI_ID`        | Optional UPI ID displayed on payment screens           |
| `QR_CODE`       | Optional payment QR image URL                          |
| `PORT`          | HTTP port for the keep-alive server (default: `8080`)  |

</details>

---

## 💻 Local Setup

<details open>
<summary><b>Installation Steps</b></summary>

### Clone the repository

```bash
git clone https://github.com/Cinichi/save-restricted-content-bot.git
cd save-restricted-content-bot
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the bot

```bash
python bot.py
```

</details>

---

## 🐳 Docker

```bash
docker build -t save-restricted-bot .
docker run -d --env-file .env save-restricted-bot
```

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
