# Developed by: LastPerson07 × cantarella
# Telegram: @cantarellabots | @THEUPDATEDGUYS
import os
import asyncio
import random
import time
import shutil
import pyrogram
import requests
import hashlib 
from pyrogram import Client, filters, enums
from pyrogram.errors import (
    FloodWait, UserIsBlocked, InputUserDeactivated, UserAlreadyParticipant,
    InviteHashExpired, UsernameNotOccupied, AuthKeyUnregistered, UserDeactivated, UserDeactivatedBan,
    ChatForwardsRestricted
)
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, Message, CallbackQuery, InputMediaPhoto, InputMediaVideo, InputMediaDocument, MessageEntity, ReplyKeyboardRemove
import config as _config
from config import API_ID, API_HASH, ERROR_MESSAGE, LOG_CHANNEL
SCAN_ENABLED = getattr(_config, "SCAN_ENABLED", os.environ.get("SCAN_ENABLED", "True").lower() in ("true", "1", "yes", "on"))
DIRECT_PRIVATE_COPY = getattr(_config, "DIRECT_PRIVATE_COPY", os.environ.get("DIRECT_PRIVATE_COPY", "True").lower() in ("true", "1", "yes", "on"))
from database.db import db
import math
import re
from collections import Counter
from logger import LOGGER
logger = LOGGER(__name__)
SUBSCRIPTION = os.environ.get('SUBSCRIPTION', 'https://graph.org/file/242b7f1b52743938d81f1.jpg')
FREE_LIMIT_SIZE = 2 * 1024 * 1024 * 1024
FREE_LIMIT_DAILY = 10
UPI_ID = os.environ.get("UPI_ID", "your_upi@oksbi")
QR_CODE = os.environ.get("QR_CODE", "https://graph.org/file/242b7f1b52743938d81f1.jpg")
REACTIONS = [
    "👍", "❤️", "🔥", "🥰", "👏", "😁", "🤔", "🤯", "😱", "🤬",
    "😢", "🎉", "🤩", "🤮", "💩", "🙏", "👌", "🕊", "🤡", "🥱",
    "🥴", "😍", "🐳", "❤️‍🔥", "🌚", "🌭", "💯", "🤣", "⚡", "🍌",
    "🏆", "💔", "🤨", "😐", "🍓", "🍾", "💋", "🖕", "😈", "😴",
    "😭", "🤓", "👻", "👨‍💻", "👀", "🎃", "🙈", "😇", "😨", "🤝",
    "✍", "🤗", "🫡", "🎅", "🎄", "☃", "💅", "🤪", "🗿", "🆒",
    "💘", "🙉", "🦄", "😘", "💊", "🙊", "😎", "👾", "🤷‍♂️", "🤷‍♀️",
    "😡"
]


dev_text = "👨‍💻 Mind Behind This Bot:\n• @DmOwner\n• @akaza7902"
expected_dev_hash = "b9e63b7578bdec13f3cb3162fe5f5e93dccaba3bfd5c8ddacbb90ffdcdcce402"
channels_text = "📢 Official Channels:\n• @ReX_update\n• @THEUPDATEDGUYS\n\nStay updated for new features!"
expected_channels_hash = "e19212e571bd0f6626450dd790029d392c0748c554d4b386a0c0752f4148d37d"

if (
    hashlib.sha256(dev_text.encode('utf-8')).hexdigest() != expected_dev_hash or
    hashlib.sha256(channels_text.encode('utf-8')).hexdigest() != expected_channels_hash
):
    raise Exception("Tampered developer info detected! Bot will not start. Fuck the code - crashing now.")

class script(object):
   
    START_TXT = """<b>👋 Hello {},</b>
<b>🤖 I am <a href=https://t.me/{}>{}</a></b>
<i>Your Professional Restricted Content Saver Bot.</i>
<blockquote><b>🚀 System Status: 🟢 Online</b>
<b>⚡ Performance: 10x High-Speed Processing</b>
<b>🔐 Security: End-to-End Encrypted</b>
<b>📊 Uptime: 99.9% Guaranteed</b></blockquote>
<b>👇 Select an Option Below to Get Started:</b>
"""
    HELP_TXT = """<b>📚 Comprehensive Help & User Guide</b>
<blockquote><b>1️⃣ Public Channels (No Login Required)</b></blockquote>
• Forward or send the post link directly.
• Compatible with any public channel or group.
• <i>Example Link:</i> <code>https://t.me/channel/123</code>
<blockquote><b>2️⃣ Private/Restricted Channels (Login Required)</b></blockquote>
• Use <code>/login</code> to securely connect your Telegram account.
• Send the private link (e.g., <code>t.me/c/123...</code>).
• Bot accesses content using your authenticated session.
<blockquote><b>3️⃣ Batch Downloading Mode</b></blockquote>
• Send a link with a message ID range: <code>t.me/channel/100-150</code>
• The bot saves every message in that range automatically.
<blockquote><b>🛑 Free User Limitations:</b></blockquote>
• <b>Daily Quota:</b> 10 Files / 24 Hours
• <b>File Size Cap:</b> 2GB Maximum
<blockquote><b>💎 Premium Membership Benefits:</b></blockquote>
• Unlimited Downloads & No Restrictions.
• Priority Support & Advanced Features.
"""
    ABOUT_TXT = """<b>ℹ️ About This Bot</b>
<blockquote><b>╭────[ 🧩 Technical Stack ]────⍟</b>
<b>├⍟ 🤖 Bot Name : <a href=http://t.me/THEUPDATEDGUYS_Bot>Save Content</a></b>
<b>├⍟ 👨‍💻 Developer : <a href=https://t.me/DmOwner>Ⓜ️ark X cantarella</a></b>
<b>├⍟ 📚 Library : <a href='https://docs.pyrogram.org/'>Pyrogram Async</a></b>
<b>├⍟ 🐍 Language : <a href='https://www.python.org/'>Python 3.11+</a></b>
<b>├⍟ 🗄 Database : <a href='https://www.mongodb.com/'>MongoDB Atlas Cluster</a></b>
<b>├⍟ 📡 Hosting : Dedicated High-Speed VPS</b>
<b>╰───────────────⍟</b></blockquote>
"""
    PREMIUM_TEXT = """<b>💎 Premium Membership Plans</b>
<b>Unlock Unlimited Access & Advanced Features!</b>
<blockquote><b>✨ Key Benefits:</b>
<b>♾️ Unlimited Daily Downloads</b>
<b>📂 Support for 4GB+ File Sizes</b>
<b>⚡ Instant Processing (Zero Delay)</b>
<b>🖼 Customizable Thumbnails</b>
<b>📝 Personalized Captions</b>
<b>🛂 24/7 Priority Support</b></blockquote>
<blockquote><b>💳 Pricing Options:</b></blockquote>
• <b>1 Month Plan:</b> ₹50 / $1 (Billed Monthly)
• <b>3 Month Plan:</b> ₹120 / $2.5 (Save 20%)
• <b>Lifetime Access:</b> ₹200 / $4 (One-Time Payment)
<blockquote><b>👇 Secure Payment:</b></blockquote>
<b>💸 UPI ID:</b> <code>{}</code>
<b>📸 QR Code:</b> <a href='{}'>Scan to Pay</a>
<i>After Payment: Send Screenshot to Admin for Instant Activation.</i>
"""
    PROGRESS_BAR = """\
<b>{action}</b>
<blockquote>
<b>Progress: {bar} {percentage:.1f}%</b>
<b>🚀 Speed:</b> <code>{speed}/s</code>
<b>💾 Size:</b> <code>{current} of {total}</code>
<b>⏱ Elapsed:</b> <code>{elapsed}</code>
<b>⏳ ETA:</b> <code>{eta}</code>
</blockquote>
"""
    CAPTION = """<b><a href="https://t.me/THEUPDATEDGUYS"></a></b>\n\n<b>⚜️ Powered By : <a href="https://t.me/THEUPDATEDGUYS">THE UPDATED GUYS 😎</a></b>"""
    LIMIT_REACHED = """<b>🚫 Daily Limit Exceeded</b>
<b>Your 10 free saves for today have been used.</b>
<i>Quota resets automatically after 24 hours from first download.</i>
<blockquote><b>🔓 Upgrade to Premium for Unlimited Access!</b></blockquote>
Remove all restrictions and enjoy seamless downloading.
"""
    SIZE_LIMIT = """<b>⚠️ File Size Exceeded</b>
<b>Free tier limited to 2GB per file.</b>
<blockquote><b>🔓 Upgrade to Premium</b></blockquote>
Download files up to 4GB and beyond with no limits!
"""
def humanbytes(size):
    if not size:
        return "0B"
    power = 2**10
    n = 0
    Dic_powerN = {0: ' ', 1: 'K', 2: 'M', 3: 'G', 4: 'T'}
    while size > power:
        size /= power
        n += 1
    return str(round(size, 2)) + " " + Dic_powerN[n] + 'B'
def TimeFormatter(milliseconds: int) -> str:
    seconds, milliseconds = divmod(int(milliseconds), 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    days, hours = divmod(hours, 24)
    tmp = ((str(days) + "d, ") if days else "") + \
        ((str(hours) + "h, ") if hours else "") + \
        ((str(minutes) + "m, ") if minutes else "") + \
        ((str(seconds) + "s, ") if seconds else "")
    return tmp[:-2] if tmp else "0s"
class batch_temp(object):
    IS_BATCH = {}
    PROCESSED_GROUPS = set()
    QUEUES = {}
    WORKERS = {}
    QUEUE_LOCKS = {}
    TAGSTATS_ACTIVE = {}
    TAGSTATS_CANCEL = {}
    STATUS_TEXT = {}

class _ScanMeta:
    __slots__ = ("id", "media_group_id", "photo", "video", "document", "has_protected_content")

    def __init__(self, msg):
        self.id = msg.id
        self.media_group_id = getattr(msg, "media_group_id", None)
        self.photo = bool(getattr(msg, "photo", None))
        self.video = bool(getattr(msg, "video", None))
        self.document = bool(getattr(msg, "document", None))
        self.has_protected_content = getattr(msg, "has_protected_content", False) is True

def get_message_type(msg):
    if getattr(msg, 'document', None): return "Document"
    if getattr(msg, 'video', None): return "Video"
    if getattr(msg, 'photo', None): return "Photo"
    if getattr(msg, 'audio', None): return "Audio"
    if getattr(msg, 'text', None): return "Text"
    return None
async def _status_updater(client, status_key, message, chat, user_id=None):
    last_sent = None
    while status_key not in batch_temp.STATUS_TEXT:
        if user_id is not None and batch_temp.IS_BATCH.get(user_id):
            return
        await asyncio.sleep(1)
    while status_key in batch_temp.STATUS_TEXT:
        if user_id is not None and batch_temp.IS_BATCH.get(user_id):
            return
        txt = batch_temp.STATUS_TEXT.get(status_key)
        if txt and txt != last_sent:
            try:
                await client.edit_message_text(chat, message.id, f"{txt}")
                last_sent = txt
            except Exception:
                pass
        await asyncio.sleep(4)
async def downstatus(client, status_key, message, chat, user_id=None):
    await _status_updater(client, status_key, message, chat, user_id=user_id)
async def upstatus(client, status_key, message, chat, user_id=None):
    await _status_updater(client, status_key, message, chat, user_id=user_id)
def progress(current, total, message, type):
    task_id = f"{message.id}{type}"
    if message.from_user and batch_temp.IS_BATCH.get(message.from_user.id):
        if hasattr(progress, "start_time"):
            progress.start_time.pop(task_id, None)
        if hasattr(progress, "cache"):
            progress.cache.pop(task_id, None)
        batch_temp.STATUS_TEXT.pop(task_id, None)
        raise Exception("Cancelled")
    if not hasattr(progress, "cache"):
        progress.cache = {}
   
    now = time.time()
    last_time = progress.cache.get(task_id, 0)
   
    if not hasattr(progress, "start_time"):
        progress.start_time = {}
    if task_id not in progress.start_time:
        progress.start_time[task_id] = now
       
    if (now - last_time) > 4 or current == total:
        try:
            percentage = (current * 100 / total) if total > 0 else 0
            elapsed = now - progress.start_time[task_id]
            speed = current / elapsed if elapsed > 0 else 0
            eta = (total - current) / speed if speed > 0 else 0
           
            filled_length = int(percentage / 5)
            bar = '█' * filled_length + ' ' * (20 - filled_length)
            t_str = str(type or "")
            if t_str.startswith("up"):
                action = "⬆️ Uploading..."
            elif t_str.startswith("down"):
                action = "⬇️ Downloading..."
            else:
                action = "⚡ Processing Task..."
           
            status = script.PROGRESS_BAR.format(
                action=action,
                bar=bar,
                percentage=percentage,
                current=humanbytes(current),
                total=humanbytes(total),
                speed=humanbytes(speed),
                elapsed=TimeFormatter(elapsed * 1000),
                eta=TimeFormatter(eta * 1000)
            )
           
            batch_temp.STATUS_TEXT[task_id] = status
            progress.cache[task_id] = now
           
            if current == total:
                progress.start_time.pop(task_id, None)
                progress.cache.pop(task_id, None)
        except Exception:
            pass

def clear_progress_state(message, ptype):
    if not message:
        return
    task_id = f"{message.id}{ptype}"
    if hasattr(progress, "start_time"):
        progress.start_time.pop(task_id, None)
    if hasattr(progress, "cache"):
        progress.cache.pop(task_id, None)
    batch_temp.STATUS_TEXT.pop(task_id, None)

async def parallel_download_media(acc, msg, temp_dir, message, progress_type="down"):
    import mimetypes
    from pyrogram import raw
    from pyrogram.file_id import FileId
    from pyrogram.session import Session, Auth

    media = getattr(msg, "document", None) or getattr(msg, "video", None) or getattr(msg, "audio", None)
    if not media or not getattr(media, "file_id", None) or not getattr(media, "file_size", 0):
        return None
    file_size = int(media.file_size)
    decoded = FileId.decode(media.file_id)
    if not decoded or not getattr(decoded, "media_id", None):
        return None

    orig_name = getattr(media, "file_name", None)
    if not orig_name:
        ext = mimetypes.guess_extension(getattr(media, "mime_type", "") or "") or ""
        if not ext:
            if getattr(msg, "video", None):
                ext = ".mp4"
            elif getattr(msg, "audio", None):
                ext = ".mp3"
            else:
                ext = ".bin"
        orig_name = f"{msg.id}{ext}"
    orig_name = os.path.basename(orig_name) or f"{msg.id}.bin"
    dest_path = os.path.join(temp_dir, orig_name)
    if os.path.exists(dest_path):
        dest_path = os.path.join(temp_dir, f"{msg.id}_{orig_name}")

    location = raw.types.InputDocumentFileLocation(
        id=decoded.media_id,
        access_hash=decoded.access_hash,
        file_reference=decoded.file_reference,
        thumb_size=""
    )
    dc_id = decoded.dc_id
    test_mode = await acc.storage.test_mode()
    main_dc = await acc.storage.dc_id()
    if dc_id == main_dc:
        auth_key = await acc.storage.auth_key()
        need_import = False
    else:
        existing = getattr(acc, "media_sessions", {}).get(dc_id)
        if existing is not None:
            auth_key = existing.auth_key
            need_import = False
        else:
            auth_key = await Auth(acc, dc_id, test_mode).create()
            need_import = True

    chunk_size = 512 * 1024
    num_workers = 8 if file_size >= 100 * 1024 * 1024 else (6 if file_size >= 25 * 1024 * 1024 else 4)
    total_chunks = (file_size + chunk_size - 1) // chunk_size
    num_workers = max(1, min(num_workers, total_chunks))

    sessions = []
    user_id = message.from_user.id if message.from_user else None
    try:
        for i in range(num_workers):
            s = Session(acc, dc_id, auth_key, test_mode, is_media=True)
            await s.start()
            if need_import and i == 0:
                exported = await acc.invoke(raw.functions.auth.ExportAuthorization(dc_id=dc_id))
                await s.invoke(raw.functions.auth.ImportAuthorization(id=exported.id, bytes=exported.bytes))
            sessions.append(s)

        offset_queue = asyncio.Queue()
        for off in range(0, file_size, chunk_size):
            offset_queue.put_nowait(off)

        with open(dest_path, "wb") as f:
            f.truncate(file_size)

        downloaded = 0
        progress(0, file_size, message, progress_type)
        with open(dest_path, "r+b") as f:
            async def _worker(sess):
                nonlocal downloaded
                while not offset_queue.empty():
                    if user_id is not None and batch_temp.IS_BATCH.get(user_id):
                        raise Exception("Cancelled")
                    try:
                        off = offset_queue.get_nowait()
                    except asyncio.QueueEmpty:
                        return
                    retries = 0
                    while True:
                        if user_id is not None and batch_temp.IS_BATCH.get(user_id):
                            raise Exception("Cancelled")
                        try:
                            res = await sess.invoke(
                                raw.functions.upload.GetFile(
                                    location=location,
                                    offset=off,
                                    limit=chunk_size,
                                    precise=True,
                                    cdn_supported=False,
                                )
                            )
                            data = res.bytes
                            f.seek(off)
                            f.write(data)
                            downloaded += len(data)
                            progress(min(downloaded, file_size), file_size, message, progress_type)
                            break
                        except FloodWait as fw:
                            wait_s = int(fw.value) + 1
                            await asyncio.sleep(wait_s)
                        except (TimeoutError, asyncio.TimeoutError, OSError):
                            retries += 1
                            if retries > 3:
                                raise
                            await asyncio.sleep(1)

            tasks = [asyncio.create_task(_worker(s)) for s in sessions]
            try:
                await asyncio.gather(*tasks)
            except Exception:
                for t in tasks:
                    if not t.done():
                        t.cancel()
                await asyncio.gather(*tasks, return_exceptions=True)
                raise

        if downloaded < file_size:
            raise IOError(f"Incomplete parallel download: {downloaded}/{file_size}")
        return dest_path
    except Exception:
        if os.path.exists(dest_path):
            try:
                os.remove(dest_path)
            except Exception:
                pass
        raise
    finally:
        for s in sessions:
            try:
                await s.stop()
            except Exception:
                pass


async def parallel_upload_file(client, path, progress_cb=None, progress_args=()):
    import inspect
    import threading
    from pyrogram import raw
    from pyrogram.session import Session

    file_size = os.path.getsize(path)
    if file_size <= 0:
        return None
    file_name = os.path.basename(path)
    chunk_size = 512 * 1024
    total_parts = (file_size + chunk_size - 1) // chunk_size
    is_big = file_size > 10 * 1024 * 1024
    file_id = random.SystemRandom().randint(1, 2**63 - 1)

    num_workers = 8 if file_size >= 100 * 1024 * 1024 else (6 if file_size >= 20 * 1024 * 1024 else 4)
    num_workers = max(1, min(num_workers, total_parts))

    dc_id = await client.storage.dc_id()
    test_mode = await client.storage.test_mode()
    auth_key = await client.storage.auth_key()

    user_id = None
    if progress_args and getattr(progress_args[0], "from_user", None):
        user_id = progress_args[0].from_user.id

    async def _emit(cur):
        if callable(progress_cb):
            ret = progress_cb(cur, file_size, *progress_args)
            if inspect.isawaitable(ret):
                await ret

    part_queue = asyncio.Queue()
    for p_idx in range(total_parts):
        part_queue.put_nowait(p_idx)

    use_pread = hasattr(os, "pread")
    fd = os.open(path, os.O_RDONLY) if use_pread else None
    fh = open(path, "rb") if not use_pread else None
    io_lock = threading.Lock()
    sessions = []
    uploaded = 0

    try:
        for _ in range(num_workers):
            s = Session(client, dc_id, auth_key, test_mode, is_media=True)
            await s.start()
            sessions.append(s)

        await _emit(0)

        async def _worker(sess):
            nonlocal uploaded
            while not part_queue.empty():
                if user_id is not None and batch_temp.IS_BATCH.get(user_id):
                    raise Exception("Cancelled")
                try:
                    part_idx = part_queue.get_nowait()
                except asyncio.QueueEmpty:
                    return
                off = part_idx * chunk_size
                if use_pread:
                    data = os.pread(fd, chunk_size, off)
                else:
                    with io_lock:
                        fh.seek(off)
                        data = fh.read(chunk_size)
                if not data:
                    continue
                retries = 0
                while True:
                    if user_id is not None and batch_temp.IS_BATCH.get(user_id):
                        raise Exception("Cancelled")
                    try:
                        if is_big:
                            await sess.invoke(
                                raw.functions.upload.SaveBigFilePart(
                                    file_id=file_id,
                                    file_part=part_idx,
                                    file_total_parts=total_parts,
                                    bytes=data,
                                )
                            )
                        else:
                            await sess.invoke(
                                raw.functions.upload.SaveFilePart(
                                    file_id=file_id,
                                    file_part=part_idx,
                                    bytes=data,
                                )
                            )
                        uploaded += len(data)
                        await _emit(min(uploaded, file_size))
                        break
                    except FloodWait as fw:
                        wait_s = int(fw.value) + 1
                        await asyncio.sleep(wait_s)
                    except (TimeoutError, asyncio.TimeoutError, OSError):
                        retries += 1
                        if retries > 3:
                            raise
                        await asyncio.sleep(1)

        tasks = [asyncio.create_task(_worker(s)) for s in sessions]
        try:
            await asyncio.gather(*tasks)
        except Exception:
            for t in tasks:
                if not t.done():
                    t.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)
            raise

        if is_big:
            return raw.types.InputFileBig(id=file_id, parts=total_parts, name=file_name)

        md5_h = hashlib.md5()
        with open(path, "rb") as mf:
            while True:
                buf = mf.read(1024 * 1024)
                if not buf:
                    break
                md5_h.update(buf)
        return raw.types.InputFile(
            id=file_id,
            parts=total_parts,
            name=file_name,
            md5_checksum=md5_h.hexdigest(),
        )
    finally:
        if fd is not None:
            try:
                os.close(fd)
            except Exception:
                pass
        if fh is not None:
            try:
                fh.close()
            except Exception:
                pass
        for s in sessions:
            try:
                await s.stop()
            except Exception:
                pass


def ensure_parallel_upload(client):
    if not isinstance(client, Client):
        return
    if getattr(client, "_parallel_save_patched", False) is True:
        return
    orig_save_file = getattr(client, "save_file", None)
    if not callable(orig_save_file):
        return

    async def _fast_save_file(path, file_id=None, file_part=0, progress=None, progress_args=()):
        if (
            file_id is None
            and file_part == 0
            and isinstance(path, (str, os.PathLike))
            and os.path.isfile(path)
            and os.path.getsize(path) > 2 * 1024 * 1024
        ):
            try:
                res = await parallel_upload_file(client, str(path), progress_cb=progress, progress_args=progress_args)
                if res is not None:
                    return res
            except Exception as pe:
                if "Cancelled" in str(pe):
                    raise
                logger.warning(f"Parallel upload unavailable, falling back to save_file: {pe}")
        return await orig_save_file(path, file_id=file_id, file_part=file_part, progress=progress, progress_args=progress_args)

    client.save_file = _fast_save_file
    client._parallel_save_patched = True
@Client.on_message(filters.command(["start"]))
async def send_start(client: Client, message: Message):
    if not await db.is_user_exist(message.from_user.id):
        await db.add_user(message.from_user.id, message.from_user.first_name)
    try:
        await message.react(emoji=random.choice(REACTIONS), big=True)
    except:
        pass
    apis = ["https://api.waifu.pics/sfw/waifu", "https://nekos.life/api/v2/img/waifu"]
    api_url = random.choice(apis)
    try:
        response = await asyncio.to_thread(requests.get, api_url, timeout=5)
        response.raise_for_status()
        photo_url = response.json()["url"]
    except Exception as e:
        logger.error(f"Failed to fetch image from API: {e}")
        photo_url = "https://i.postimg.cc/kX9tjGXP/16.png"
    buttons = [
        [
            InlineKeyboardButton("💎 Buy Premium", callback_data="buy_premium"),
            InlineKeyboardButton("🆘 Help & Guide", callback_data="help_btn")
        ],
        [
            InlineKeyboardButton("⚙️ Settings Panel", callback_data="settings_btn"),
            InlineKeyboardButton("ℹ️ About Bot", callback_data="about_btn")
        ],
        [
            InlineKeyboardButton('📢 Channels', callback_data="channels_info"),
            InlineKeyboardButton('👨‍💻 Developers', callback_data="dev_info")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(buttons)
    bot = await client.get_me()
    caption_text = script.START_TXT.format(message.from_user.mention, bot.username, bot.first_name)
    try:
        await client.send_photo(
            chat_id=message.chat.id,
            photo=photo_url,
            caption=caption_text,
            reply_markup=reply_markup,
            reply_to_message_id=message.id,
            parse_mode=enums.ParseMode.HTML
        )
    except Exception as e:
        logger.error(f"send_photo failed in /start, falling back to text: {e}")
        try:
            await client.send_message(
                chat_id=message.chat.id,
                text=caption_text,
                reply_markup=reply_markup,
                reply_to_message_id=message.id,
                parse_mode=enums.ParseMode.HTML
            )
        except Exception as e2:
            logger.error(f"Text fallback also failed in /start: {e2}")
@Client.on_message(filters.command(["help"]))
async def send_help(client: Client, message: Message):
    buttons = [[InlineKeyboardButton("❌ Close Menu", callback_data="close_btn")]]
    await client.send_message(
        chat_id=message.chat.id,
        text=script.HELP_TXT,
        reply_markup=InlineKeyboardMarkup(buttons),
        parse_mode=enums.ParseMode.HTML
    )
@Client.on_message(filters.command(["plan"]))
async def send_plan(client: Client, message: Message):
    buttons = [
        [InlineKeyboardButton("📸 Send Payment Proof", url="https://t.me/DmOwner")],
        [InlineKeyboardButton("❌ Close Menu", callback_data="close_btn")]
    ]
    await client.send_photo(
        chat_id=message.chat.id,
        photo=SUBSCRIPTION,
        caption=script.PREMIUM_TEXT.format(UPI_ID, QR_CODE),
        reply_markup=InlineKeyboardMarkup(buttons),
        parse_mode=enums.ParseMode.HTML
    )
@Client.on_message(filters.command(["cancel"]) | (filters.private & filters.text & filters.regex(r"(?i)^(?:❌\s*)?cancel$")))
async def send_cancel(client: Client, message: Message):
    if not message.from_user:
        return
    user_id = message.from_user.id
    had_worker = bool(batch_temp.WORKERS.get(user_id))
    had_tagstats = bool(batch_temp.TAGSTATS_ACTIVE.get(user_id))
    batch_temp.IS_BATCH[user_id] = True
    batch_temp.TAGSTATS_CANCEL[user_id] = True
    is_keyboard_tap = bool(message.text and not message.text.strip().startswith("/"))
    markup = ReplyKeyboardRemove() if is_keyboard_tap else None
    if had_worker:
        qlist = batch_temp.QUEUES.get(user_id, [])
        if qlist:
            await message.reply_text(
                f"❌ Current batch cancelled.\n📋 {len(qlist)} queued item(s) remaining (use /queue, /dequeue, or /cancelall).",
                reply_markup=markup
            )
        else:
            await message.reply_text("❌ Batch Process Cancelled Successfully.", reply_markup=markup)
    elif had_tagstats:
        await message.reply_text("❌ Hashtag Scan Cancelled Successfully.", reply_markup=markup)
    else:
        await message.reply_text("ℹ️ No active batch process to cancel.", reply_markup=markup)

@Client.on_message(filters.command(["cancelall", "clearqueue"]))
async def send_cancel_all(client: Client, message: Message):
    if not message.from_user:
        return
    user_id = message.from_user.id
    had_worker = bool(batch_temp.WORKERS.get(user_id))
    had_tagstats = bool(batch_temp.TAGSTATS_ACTIVE.get(user_id))
    qlist = batch_temp.QUEUES.get(user_id, [])
    cleared = len(qlist)
    qlist.clear()
    batch_temp.IS_BATCH[user_id] = True
    batch_temp.TAGSTATS_CANCEL[user_id] = True
    if had_worker or had_tagstats or cleared > 0:
        await message.reply_text(
            f"❌ Cancelled active task and cleared {cleared} queued item(s)."
        )
    else:
        await message.reply_text("ℹ️ No active batch or queued items to cancel.")

def apply_word_filters(text: str, delete_words: list, replace_words: dict) -> str:
    if not text:
        return text
    for target, replacement in (replace_words or {}).items():
        if target:
            text = text.replace(target, replacement)
    for word in (delete_words or []):
        if word:
            text = text.replace(word, "")
    return text.strip()

def apply_filename_filters(filepath: str, delete_words: list, replace_words: dict) -> str:
    if not filepath:
        return filepath
    dirname = os.path.dirname(filepath)
    basename = os.path.basename(filepath)
    stem, ext = os.path.splitext(basename)
    new_stem = apply_word_filters(stem, delete_words, replace_words)
    new_stem = os.path.basename(new_stem).replace("/", "_").replace("\\", "_").strip()
    if not new_stem:
        new_stem = "file"
    new_path = os.path.join(dirname, f"{new_stem}{ext}")
    if new_path != filepath and os.path.exists(filepath):
        try:
            os.replace(filepath, new_path)
            return new_path
        except Exception:
            return filepath
    return filepath

def build_tag_posts(tag_counter, max_tags=200):
    sorted_tags = tag_counter.most_common()
    lines = [f"#{tag} {count}" for tag, count in sorted_tags]
    posts = []
    current_post = ""
    current_count = 0
    for line in lines:
        if current_post and (len(current_post) + len(line) + 1 > 3800 or current_count >= max_tags):
            posts.append(current_post)
            current_post = line
            current_count = 1
        else:
            current_post = current_post + "\n" + line if current_post else line
            current_count += 1
    if current_post:
        posts.append(current_post)
    return posts, len(sorted_tags)

def _utf16_len(s: str) -> int:
    return len(s.encode("utf-16-le")) // 2

def build_hashtag_entities(full_text):
    entities = []
    pos = 0
    u16_offset = 0
    for match in re.finditer(r"#\w+", full_text):
        if match.start() > pos:
            u16_offset += _utf16_len(full_text[pos:match.start()])
        tag_str = match.group(0)
        u16_len = _utf16_len(tag_str)
        entities.append(MessageEntity(
            type=enums.MessageEntityType.HASHTAG,
            offset=u16_offset,
            length=u16_len
        ))
        u16_offset += u16_len
        pos = match.end()
    return entities

async def resolve_target_chat(message):
    user_id = message.from_user.id
    args = message.text.split()
    if len(args) > 1:
        try:
            return int(args[1]), None
        except ValueError:
            return None, "Invalid chat ID."
    dump_chat = await db.get_dump_chat(user_id)
    if not dump_chat:
        return None, "No dump chat set. Usage: /tagstats <chat_id>"
    return dump_chat, None

@Client.on_message(filters.command(["tagstats"]))
async def tag_stats_cmd(client, message):
    user_id = message.from_user.id
    target_chat_id, err = await resolve_target_chat(message)
    if err:
        return await message.reply_text(err)
    user_data = await db.get_session(user_id)
    if user_data is None:
        return await message.reply_text("Login required. Use /login first, since hashtag scanning needs a user account session.")
    status_msg = await message.reply_text("Starting hashtag scan...")
    try:
        acc = Client("saverestricted", session_string=user_data, api_hash=API_HASH, api_id=API_ID, in_memory=True, sleep_threshold=0)
        await acc.connect()
    except Exception as e:
        return await status_msg.edit(f"Login session failed: {e}")
    batch_temp.TAGSTATS_ACTIVE[user_id] = True
    batch_temp.TAGSTATS_CANCEL[user_id] = False
    try:
        tag_counter, highest_id = await scan_hashtags(client, acc, target_chat_id, status_msg, user_id=user_id)
    finally:
        batch_temp.TAGSTATS_ACTIVE[user_id] = False
        await acc.disconnect()
    if tag_counter is None:
        return
    if not tag_counter:
        return await status_msg.edit("No hashtags found in this chat.")
    posts, unique_count = build_tag_posts(tag_counter)
    sent_ids = []
    for i, post_text in enumerate(posts):
        if batch_temp.TAGSTATS_CANCEL.get(user_id):
            break
        header = f"Tag Stats ({i+1}/{len(posts)})\n\n"
        full_text = header + post_text
        entities = build_hashtag_entities(full_text)
        for _attempt in range(3):
            try:
                sent = await client.send_message(target_chat_id, full_text, entities=entities)
                sent_ids.append(sent.id)
                break
            except FloodWait as fw:
                await asyncio.sleep(int(fw.value) + 1)
            except Exception as e:
                logger.error(f"Failed to send tag post: {e}")
                break
        await asyncio.sleep(1)
    await db.save_tag_stats(user_id, target_chat_id, sent_ids)
    if highest_id and hasattr(db, "save_tag_stats_meta"):
        try:
            await db.save_tag_stats_meta(user_id, target_chat_id, highest_id, tag_counter)
        except Exception:
            pass
    try:
        await status_msg.edit(f"Tag stats posted.\nUnique tags: {unique_count}\nPosts: {len(sent_ids)}")
    except Exception:
        pass

@Client.on_message(filters.command(["queue"]))
async def show_queue(client: Client, message: Message):
    user_id = message.from_user.id
    qlist = batch_temp.QUEUES.get(user_id, [])
    if not qlist:
        return await message.reply_text("<b>Queue is empty.</b>", parse_mode=enums.ParseMode.HTML)
    lines_out = ["<b>Your Queue</b>\n"]
    for i, item in enumerate(qlist, start=1):
        link = item["text"]
        if len(link) > 60:
            link = link[:57] + "..."
        lines_out.append(f"<b>{i}.</b> <code>{link}</code>")
    lines_out.append("\n<i>Use /dequeue &lt;number&gt; to remove one.</i>")
    await message.reply_text("\n".join(lines_out), parse_mode=enums.ParseMode.HTML)

@Client.on_message(filters.command(["tagstats_refresh"]))
async def tag_stats_refresh_cmd(client, message):
    user_id = message.from_user.id
    target_chat_id, err = await resolve_target_chat(message)
    if err:
        return await message.reply_text(err)
    existing_ids = await db.get_tag_stats(user_id, target_chat_id)
    if not existing_ids:
        return await message.reply_text("No existing tag stats found. Run /tagstats first.")
    meta = None
    if hasattr(db, "get_tag_stats_meta"):
        try:
            meta = await db.get_tag_stats_meta(user_id, target_chat_id)
        except Exception:
            meta = None
    valid_meta = (
        isinstance(meta, dict)
        and isinstance(meta.get("highest_id"), int)
        and meta["highest_id"] > 0
        and isinstance(meta.get("counts"), dict)
    )
    start_id = (meta["highest_id"] + 1) if valid_meta else 1
    user_data = await db.get_session(user_id)
    if user_data is None:
        return await message.reply_text("Login required. Use /login first, since hashtag scanning needs a user account session.")
    status_msg = await message.reply_text("Refreshing hashtag scan...")
    try:
        acc = Client("saverestricted", session_string=user_data, api_hash=API_HASH, api_id=API_ID, in_memory=True, sleep_threshold=0)
        await acc.connect()
    except Exception as e:
        return await status_msg.edit(f"Login session failed: {e}")
    batch_temp.TAGSTATS_ACTIVE[user_id] = True
    batch_temp.TAGSTATS_CANCEL[user_id] = False
    try:
        new_counter, highest_id = await scan_hashtags(client, acc, target_chat_id, status_msg, user_id=user_id, start_id=start_id)
    finally:
        batch_temp.TAGSTATS_ACTIVE[user_id] = False
        await acc.disconnect()
    if new_counter is None:
        return
    if valid_meta and start_id > highest_id:
        try:
            await status_msg.edit(f"Tag stats already up to date (no new messages since ID {highest_id}).")
        except Exception:
            pass
        return
    tag_counter = (Counter(meta["counts"]) + new_counter) if valid_meta else new_counter
    if not tag_counter:
        return await status_msg.edit("No hashtags found in this chat.")
    posts, unique_count = build_tag_posts(tag_counter)
    sent_ids = []
    for i, post_text in enumerate(posts):
        if batch_temp.TAGSTATS_CANCEL.get(user_id):
            break
        header = f"Tag Stats ({i+1}/{len(posts)})\n\n"
        full_text = header + post_text
        entities = build_hashtag_entities(full_text)
        if i < len(existing_ids):
            for _attempt in range(3):
                try:
                    await client.edit_message_text(target_chat_id, existing_ids[i], full_text, entities=entities)
                    sent_ids.append(existing_ids[i])
                    break
                except FloodWait as fw:
                    await asyncio.sleep(int(fw.value) + 1)
                except Exception as e:
                    logger.error(f"Failed to edit tag post: {e}")
                    try:
                        sent = await client.send_message(target_chat_id, full_text, entities=entities)
                        sent_ids.append(sent.id)
                    except Exception as e2:
                        logger.error(f"Failed to send replacement: {e2}")
                    break
        else:
            for _attempt in range(3):
                try:
                    sent = await client.send_message(target_chat_id, full_text, entities=entities)
                    sent_ids.append(sent.id)
                    break
                except FloodWait as fw:
                    await asyncio.sleep(int(fw.value) + 1)
                except Exception as e:
                    logger.error(f"Failed to send new tag post: {e}")
                    break
        await asyncio.sleep(1)
    if len(existing_ids) > len(posts):
        for stale_id in existing_ids[len(posts):]:
            try:
                await client.edit_message_text(target_chat_id, stale_id, "(No longer active)")
            except Exception:
                pass
    await db.save_tag_stats(user_id, target_chat_id, sent_ids)
    if highest_id and hasattr(db, "save_tag_stats_meta"):
        try:
            await db.save_tag_stats_meta(user_id, target_chat_id, highest_id, tag_counter)
        except Exception:
            pass
    try:
        await status_msg.edit(f"Tag stats refreshed.\nUnique tags: {unique_count}\nPosts: {len(sent_ids)}")
    except Exception:
        pass

@Client.on_message(filters.command(["dequeue"]))
async def remove_from_queue(client: Client, message: Message):
    user_id = message.from_user.id
    qlist = batch_temp.QUEUES.get(user_id, [])
    if len(message.command) < 2:
        return await message.reply_text("<b>Usage:</b> <code>/dequeue &lt;position&gt;</code>\n<i>Use /queue to see positions.</i>", parse_mode=enums.ParseMode.HTML)
    try:
        pos = int(message.command[1])
    except ValueError:
        return await message.reply_text("<b>Invalid position.</b> Must be a number.", parse_mode=enums.ParseMode.HTML)
    if pos < 1 or pos > len(qlist):
        return await message.reply_text(f"<b>Invalid position.</b> Queue has {len(qlist)} item(s).", parse_mode=enums.ParseMode.HTML)
    removed = qlist.pop(pos - 1)
    await message.reply_text(f"<b>Removed from queue:</b>\n<code>{removed['text'][:100]}</code>", parse_mode=enums.ParseMode.HTML)

async def scan_hashtags(client, acc, target_chat_id, status_msg, user_id=None, start_id=1):
    try:
        latest = None
        async for m in acc.get_chat_history(target_chat_id, limit=1):
            latest = m
        if not latest:
            await status_msg.edit("Could not find any messages in that chat.")
            return None, None
        highest_id = latest.id
    except Exception as e:
        await status_msg.edit(f"Failed to access chat: {e}")
        return None, None
    tag_counter = Counter()
    if start_id > highest_id:
        return tag_counter, highest_id
    total_ids = highest_id - start_id + 1
    total_chunks = (total_ids + 199) // 200
    inter_chunk_delay = 1.2 if total_chunks > 10 else 0.5
    last_edit = 0.0
    tag_re = re.compile(r"#(\w+)")
    orig_threshold = getattr(acc, "sleep_threshold", None)
    try:
        try:
            acc.sleep_threshold = 0
        except Exception:
            pass
        for chunk_idx, chunk_start in enumerate(range(start_id, highest_id + 1, 200), start=1):
            if user_id is not None and batch_temp.TAGSTATS_CANCEL.get(user_id):
                try:
                    await status_msg.edit("Hashtag scan cancelled.")
                except Exception:
                    pass
                return None, None
            chunk = list(range(chunk_start, min(chunk_start + 200, highest_id + 1)))
            now_mono = time.monotonic()
            if chunk_idx == 1 or chunk_idx == total_chunks or (now_mono - last_edit) >= 4.0:
                try:
                    await status_msg.edit(f"Scanning chunk {chunk_idx}/{total_chunks}...\nUnique tags so far: {len(tag_counter)}")
                    last_edit = now_mono
                except Exception:
                    pass
            fw_attempt = 0
            to_attempt = 0
            while True:
                if user_id is not None and batch_temp.TAGSTATS_CANCEL.get(user_id):
                    break
                try:
                    fetched = await asyncio.wait_for(acc.get_messages(target_chat_id, chunk), timeout=60)
                    if fetched:
                        for fm in fetched:
                            if fm and not getattr(fm, "empty", False):
                                text_content = getattr(fm, "caption", None) or getattr(fm, "text", None) or ""
                                if "#" in text_content:
                                    for t in tag_re.findall(text_content):
                                        tag_counter[t.lower()] += 1
                    break
                except FloodWait as fw:
                    fw_attempt += 1
                    wait_s = int(fw.value) + 1 + (fw_attempt - 1) * 3
                    inter_chunk_delay = min(5.0, inter_chunk_delay + 1.0)
                    logger.warning(f"Tag scan FloodWait on chunk {chunk_idx}/{total_chunks}: waiting {wait_s}s (retry {fw_attempt}/5)")
                    if fw_attempt > 5:
                        logger.error(f"Tag scan FloodWait retries exhausted on chunk {chunk_idx}/{total_chunks}")
                        break
                    try:
                        await status_msg.edit(f"Tag scan flood wait {wait_s}s...\nChunk {chunk_idx}/{total_chunks} | Tags: {len(tag_counter)}")
                        last_edit = time.monotonic()
                    except Exception:
                        pass
                    rem = wait_s
                    while rem > 0 and not (user_id is not None and batch_temp.TAGSTATS_CANCEL.get(user_id)):
                        s_step = min(5, rem)
                        await asyncio.sleep(s_step)
                        rem -= s_step
                except (asyncio.TimeoutError, TimeoutError):
                    to_attempt += 1
                    if to_attempt > 3:
                        logger.error(f"Tag scan timeout retries exhausted on chunk {chunk_idx}/{total_chunks}")
                        break
                    await asyncio.sleep(2)
                except Exception as e:
                    logger.error(f"Tag scan failed on chunk {chunk_idx}/{total_chunks}: {e}")
                    break
            if user_id is not None and batch_temp.TAGSTATS_CANCEL.get(user_id):
                try:
                    await status_msg.edit("Hashtag scan cancelled.")
                except Exception:
                    pass
                return None, None
            if chunk_idx < total_chunks:
                rem_d = inter_chunk_delay
                while rem_d > 0 and not (user_id is not None and batch_temp.TAGSTATS_CANCEL.get(user_id)):
                    s_d = min(1.0, rem_d)
                    await asyncio.sleep(s_d)
                    rem_d -= s_d
    finally:
        if orig_threshold is not None:
            try:
                acc.sleep_threshold = orig_threshold
            except Exception:
                pass
    return tag_counter, highest_id

async def settings_panel(client, callback_query):
    """
    Renders the Settings Menu with professional layout.
    """
    user_id = callback_query.from_user.id
    is_premium = await db.check_premium(user_id)
    badge = "💎 Premium Member" if is_premium else "👤 Standard User"
   
    buttons = InlineKeyboardMarkup([
        [InlineKeyboardButton("📜 Command List", callback_data="cmd_list_btn")],
        [InlineKeyboardButton("📊 Usage Stats", callback_data="user_stats_btn")],
        [InlineKeyboardButton("🗑 Dump Chat Settings", callback_data="dump_chat_btn")],
        [InlineKeyboardButton("🖼 Manage Thumbnail", callback_data="thumb_btn")],
        [InlineKeyboardButton("📝 Edit Caption", callback_data="caption_btn")],
        [InlineKeyboardButton("⬅️ Return to Home", callback_data="start_btn")]
    ])
   
    text = f"<b>⚙️ Settings Dashboard</b>\n\n<b>Account Status:</b> {badge}\n<b>User ID:</b> <code>{user_id}</code>\n\n<i>Customize and manage your bot preferences below for an optimized experience:</i>"
   
    await callback_query.edit_message_caption(
        caption=text,
        reply_markup=buttons,
        parse_mode=enums.ParseMode.HTML
    )
@Client.on_message(filters.text & filters.private & ~filters.regex("^/"))
async def save(client: Client, message: Message):
    if "https://t.me/" in message.text:
       
        is_limit_reached = await db.check_limit(message.from_user.id)
        if is_limit_reached:
            btn = InlineKeyboardMarkup([[InlineKeyboardButton("💎 Upgrade to Premium", callback_data="buy_premium")]])
            return await message.reply_photo(
                photo=SUBSCRIPTION,
                caption=script.LIMIT_REACHED,
                reply_markup=btn,
                parse_mode=enums.ParseMode.HTML
            )
       
        user_id = message.from_user.id
        if user_id not in batch_temp.QUEUES:
            batch_temp.QUEUES[user_id] = []
        batch_temp.QUEUES[user_id].append({"client": client, "message": message, "text": message.text})
        queue_size = len(batch_temp.QUEUES[user_id])
        if batch_temp.WORKERS.get(user_id):
            await message.reply_text(f"<b>Queued.</b>\n<b>Position in queue:</b> {queue_size}\n<i>Use /queue to view or /dequeue to remove.</i>", parse_mode=enums.ParseMode.HTML)
        else:
            batch_temp.WORKERS[user_id] = True
            asyncio.create_task(process_queue(user_id))
        return


async def process_queue(user_id):
    while True:
        qlist = batch_temp.QUEUES.get(user_id)
        if not qlist:
            batch_temp.WORKERS[user_id] = False
            return
        item = qlist.pop(0)
        try:
            await process_single_task(item["client"], item["message"])
        except Exception as e:
            logger.error(f"Queue task failed for {user_id}: {e}")


async def process_single_task(client: Client, message: Message):
        datas = message.text.split("/")
        temp = datas[-1].replace("?single", "").split("-")
        try:
            fromID = int(temp[0].strip())
        except (ValueError, IndexError):
            try:
                await message.reply_text("<b>Invalid link format.</b>\n<i>Expected a Telegram message link like</i> <code>t.me/channel/123</code>", parse_mode=enums.ParseMode.HTML)
            except Exception:
                pass
            return
        try:
            toID = int(temp[1].strip())
        except Exception:
            toID = fromID
        if fromID > toID:
            fromID, toID = toID, fromID
        user_id = message.from_user.id
        batch_temp.IS_BATCH[user_id] = False
        is_private_link = "https://t.me/c/" in message.text
        is_batch = "https://t.me/b/" in message.text
        is_public_link = not is_private_link and not is_batch
        channel_title = None
        channel_id = None
        if is_private_link and len(datas) > 4:
            try:
                channel_id = int("-100" + datas[4])
            except Exception:
                channel_id = None
        if is_public_link and len(datas) > 3:
            try:
                chat_obj = await client.get_chat(datas[3])
                channel_title = chat_obj.title or f"@{datas[3]}"
                channel_id = chat_obj.id
            except Exception:
                channel_title = f"@{datas[3]}"
        channel_id_label = channel_id if channel_id is not None else "N/A"
        if batch_temp.IS_BATCH.get(user_id):
            return
        status_msg = await message.reply_text("<b>Starting batch...</b>", parse_mode=enums.ParseMode.HTML)
        forwarded_count = 0
        photo_count = 0
        video_count = 0
        doc_count = 0
        msg_cache = {}
        scan_log_lines = []
        processed_groups = set()
        scan_client = None
        did_scan = False
        restricted_mode = False
        can_scan = (is_public_link and len(datas) > 3) or (is_private_link and len(datas) > 4 and channel_id is not None)
        if SCAN_ENABLED and can_scan:
            scan_target = datas[3] if is_public_link else channel_id
            scan_label = datas[3] if is_public_link else f"c_{datas[4]}"
            scan_client = client
            scan_owned = False
            _ud = await db.get_session(user_id)
            if _ud:
                try:
                    scan_client = Client(f"scan_{user_id}_{message.id}", session_string=_ud,
                                         api_hash=API_HASH, api_id=API_ID, in_memory=True,
                                         sleep_threshold=0)
                    await scan_client.connect()
                    scan_owned = True
                except Exception as e:
                    logger.warning(f"Scan session unavailable, using bot: {e}")
                    scan_client = client
                    scan_owned = False
            elif is_private_link:
                await message.reply(
                    "<b>🔒 Authentication Required</b>\n\n"
                    "<i>Access to this content requires login.</i>\n"
                    "<i>Use /login to securely authorize your account.</i>",
                    parse_mode=enums.ParseMode.HTML
                )
                batch_temp.IS_BATCH[user_id] = True
                return
            total_ids = toID - fromID + 1
            total_chunks = (total_ids + 199) // 200
            inter_chunk_delay = 1.5 if total_chunks > 10 else 0.8
            scan_username = None
            scan_photo = 0
            scan_video = 0
            scan_doc = 0
            scan_text = 0
            last_scan_edit = 0.0
            orig_scan_threshold = getattr(scan_client, "sleep_threshold", None)
            try:
                try:
                    scan_client.sleep_threshold = 0
                except Exception:
                    pass
                if is_private_link and not channel_title:
                    try:
                        chat_obj = await scan_client.get_chat(scan_target)
                        scan_username = getattr(chat_obj, "username", None)
                        channel_title = getattr(chat_obj, "title", None) or scan_username or str(channel_id)
                        if getattr(chat_obj, "id", None):
                            channel_id = chat_obj.id
                            channel_id_label = channel_id
                        if getattr(chat_obj, "has_protected_content", False) is True:
                            restricted_mode = True
                    except Exception as e:
                        logger.warning(f"Could not resolve private chat title for {scan_target}: {e}")
                for chunk_idx, chunk_start_id in enumerate(range(fromID, toID + 1, 200), start=1):
                    if batch_temp.IS_BATCH.get(user_id):
                        try:
                            await status_msg.edit("<b>Cancelled during scan.</b>", parse_mode=enums.ParseMode.HTML)
                        except Exception:
                            pass
                        return
                    chunk = list(range(chunk_start_id, min(chunk_start_id + 200, toID + 1)))
                    now_mono = time.monotonic()
                    if chunk_idx == 1 or chunk_idx == total_chunks or (now_mono - last_scan_edit) >= 4.0:
                        try:
                            await status_msg.edit(f"<b>Scanning chunk {chunk_idx}/{total_chunks}...</b>\n<b>Found so far:</b> {len(msg_cache)}", parse_mode=enums.ParseMode.HTML)
                            last_scan_edit = now_mono
                        except Exception:
                            pass
                    scan_attempt = 0
                    timeout_attempt = 0
                    while True:
                        if batch_temp.IS_BATCH.get(user_id):
                            break
                        try:
                            fetched = await asyncio.wait_for(scan_client.get_messages(scan_target, chunk), timeout=60)
                            by_id = {}
                            if fetched:
                                for fm in fetched:
                                    if fm and not fm.empty:
                                        by_id[fm.id] = fm
                            for cid in chunk:
                                fm = by_id.get(cid)
                                if fm is not None:
                                    meta = _ScanMeta(fm)
                                    msg_cache[cid] = meta
                                    if meta.photo:
                                        scan_photo += 1
                                        mtype = "photo"
                                    elif meta.video:
                                        scan_video += 1
                                        mtype = "video"
                                    elif meta.document:
                                        scan_doc += 1
                                        mtype = "document"
                                    elif getattr(fm, "text", None):
                                        scan_text += 1
                                        mtype = "text"
                                    else:
                                        mtype = "unknown"
                                    scan_log_lines.append(f"{cid}\tVALID\t{mtype}")
                                else:
                                    scan_log_lines.append(f"{cid}\tINVALID\tempty_or_missing")
                            break
                        except FloodWait as e:
                            scan_attempt += 1
                            wait_s = int(e.value) + 1 + (scan_attempt - 1) * 3
                            inter_chunk_delay = min(5.0, inter_chunk_delay + 1.0)
                            logger.warning(f"Scan FloodWait on chunk starting {chunk[0]}: waiting {wait_s}s (retry {scan_attempt}/5, delay={inter_chunk_delay:.1f}s)")
                            if scan_attempt > 5:
                                logger.error(f"Scan FloodWait retries exhausted for chunk starting {chunk[0]}")
                                for cid in chunk:
                                    scan_log_lines.append(f"{cid}\tINVALID\tfetch_error")
                                break
                            try:
                                await status_msg.edit(f"<b>Scan flood wait {wait_s}s</b>\n<b>Found so far:</b> {len(msg_cache)}", parse_mode=enums.ParseMode.HTML)
                                last_scan_edit = time.monotonic()
                            except Exception:
                                pass
                            rem_wait = wait_s
                            while rem_wait > 0 and not batch_temp.IS_BATCH.get(user_id):
                                sleep_s = min(5, rem_wait)
                                await asyncio.sleep(sleep_s)
                                rem_wait -= sleep_s
                        except (asyncio.TimeoutError, TimeoutError):
                            timeout_attempt += 1
                            if timeout_attempt > 3:
                                logger.error(f"Scan timeout retries exhausted for chunk starting {chunk[0]}")
                                for cid in chunk:
                                    scan_log_lines.append(f"{cid}\tINVALID\tfetch_error")
                                break
                            logger.warning(f"Scan timeout on chunk starting {chunk[0]} (retry {timeout_attempt}/3)")
                            await asyncio.sleep(2)
                        except Exception as e:
                            logger.error(f"Bulk fetch failed for chunk starting {chunk[0]}: {e}")
                            for cid in chunk:
                                scan_log_lines.append(f"{cid}\tINVALID\tfetch_error")
                            break
                    if not batch_temp.IS_BATCH.get(user_id) and chunk_idx < total_chunks:
                        rem_delay = inter_chunk_delay
                        while rem_delay > 0 and not batch_temp.IS_BATCH.get(user_id):
                            s_d = min(1.0, rem_delay)
                            await asyncio.sleep(s_d)
                            rem_delay -= s_d
            finally:
                if not scan_owned and orig_scan_threshold is not None:
                    try:
                        scan_client.sleep_threshold = orig_scan_threshold
                    except Exception:
                        pass
                if scan_owned:
                    try:
                        await scan_client.disconnect()
                    except Exception:
                        pass
                    scan_client = client
            if batch_temp.IS_BATCH.get(user_id):
                try:
                    await status_msg.edit("<b>Cancelled during scan.</b>", parse_mode=enums.ParseMode.HTML)
                except Exception:
                    pass
                return
            did_scan = True
            try:
                await status_msg.edit(f"<b>Found {len(msg_cache)} valid messages. Starting...</b>", parse_mode=enums.ParseMode.HTML)
            except Exception:
                pass
            if is_public_link:
                report_slug = datas[3]
                report_name = datas[3]
            else:
                raw_slug = scan_username or channel_title or scan_label
                report_slug = re.sub(r'[\\/:*?"<>|\s]+', '_', str(raw_slug)).strip('_')[:50] or scan_label
                report_name = channel_title if channel_title else scan_label
            txt_path = f"scan_{report_slug}_{fromID}-{toID}.txt"
            try:
                scan_invalid = total_ids - len(msg_cache)
                with open(txt_path, "w", encoding="utf-8") as f:
                    f.write(f"Channel: {channel_title if channel_title else report_name}\nRange: {fromID}-{toID}\n")
                    f.write(f"Valid: {len(msg_cache)} / {total_ids}\n")
                    f.write(f"Photos: {scan_photo}\nVideos: {scan_video}\nDocuments: {scan_doc}\nText: {scan_text}\nInvalid: {scan_invalid}\n\n")
                    f.write("MSG_ID\tSTATUS\tTYPE\n")
                    f.write("\n".join(scan_log_lines))
                scan_log_lines.clear()
                if LOG_CHANNEL:
                    await client.send_document(LOG_CHANNEL, txt_path, caption=f"Scan report: {report_name} ({fromID}-{toID})\nID: {channel_id_label}\nValid: {len(msg_cache)}/{total_ids}\nPhotos: {scan_photo} | Videos: {scan_video} | Docs: {scan_doc}")
            except Exception as e:
                logger.error(f"Failed to send scan report: {e}")
            finally:
                scan_log_lines.clear()
                if os.path.exists(txt_path):
                    try:
                        os.remove(txt_path)
                    except Exception:
                        pass
        acc = None
        limit_hit = False
        priv_copy_enabled = DIRECT_PRIVATE_COPY
        has_custom_opts = False
        try:
            if (
                await db.get_caption(user_id)
                or await db.get_thumbnail(user_id)
                or await db.get_delete_words(user_id)
                or await db.get_replace_words(user_id)
            ):
                has_custom_opts = True
        except Exception:
            has_custom_opts = False

        async def _ensure_acc():
            nonlocal acc, channel_title, restricted_mode
            if acc is not None:
                return acc
            user_data = await db.get_session(user_id)
            if user_data is None:
                await message.reply(
                    "<b>🔒 Authentication Required</b>\n\n"
                    "<i>Access to this content requires login.</i>\n"
                    "<i>Use /login to securely authorize your account.</i>",
                    parse_mode=enums.ParseMode.HTML
                )
                batch_temp.IS_BATCH[user_id] = True
                return None
            try:
                acc = Client(
                    f"saverestricted_{user_id}_{message.id}",
                    session_string=user_data,
                    api_hash=API_HASH,
                    api_id=API_ID,
                    in_memory=True,
                    max_concurrent_transmissions=20
                )
                await acc.connect()
                if is_private_link and channel_id is not None and (not channel_title or priv_copy_enabled):
                    try:
                        chat_obj = await acc.get_chat(channel_id)
                        if not channel_title:
                            channel_title = getattr(chat_obj, "title", None) or getattr(chat_obj, "username", None) or str(channel_id)
                        if getattr(chat_obj, "has_protected_content", False) is True:
                            restricted_mode = True
                    except Exception:
                        pass
                return acc
            except Exception as e:
                batch_temp.IS_BATCH[user_id] = True
                await message.reply(f"<b>❌ Authentication Failed</b>\n\n<i>Your session may have expired. Please /logout and /login again.</i>\n<code>{e}</code>", parse_mode=enums.ParseMode.HTML)
                return None

        try:
            for msgid in range(fromID, toID + 1):
                if batch_temp.IS_BATCH.get(user_id):
                    break

                if is_public_link:
                    username = datas[3]
                    try:
                        dump_chat = await db.get_dump_chat(user_id)
                        destination = dump_chat if dump_chat else message.chat.id
                        dest_label = "dump chat" if dump_chat else "this chat"
                        check_msg = msg_cache.get(msgid)
                        if did_scan:
                            if check_msg is None:
                                continue
                        else:
                            try:
                                check_msg = await client.get_messages(username, msgid)
                                if not check_msg or getattr(check_msg, "empty", False):
                                    continue
                            except FloodWait as fw:
                                rem_fw = int(fw.value) + 1
                                while rem_fw > 0 and not batch_temp.IS_BATCH.get(user_id):
                                    s_fw = min(5, rem_fw)
                                    await asyncio.sleep(s_fw)
                                    rem_fw -= s_fw
                                if batch_temp.IS_BATCH.get(user_id):
                                    break
                                try:
                                    check_msg = await client.get_messages(username, msgid)
                                except Exception:
                                    check_msg = None
                                if not check_msg or getattr(check_msg, "empty", False):
                                    continue
                            except Exception:
                                check_msg = None
                        is_group = bool(check_msg and check_msg.media_group_id)
                        group_key = f"{username}_{check_msg.media_group_id}" if is_group else None
                        if is_group and group_key in processed_groups:
                            continue

                        if await db.check_limit(user_id):
                            limit_hit = True
                            btn = InlineKeyboardMarkup([[InlineKeyboardButton("💎 Upgrade to Premium", callback_data="buy_premium")]])
                            await message.reply_photo(
                                photo=SUBSCRIPTION,
                                caption=script.LIMIT_REACHED,
                                reply_markup=btn,
                                parse_mode=enums.ParseMode.HTML
                            )
                            break

                        if restricted_mode:
                            if await _ensure_acc() is None:
                                return
                            s_total, s_p, s_v, s_d = await handle_restricted_content(client, acc, message, username, msgid, processed_groups=processed_groups)
                            forwarded_count += s_total
                            photo_count += s_p
                            video_count += s_v
                            doc_count += s_d
                            if s_total > 0:
                                try:
                                    await status_msg.edit(
                                        f"<b>Forwarding to {dest_label}...</b>\n"
                                        f"<b>Channel:</b> {channel_title}\n"
                                        f"<b>ID:</b> <code>{channel_id_label}</code>\n"
                                        f"<b>Photos:</b> {photo_count} | <b>Videos:</b> {video_count} | <b>Docs:</b> {doc_count}\n"
                                        f"<b>Sent:</b> {forwarded_count} (msg {msgid})",
                                        parse_mode=enums.ParseMode.HTML
                                    )
                                except Exception:
                                    pass
                            if batch_temp.IS_BATCH.get(user_id):
                                break
                            await asyncio.sleep(0.25)
                            continue

                        max_retries = 5
                        attempt = 0
                        while attempt <= max_retries:
                            if batch_temp.IS_BATCH.get(user_id):
                                break
                            try:
                                if is_group:
                                    await client.copy_media_group(
                                        chat_id=destination,
                                        from_chat_id=username,
                                        message_id=msgid
                                    )
                                    processed_groups.add(group_key)
                                    group_members = None
                                    if scan_client is not None:
                                        try:
                                            group_members = await scan_client.get_media_group(username, msgid)
                                        except Exception:
                                            group_members = None
                                    if not group_members:
                                        group_members = [m for m in msg_cache.values() if m.media_group_id == check_msg.media_group_id]
                                    group_size = len(group_members) if group_members else 1
                                    forwarded_count += group_size
                                    for gm in group_members:
                                        if gm.photo:
                                            photo_count += 1
                                        elif gm.video:
                                            video_count += 1
                                        elif gm.document:
                                            doc_count += 1
                                else:
                                    await client.copy_message(
                                        chat_id=destination,
                                        from_chat_id=username,
                                        message_id=msgid,
                                        reply_to_message_id=message.id if destination == message.chat.id else None
                                    )
                                    forwarded_count += 1
                                    if check_msg:
                                        if check_msg.photo:
                                            photo_count += 1
                                        elif check_msg.video:
                                            video_count += 1
                                        elif check_msg.document:
                                            doc_count += 1
                                await db.add_traffic(user_id)
                                try:
                                    await status_msg.edit(
                                        f"<b>Forwarding to {dest_label}...</b>\n"
                                        f"<b>Channel:</b> {channel_title}\n"
                                        f"<b>ID:</b> <code>{channel_id_label}</code>\n"
                                        f"<b>Photos:</b> {photo_count} | <b>Videos:</b> {video_count} | <b>Docs:</b> {doc_count}\n"
                                        f"<b>Sent:</b> {forwarded_count} (msg {msgid})",
                                        parse_mode=enums.ParseMode.HTML
                                    )
                                except Exception:
                                    pass
                                await asyncio.sleep(0.3)
                                break
                            except ChatForwardsRestricted:
                                logger.info(f"ChatForwardsRestricted on {username} msg {msgid}, switching to download fallback")
                                restricted_mode = True
                                if await _ensure_acc() is None:
                                    return
                                s_total, s_p, s_v, s_d = await handle_restricted_content(client, acc, message, username, msgid, processed_groups=processed_groups)
                                forwarded_count += s_total
                                photo_count += s_p
                                video_count += s_v
                                doc_count += s_d
                                if s_total > 0:
                                    try:
                                        await status_msg.edit(
                                            f"<b>Forwarding to {dest_label}...</b>\n"
                                            f"<b>Channel:</b> {channel_title}\n"
                                            f"<b>ID:</b> <code>{channel_id_label}</code>\n"
                                            f"<b>Photos:</b> {photo_count} | <b>Videos:</b> {video_count} | <b>Docs:</b> {doc_count}\n"
                                            f"<b>Sent:</b> {forwarded_count} (msg {msgid})",
                                            parse_mode=enums.ParseMode.HTML
                                        )
                                    except Exception:
                                        pass
                                await asyncio.sleep(0.25)
                                break
                            except FloodWait as fw:
                                wait_time = int(fw.value) + 2
                                logger.error(f"FloodWait on msg {msgid}: waiting {wait_time}s (attempt {attempt+1}/{max_retries})")
                                try:
                                    await status_msg.edit(
                                        f"<b>Flood wait: pausing {wait_time}s...</b>\n"
                                        f"<b>Channel:</b> {channel_title}\n"
                                        f"<b>ID:</b> <code>{channel_id_label}</code>\n"
                                        f"<b>Sent so far:</b> {forwarded_count}",
                                        parse_mode=enums.ParseMode.HTML
                                    )
                                except Exception:
                                    pass
                                remaining = wait_time
                                while remaining > 0:
                                    if batch_temp.IS_BATCH.get(user_id):
                                        break
                                    sleep_chunk = min(5, remaining)
                                    await asyncio.sleep(sleep_chunk)
                                    remaining -= sleep_chunk
                                if batch_temp.IS_BATCH.get(user_id):
                                    break
                                attempt += 1
                            except Exception as e:
                                logger.error(f"Public link copy failed for msg {msgid}: {e}")
                                break
                        if batch_temp.IS_BATCH.get(user_id):
                            break
                        continue
                    except Exception as e:
                        logger.error(f"Public link copy failed: {e}")
                        pass

                if is_private_link and did_scan:
                    check_msg = msg_cache.get(msgid)
                    if check_msg is None:
                        continue
                    chatid_check = int("-100" + datas[4])
                    if check_msg.media_group_id and f"{chatid_check}_{check_msg.media_group_id}" in processed_groups:
                        continue

                if await db.check_limit(user_id):
                    limit_hit = True
                    btn = InlineKeyboardMarkup([[InlineKeyboardButton("💎 Upgrade to Premium", callback_data="buy_premium")]])
                    await message.reply_photo(
                        photo=SUBSCRIPTION,
                        caption=script.LIMIT_REACHED,
                        reply_markup=btn,
                        parse_mode=enums.ParseMode.HTML
                    )
                    break

                if await _ensure_acc() is None:
                    return

                if batch_temp.IS_BATCH.get(user_id):
                    break
                dump_chat = await db.get_dump_chat(user_id)
                dest_label = "dump chat" if dump_chat else "this chat"
                if is_private_link:
                    chatid = int("-100" + datas[4])
                    s_total, s_p, s_v, s_d = 0, 0, 0, 0
                    did_direct_copy = False
                    if (
                        priv_copy_enabled
                        and not restricted_mode
                        and not has_custom_opts
                        and dump_chat
                        and callable(getattr(acc, "copy_message", None))
                    ):
                        dc_msg = msg_cache.get(msgid) if did_scan else None
                        if dc_msg is None:
                            for _ga in range(2):
                                try:
                                    dc_msg = await acc.get_messages(chatid, msgid)
                                    break
                                except FloodWait as fw:
                                    rem_fw = int(fw.value) + 1
                                    while rem_fw > 0 and not batch_temp.IS_BATCH.get(user_id):
                                        s_fw = min(5, rem_fw)
                                        await asyncio.sleep(s_fw)
                                        rem_fw -= s_fw
                                except Exception as ge:
                                    err_up = str(ge).upper()
                                    if "ID_INVALID" in err_up or "MESSAGE_NOT_FOUND" in err_up:
                                        dc_msg = False
                                    break
                        if dc_msg is False or not dc_msg or getattr(dc_msg, "empty", False):
                            did_direct_copy = True
                        elif getattr(dc_msg, "has_protected_content", False) is True:
                            restricted_mode = True
                        else:
                            is_dc_group = bool(getattr(dc_msg, "media_group_id", None))
                            dc_group_key = f"{chatid}_{dc_msg.media_group_id}" if is_dc_group else None
                            if is_dc_group and dc_group_key in processed_groups:
                                did_direct_copy = True
                            else:
                                for _ca in range(3):
                                    if batch_temp.IS_BATCH.get(user_id):
                                        break
                                    try:
                                        if is_dc_group and callable(getattr(acc, "copy_media_group", None)):
                                            copied_grp = await acc.copy_media_group(
                                                chat_id=dump_chat,
                                                from_chat_id=chatid,
                                                message_id=msgid,
                                            )
                                            processed_groups.add(dc_group_key)
                                            grp_members = None
                                            if callable(getattr(acc, "get_media_group", None)):
                                                try:
                                                    grp_members = await acc.get_media_group(chatid, msgid)
                                                except Exception:
                                                    grp_members = None
                                            if not grp_members:
                                                grp_members = copied_grp if isinstance(copied_grp, list) else [dc_msg]
                                            s_total = len(grp_members)
                                            for gm in grp_members:
                                                if getattr(gm, "photo", None):
                                                    s_p += 1
                                                elif getattr(gm, "video", None):
                                                    s_v += 1
                                                elif getattr(gm, "document", None):
                                                    s_d += 1
                                        else:
                                            await acc.copy_message(
                                                chat_id=dump_chat,
                                                from_chat_id=chatid,
                                                message_id=msgid,
                                            )
                                            s_total = 1
                                            if getattr(dc_msg, "photo", None):
                                                s_p = 1
                                            elif getattr(dc_msg, "video", None):
                                                s_v = 1
                                            elif getattr(dc_msg, "document", None):
                                                s_d = 1
                                        await db.add_traffic(user_id)
                                        did_direct_copy = True
                                        break
                                    except ChatForwardsRestricted:
                                        logger.info(f"Private channel {chatid} is protected, disabling direct copy for batch")
                                        restricted_mode = True
                                        break
                                    except FloodWait as fw:
                                        rem_fw = int(fw.value) + 1
                                        while rem_fw > 0 and not batch_temp.IS_BATCH.get(user_id):
                                            s_fw = min(5, rem_fw)
                                            await asyncio.sleep(s_fw)
                                            rem_fw -= s_fw
                                    except Exception as cp_err:
                                        if "FORWARDS_RESTRICTED" in str(cp_err).upper():
                                            restricted_mode = True
                                        else:
                                            logger.warning(f"Direct copy failed for {chatid} -> {dump_chat}, falling back to download+upload: {cp_err}")
                                            priv_copy_enabled = False
                                        break
                    if not did_direct_copy and not batch_temp.IS_BATCH.get(user_id):
                        s_total, s_p, s_v, s_d = await handle_restricted_content(client, acc, message, chatid, msgid, processed_groups=processed_groups)
                elif is_batch:
                    username = datas[4]
                    s_total, s_p, s_v, s_d = await handle_restricted_content(client, acc, message, username, msgid, processed_groups=processed_groups)
                else:
                    username = datas[3]
                    s_total, s_p, s_v, s_d = await handle_restricted_content(client, acc, message, username, msgid, processed_groups=processed_groups)
                forwarded_count += s_total
                photo_count += s_p
                video_count += s_v
                doc_count += s_d
                if s_total > 0:
                    channel_label = channel_title if channel_title else "N/A"
                    try:
                        await status_msg.edit(
                            f"<b>Forwarding to {dest_label}...</b>\n"
                            f"<b>Channel:</b> {channel_label}\n"
                            f"<b>ID:</b> <code>{channel_id_label}</code>\n"
                            f"<b>Photos:</b> {photo_count} | <b>Videos:</b> {video_count} | <b>Docs:</b> {doc_count}\n"
                            f"<b>Sent:</b> {forwarded_count} (msg {msgid})",
                            parse_mode=enums.ParseMode.HTML
                        )
                    except Exception:
                        pass
                if batch_temp.IS_BATCH.get(user_id):
                    break
                await asyncio.sleep(0.25 if s_total > 0 else 0)
        finally:
            if acc is not None:
                try:
                    await acc.disconnect()
                except Exception:
                    pass
        was_cancelled = batch_temp.IS_BATCH.get(user_id, False)
        try:
            channel_label = channel_title if channel_title else "N/A"
            if limit_hit:
                header = "<b>Batch paused (daily limit reached).</b>"
            elif was_cancelled:
                header = "<b>Batch cancelled.</b>"
            else:
                header = "<b>Batch complete.</b>"
            await status_msg.edit(
                f"{header}\n"
                f"<b>Channel:</b> {channel_label}\n"
                f"<b>ID:</b> <code>{channel_id_label}</code>\n"
                f"<b>Photos:</b> {photo_count}\n"
                f"<b>Videos:</b> {video_count}\n"
                f"<b>Documents:</b> {doc_count}\n"
                f"<b>Total forwarded:</b> {forwarded_count}",
                parse_mode=enums.ParseMode.HTML
            )
        except Exception:
            pass
        batch_temp.IS_BATCH[user_id] = True
async def handle_media_group(client: Client, acc, message: Message, chat_target, first_msg):
    logger.info(f"DEBUG: handle_media_group ENTERED for {chat_target} msg {first_msg.id}")
    user_id = message.from_user.id
    try:
        group_msgs = await acc.get_media_group(chat_target, first_msg.id)
        logger.info(f"DEBUG: get_media_group returned {len(group_msgs)} messages")
    except Exception as e:
        logger.error(f"Failed to fetch media group: {e}")
        try:
            await client.send_message(message.chat.id, f"Failed to fetch album: {e}")
        except Exception:
            pass
        return (0, 0, 0, 0)

    if batch_temp.IS_BATCH.get(user_id):
        return (0, 0, 0, 0)

    smsg = await client.send_message(message.chat.id, "<b>Downloading album...</b>", reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)

    temp_dir = f"downloads/group_{message.id}_{first_msg.media_group_id}"
    if not os.path.exists(temp_dir):
        os.makedirs(temp_dir)

    delete_words = await db.get_delete_words(user_id)
    replace_words = await db.get_replace_words(user_id)

    downloaded_files = []
    caption_text = None
    ordered_items = []
    for idx, gm in enumerate(group_msgs):
        gtype = get_message_type(gm)
        if not gtype or gtype == "Text":
            continue
        if gm.caption and not caption_text:
            caption_text = gm.caption
        ordered_items.append((idx, gm, gtype))

    sem = asyncio.Semaphore(4)

    async def _dl_album_item(idx, gm, gtype):
        async with sem:
            if batch_temp.IS_BATCH.get(user_id):
                raise Exception("Cancelled")
            item_dir = os.path.join(temp_dir, str(idx))
            os.makedirs(item_dir, exist_ok=True)
            fpath = None
            gm_size = 0
            if gtype == "Document":
                gm_size = getattr(gm.document, "file_size", 0) or 0
            elif gtype == "Video":
                gm_size = getattr(gm.video, "file_size", 0) or 0
            elif gtype == "Audio":
                gm_size = getattr(gm.audio, "file_size", 0) or 0
            if not isinstance(gm_size, (int, float)):
                gm_size = 0
            if gtype in ("Document", "Video", "Audio") and gm_size > 2 * 1024 * 1024:
                try:
                    fpath = await parallel_download_media(acc, gm, item_dir, message, progress_type=f"down_{idx}")
                except Exception as pe:
                    if batch_temp.IS_BATCH.get(user_id) or "Cancelled" in str(pe):
                        raise
                    logger.warning(f"Album parallel download fallback: {pe}")
                    fpath = None
            if not fpath:
                dl_target = f"{item_dir}/" if os.path.isdir(item_dir) else f"{temp_dir}/"
                fpath = await acc.download_media(
                    gm,
                    file_name=dl_target,
                    progress=progress,
                    progress_args=[message, f"down_{idx}"]
                )
            if fpath:
                fpath = apply_filename_filters(fpath, delete_words, replace_words)
            thumb_path = None
            if fpath and gtype == "Video" and getattr(gm, "video", None):
                thumbs = getattr(gm.video, "thumbs", None)
                if isinstance(thumbs, (list, tuple)) and len(thumbs) > 0:
                    try:
                        thumb_path = await acc.download_media(thumbs[0].file_id, file_name=f"{item_dir}/thumb.jpg")
                    except Exception:
                        thumb_path = None
            return (idx, gtype, fpath, gm, thumb_path)

    tasks = [asyncio.create_task(_dl_album_item(idx, gm, gtype)) for idx, gm, gtype in ordered_items]
    results = []
    try:
        results = await asyncio.gather(*tasks, return_exceptions=True)
    finally:
        for t in tasks:
            if not t.done():
                t.cancel()

    for res in results:
        if isinstance(res, Exception):
            if batch_temp.IS_BATCH.get(user_id) or "Cancelled" in str(res):
                if os.path.exists(temp_dir):
                    shutil.rmtree(temp_dir)
                try:
                    await smsg.edit("❌ **Task Cancelled**")
                except Exception:
                    pass
                return (0, 0, 0, 0)
            logger.error(f"Failed to download group item: {res}")
        elif res and res[2]:
            downloaded_files.append(res)

    downloaded_files.sort(key=lambda x: x[0])

    if batch_temp.IS_BATCH.get(user_id):
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        try:
            await smsg.edit("❌ **Task Cancelled**")
        except Exception:
            pass
        return (0, 0, 0, 0)

    if not downloaded_files:
        await smsg.edit("Album had no downloadable media.")
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        return (0, 0, 0, 0)

    if caption_text:
        caption_text = apply_word_filters(caption_text, delete_words, replace_words)

    typed_media = []
    p_cnt = 0
    v_cnt = 0
    d_cnt = 0
    for i, (_, gtype, fpath, gm, thumb_path) in enumerate(downloaded_files):
        cap = caption_text if (i == 0 and caption_text) else None
        if gtype == "Photo":
            typed_media.append(("pv", InputMediaPhoto(fpath, caption=cap), gtype, fpath, cap, gm, thumb_path))
            p_cnt += 1
        elif gtype == "Video":
            vid_obj = getattr(gm, "video", None)
            dur = getattr(vid_obj, "duration", 0)
            wid = getattr(vid_obj, "width", 0)
            hgt = getattr(vid_obj, "height", 0)
            vid_kwargs = {"caption": cap}
            if isinstance(dur, int) and dur > 0:
                vid_kwargs["duration"] = dur
            if isinstance(wid, int) and wid > 0:
                vid_kwargs["width"] = wid
            if isinstance(hgt, int) and hgt > 0:
                vid_kwargs["height"] = hgt
            if thumb_path and isinstance(thumb_path, str):
                vid_kwargs["thumb"] = thumb_path
            typed_media.append(("pv", InputMediaVideo(fpath, **vid_kwargs), gtype, fpath, cap, gm, thumb_path))
            v_cnt += 1
        elif gtype == "Document":
            typed_media.append(("doc", InputMediaDocument(fpath, caption=cap), gtype, fpath, cap, gm, thumb_path))
            d_cnt += 1

    if not typed_media:
        await smsg.edit("Album had no supported media.")
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        return (0, 0, 0, 0)

    batches = []
    cur_batch = []
    cur_kind = None
    for item in typed_media:
        kind = item[0]
        if cur_batch and (cur_kind != kind or len(cur_batch) >= 10):
            batches.append(cur_batch)
            cur_batch = []
        cur_batch.append(item)
        cur_kind = kind
    if cur_batch:
        batches.append(cur_batch)

    dump_chat = await db.get_dump_chat(user_id)
    destination = dump_chat if dump_chat else message.chat.id
    reply_to = None if dump_chat else message.id

    ensure_parallel_upload(client)
    try:
        await smsg.edit(f"<b>⬆️ Uploading album ({len(downloaded_files)} items)...</b>", parse_mode=enums.ParseMode.HTML)
    except Exception:
        pass

    sent_total = 0
    try:
        for b_idx, batch in enumerate(batches):
            if batch_temp.IS_BATCH.get(user_id):
                break
            media_objs = [it[1] for it in batch]
            b_reply = reply_to if b_idx == 0 else None
            sent_chunk = None
            for fw_try in range(3):
                try:
                    sent_chunk = await client.send_media_group(destination, media_objs, reply_to_message_id=b_reply)
                    break
                except FloodWait as fw:
                    rem_fw = int(fw.value) + 1
                    while rem_fw > 0 and not batch_temp.IS_BATCH.get(user_id):
                        s_fw = min(5, rem_fw)
                        await asyncio.sleep(s_fw)
                        rem_fw -= s_fw
                    if batch_temp.IS_BATCH.get(user_id):
                        break
                except Exception as mg_err:
                    if len(batch) == 1:
                        _, _, one_type, one_path, one_cap, one_gm, one_thumb = batch[0]
                        if one_type == "Photo":
                            await client.send_photo(destination, one_path, caption=one_cap or "", reply_to_message_id=b_reply)
                            sent_chunk = [one_gm]
                            break
                        elif one_type == "Video":
                            vo = getattr(one_gm, "video", None)
                            await client.send_video(
                                destination,
                                one_path,
                                duration=getattr(vo, "duration", 0) if isinstance(getattr(vo, "duration", 0), int) else 0,
                                width=getattr(vo, "width", 0) if isinstance(getattr(vo, "width", 0), int) else 0,
                                height=getattr(vo, "height", 0) if isinstance(getattr(vo, "height", 0), int) else 0,
                                thumb=one_thumb,
                                caption=one_cap or "",
                                reply_to_message_id=b_reply,
                            )
                            sent_chunk = [one_gm]
                            break
                        elif one_type == "Document":
                            await client.send_document(destination, one_path, caption=one_cap or "", reply_to_message_id=b_reply)
                            sent_chunk = [one_gm]
                            break
                    raise mg_err
            if sent_chunk:
                sent_total += len(sent_chunk)
    except Exception as e:
        await smsg.edit(f"Album upload failed: {e}")
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        return (0, 0, 0, 0)

    if sent_total > 0:
        await db.add_traffic(user_id)

    try:
        await smsg.delete()
    except Exception:
        pass
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
    return (sent_total, p_cnt, v_cnt, d_cnt)


async def handle_restricted_content(client: Client, acc, message: Message, chat_target, msgid, processed_groups=None):
    user_id = message.from_user.id
    if batch_temp.IS_BATCH.get(user_id):
        return (0, 0, 0, 0)
    try:
        msg: Message = await acc.get_messages(chat_target, msgid)
    except Exception as e:
        err_up = str(e).upper()
        if "ID_INVALID" in err_up or "MESSAGE_NOT_FOUND" in err_up:
            logger.debug(f"Skipping non-existent message {msgid}: {e}")
            return (0, 0, 0, 0)
        logger.error(f"Error fetching message: {e}")
        try:
            await client.send_message(message.chat.id, f"Failed to fetch message {msgid}: {e}")
        except Exception:
            pass
        return (0, 0, 0, 0)
    if batch_temp.IS_BATCH.get(user_id):
        return (0, 0, 0, 0)
    if not msg or getattr(msg, "empty", False):
        logger.debug(f"Skipping empty or missing message {msgid}")
        return (0, 0, 0, 0)

    logger.info(f"DEBUG: msg_id={msg.id} media_group_id={msg.media_group_id}")
    if msg.media_group_id:
        logger.info(f"DEBUG: Detected album, group_id={msg.media_group_id}")
        group_set = processed_groups if processed_groups is not None else batch_temp.PROCESSED_GROUPS
        group_key = f"{chat_target}_{msg.media_group_id}"
        if group_key in group_set:
            logger.info(f"DEBUG: Group {group_key} already processed, skipping")
            return (0, 0, 0, 0)
        group_set.add(group_key)
        logger.info(f"DEBUG: Calling handle_media_group for {group_key}")
        res = await handle_media_group(client, acc, message, chat_target, msg)
        logger.info(f"DEBUG: handle_media_group returned")
        return res
   
    msg_type = get_message_type(msg)
    if not msg_type:
        return (0, 0, 0, 0)
    file_size = 0
    if msg_type == "Document": file_size = msg.document.file_size
    elif msg_type == "Video": file_size = msg.video.file_size
    elif msg_type == "Audio": file_size = msg.audio.file_size
   
    if file_size > FREE_LIMIT_SIZE:
        if not await db.check_premium(user_id):
            btn = InlineKeyboardMarkup([[InlineKeyboardButton("💎 Upgrade to Premium", callback_data="buy_premium")]])
            await client.send_message(
                message.chat.id,
                script.SIZE_LIMIT,
                reply_markup=btn,
                parse_mode=enums.ParseMode.HTML
            )
            return (0, 0, 0, 0)
    if msg_type == "Text":
        try:
            delete_words = await db.get_delete_words(user_id)
            replace_words = await db.get_replace_words(user_id)
            filtered_text = apply_word_filters(msg.text, delete_words, replace_words)
            if filtered_text == msg.text:
                await client.send_message(message.chat.id, msg.text, entities=msg.entities, parse_mode=enums.ParseMode.HTML)
            else:
                await client.send_message(message.chat.id, filtered_text, parse_mode=enums.ParseMode.HTML)
            await db.add_traffic(user_id)
            return (1, 0, 0, 0)
        except Exception:
            return (0, 0, 0, 0)
    if batch_temp.IS_BATCH.get(user_id):
        return (0, 0, 0, 0)
    smsg = await client.send_message(message.chat.id, '<b>⬇️ Starting Download...</b>', reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)
   
    temp_dir = f"downloads/{message.id}"
    if not os.path.exists(temp_dir): os.makedirs(temp_dir)
    down_key = f'{message.id}down'
    down_task = asyncio.create_task(downstatus(client, down_key, smsg, message.chat.id, user_id=user_id))
    file = None
    down_cancelled = False
    down_failed = False
    try:
        if msg_type in ("Document", "Video", "Audio") and file_size > 2 * 1024 * 1024:
            try:
                file = await parallel_download_media(acc, msg, temp_dir, message)
            except Exception as pe:
                if batch_temp.IS_BATCH.get(user_id) or "Cancelled" in str(pe):
                    raise
                logger.warning(f"Parallel download unavailable, falling back to download_media: {pe}")
                file = None
        if not file and not batch_temp.IS_BATCH.get(user_id):
            file = await acc.download_media(
                msg,
                file_name=f"{temp_dir}/",
                progress=progress,
                progress_args=[message, "down"]
            )
    except Exception as e:
        if batch_temp.IS_BATCH.get(user_id) or "Cancelled" in str(e):
            down_cancelled = True
        else:
            down_failed = True
    finally:
        down_task.cancel()
        try:
            await down_task
        except asyncio.CancelledError:
            pass
        clear_progress_state(message, "down")
    if down_cancelled or batch_temp.IS_BATCH.get(user_id):
        if os.path.exists(temp_dir): shutil.rmtree(temp_dir)
        try:
            await smsg.edit("❌ **Task Cancelled**")
        except Exception:
            pass
        return (0, 0, 0, 0)
    if down_failed or not file:
        if os.path.exists(temp_dir): shutil.rmtree(temp_dir)
        try:
            await smsg.delete()
        except Exception:
            pass
        return (0, 0, 0, 0)

    try:
        await smsg.edit('<b>⬆️ Starting Upload...</b>', parse_mode=enums.ParseMode.HTML)
    except Exception:
        pass
    ensure_parallel_upload(client)
    up_key = f'{message.id}up'
    up_task = asyncio.create_task(upstatus(client, up_key, smsg, message.chat.id, user_id=user_id))
    upload_cancelled = False
    upload_error = None
    sent_msg = None
    try:
        ph_path = None
        thumb_id = await db.get_thumbnail(user_id)
       
        if thumb_id:
            try:
                ph_path = await client.download_media(thumb_id, file_name=f"{temp_dir}/custom_thumb.jpg")
            except Exception as e:
                logger.error(f"Failed to download custom thumb: {e}")
        if not ph_path:
            try:
                if msg_type == "Video" and msg.video.thumbs:
                    ph_path = await acc.download_media(msg.video.thumbs[0].file_id, file_name=f"{temp_dir}/thumb.jpg")
                elif msg_type == "Document" and msg.document.thumbs:
                    ph_path = await acc.download_media(msg.document.thumbs[0].file_id, file_name=f"{temp_dir}/thumb.jpg")
            except Exception:
                pass
        if batch_temp.IS_BATCH.get(user_id):
            upload_cancelled = True
        else:
            delete_words = await db.get_delete_words(user_id)
            replace_words = await db.get_replace_words(user_id)
            file = apply_filename_filters(file, delete_words, replace_words)
            custom_caption = await db.get_caption(user_id)
            if custom_caption:
                final_caption = custom_caption.replace("{filename}", os.path.basename(file)).replace("{size}", humanbytes(file_size))
            else:
                final_caption = msg.caption if msg.caption else ""
            final_caption = apply_word_filters(final_caption, delete_words, replace_words)
            dump_chat = await db.get_dump_chat(user_id)
            destination = dump_chat if dump_chat else message.chat.id
            if msg_type == "Document":
                sent_msg = await client.send_document(destination, file, thumb=ph_path, caption=final_caption, progress=progress, progress_args=[message, "up"])
            elif msg_type == "Video":
                sent_msg = await client.send_video(destination, file, duration=msg.video.duration, width=msg.video.width, height=msg.video.height, thumb=ph_path, caption=final_caption, progress=progress, progress_args=[message, "up"])
            elif msg_type == "Audio":
                sent_msg = await client.send_audio(destination, file, thumb=ph_path, caption=final_caption, progress=progress, progress_args=[message, "up"])
            elif msg_type == "Photo":
                sent_msg = await client.send_photo(destination, file, caption=final_caption)
    except Exception as e:
        if batch_temp.IS_BATCH.get(user_id) or "Cancelled" in str(e):
            upload_cancelled = True
        else:
            upload_error = e
    finally:
        up_task.cancel()
        try:
            await up_task
        except asyncio.CancelledError:
            pass
        clear_progress_state(message, "up")
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
    if upload_cancelled or batch_temp.IS_BATCH.get(user_id):
        try:
            await smsg.edit("❌ **Task Cancelled**")
        except Exception:
            pass
        return (0, 0, 0, 0)
    if upload_error is not None:
        try:
            await smsg.edit(f"Upload Failed: {upload_error}")
        except Exception:
            pass
        return (0, 0, 0, 0)
    if sent_msg is not None:
        await db.add_traffic(user_id)
    try:
        await client.delete_messages(message.chat.id, [smsg.id])
    except Exception:
        pass
    if sent_msg is None:
        return (0, 0, 0, 0)
    return (
        1,
        1 if msg_type == "Photo" else 0,
        1 if msg_type == "Video" else 0,
        1 if msg_type == "Document" else 0,
    )
@Client.on_callback_query()
async def button_callbacks(client: Client, callback_query: CallbackQuery):
    data = callback_query.data
    message = callback_query.message
    if not message: return
   # --- DEVELOPER INFO ---
    if data == "dev_info":
        await callback_query.answer(
            text=dev_text,
            show_alert=True
        )
    elif data == "channels_info":
        await callback_query.answer(
            text=channels_text,
            show_alert=True
        )
    elif data == "settings_btn":
        await settings_panel(client, callback_query)
    elif data == "buy_premium":
        buttons = [
            [InlineKeyboardButton("📸 Send Payment Proof", url="https://t.me/DmOwner")],
            [InlineKeyboardButton("⬅️ Back to Home", callback_data="start_btn")]
        ]
        await client.edit_message_media(
            chat_id=message.chat.id,
            message_id=message.id,
            media=InputMediaPhoto(
                media=SUBSCRIPTION,
                caption=script.PREMIUM_TEXT.format(UPI_ID, QR_CODE)
            ),
            reply_markup=InlineKeyboardMarkup(buttons)
        )
    elif data == "help_btn":
        buttons = [[InlineKeyboardButton("⬅️ Back to Home", callback_data="start_btn")]]
        await client.edit_message_caption(
            chat_id=message.chat.id,
            message_id=message.id,
            caption=script.HELP_TXT,
            reply_markup=InlineKeyboardMarkup(buttons),
            parse_mode=enums.ParseMode.HTML
        )
  
    elif data == "about_btn":
        buttons = [[InlineKeyboardButton("⬅️ Back to Home", callback_data="start_btn")]]
        await client.edit_message_caption(
            chat_id=message.chat.id,
            message_id=message.id,
            caption=script.ABOUT_TXT,
            reply_markup=InlineKeyboardMarkup(buttons),
            parse_mode=enums.ParseMode.HTML
        )
    elif data == "start_btn":
        bot = await client.get_me()
        apis = ["https://api.waifu.pics/sfw/waifu", "https://nekos.life/api/v2/img/waifu"]
        api_url = random.choice(apis)
        try:
            response = await asyncio.to_thread(requests.get, api_url, timeout=5)
            response.raise_for_status()
            photo_url = response.json()["url"]
        except Exception as e:
            logger.error(f"Failed to fetch image from API: {e}")
            photo_url = "https://i.postimg.cc/cC7txyhz/15.png"
        buttons = [
            [
                InlineKeyboardButton("💎 Buy Premium", callback_data="buy_premium"),
                InlineKeyboardButton("🆘 Help & Guide", callback_data="help_btn")
            ],
            [
                InlineKeyboardButton("⚙️ Settings Panel", callback_data="settings_btn"),
                InlineKeyboardButton("ℹ️ About Bot", callback_data="about_btn")
            ],
            [
                InlineKeyboardButton('📢 Channels', callback_data="channels_info"),
                InlineKeyboardButton('👨‍💻 Developers', callback_data="dev_info")
            ]
        ]
        await client.edit_message_media(
            chat_id=message.chat.id,
            message_id=message.id,
            media=InputMediaPhoto(
                media=photo_url,
                caption=script.START_TXT.format(callback_query.from_user.mention, bot.username, bot.first_name)
            ),
            reply_markup=InlineKeyboardMarkup(buttons)
        )
    elif data == "close_btn":
        await message.delete()
    elif data in ["cmd_list_btn", "user_stats_btn", "dump_chat_btn", "thumb_btn", "caption_btn"]:
        pass
    await callback_query.answer()
