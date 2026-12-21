import os
from io import BytesIO

import aiofiles
import aiohttp

from config import BOT_NAME
from logs import logger

from .tools import Tools


class QuotlyException(Exception):
    pass


class Quotly:
    GAMBAR_KONTOL = """
⣠⡶⠚⠛⠲⢄⡀
⣼⠁ ⠀⠀⠀ ⠳⢤⣄
⢿⠀⢧⡀⠀⠀⠀⠀⠀⢈⡇
⠈⠳⣼⡙⠒⠶⠶⠖⠚⠉⠳⣄
⠀⠀⠈⣇⠀⠀⠀⠀⠀⠀⠀⠈⠳⣄
⠀⠀⠀⠘⣆ ⠀⠀⠀⠀ ⠀⠈⠓⢦⣀
⠀⠀⠀⠀⠈⢳⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠲⢤
⠀⠀⠀⠀⠀⠀⠙⢦⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢧
⠀⠀⠀⠀⠀⠀⠀⡴⠋⠓⠦⣤⡀⠀⠀⠀⠀⠀⠀⠀⠈⣇
⠀⠀⠀⠀⠀⠀⣸⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡄
⠀⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡇
⠀⠀⠀⠀⠀⠀⢹⡄⠀⠀⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠃
⠀⠀⠀⠀⠀⠀⠀⠙⢦⣀⣳⡀⠀⠀⠀⠀⠀⠀⠀⠀⣰⠏
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠛⢦⣀⣀⣀⣀⣠⡴⠚⠉
"""

    GAMBAR_TITIT = """
😋😋
😋😋😋
  😋😋😋
    😋😋😋
     😋😋😋
       😋😋😋
        😋😋😋
         😋😋😋
          😋😋😋
          😋😋😋
      😋😋😋😋
 😋😋😋😋😋😋
 😋😋😋  😋😋😋
    😋😋       😋😋
"""
    colors = [
        "White",
        "Navy",
        "DarkBlue",
        "MediumBlue",
        "Blue",
        "DarkGreen",
        "Green",
        "Teal",
        "DarkCyan",
        "DeepSkyBlue",
        "DarkTurquoise",
        "MediumSpringGreen",
        "Lime",
        "SpringGreen",
        "Aqua",
        "Cyan",
        "MidnightBlue",
        "DodgerBlue",
        "LightSeaGreen",
        "ForestGreen",
        "SeaGreen",
        "DarkSlateGray",
        "DarkSlateGrey",
        "LimeGreen",
        "MediumSeaGreen",
        "Turquoise",
        "RoyalBlue",
        "SteelBlue",
        "DarkSlateBlue",
        "MediumTurquoise",
        "Indigo  ",
        "DarkOliveGreen",
        "CadetBlue",
        "CornflowerBlue",
        "RebeccaPurple",
        "MediumAquaMarine",
        "DimGray",
        "DimGrey",
        "SlateBlue",
        "OliveDrab",
        "SlateGray",
        "SlateGrey",
        "LightSlateGray",
        "LightSlateGrey",
        "MediumSlateBlue",
        "LawnGreen",
        "Chartreuse",
        "Aquamarine",
        "Maroon",
        "Purple",
        "Olive",
        "Gray",
        "Grey",
        "SkyBlue",
        "LightSkyBlue",
        "BlueViolet",
        "DarkRed",
        "DarkMagenta",
        "SaddleBrown",
        "DarkSeaGreen",
        "LightGreen",
        "MediumPurple",
        "DarkViolet",
        "PaleGreen",
        "DarkOrchid",
        "YellowGreen",
        "Sienna",
        "Brown",
        "DarkGray",
        "DarkGrey",
        "LightBlue",
        "GreenYellow",
        "PaleTurquoise",
        "LightSteelBlue",
        "PowderBlue",
        "FireBrick",
        "DarkGoldenRod",
        "MediumOrchid",
        "RosyBrown",
        "DarkKhaki",
        "Silver",
        "MediumVioletRed",
        "IndianRed ",
        "Peru",
        "Chocolate",
        "Tan",
        "LightGray",
        "LightGrey",
        "Thistle",
        "Orchid",
        "GoldenRod",
        "PaleVioletRed",
        "Crimson",
        "Gainsboro",
        "Plum",
        "BurlyWood",
        "LightCyan",
        "Lavender",
        "DarkSalmon",
        "Violet",
        "PaleGoldenRod",
        "LightCoral",
        "Khaki",
        "AliceBlue",
        "HoneyDew",
        "Azure",
        "SandyBrown",
        "Wheat",
        "Beige",
        "WhiteSmoke",
        "MintCream",
        "GhostWhite",
        "Salmon",
        "AntiqueWhite",
        "Linen",
        "LightGoldenRodYellow",
        "OldLace",
        "Red",
        "Fuchsia",
        "Magenta",
        "DeepPink",
        "OrangeRed",
        "Tomato",
        "HotPink",
        "Coral",
        "DarkOrange",
        "LightSalmon",
        "Orange",
        "LightPink",
        "Pink",
        "Gold",
        "PeachPuff",
        "NavajoWhite",
        "Moccasin",
        "Bisque",
        "MistyRose",
        "BlanchedAlmond",
        "PapayaWhip",
        "LavenderBlush",
        "SeaShell",
        "Cornsilk",
        "LemonChiffon",
        "FloralWhite",
        "Snow",
        "Yellow",
        "LightYellow",
        "Ivory",
        "Black",
    ]

    def parse_reply_info(replied):
        if not replied:
            return {}
        name = "Unknown"
        emoji_status = None
        chat_id = None

        if replied.from_user:
            chat_id = replied.from_user.id
            name = replied.from_user.first_name
            if replied.from_user.last_name:
                name += f" {replied.from_user.last_name}"
            if getattr(replied.from_user, "emoji_status"):
                emoji_status = str(replied.from_user.emoji_status.custom_emoji_id)

        elif replied.sender_chat:
            chat_id = replied.sender_chat.id
            name = replied.sender_chat.title

        return {
            "chatId": chat_id,
            "entities": Tools.get_msg_entities(replied),
            "name": name,
            "text": replied.text or replied.caption or "",
            "emoji_status": emoji_status,
        }

    async def forward_info(reply):
        if reply.forward_from_chat:
            sid = reply.forward_from_chat.id
            title = reply.forward_from_chat.title
            name = title
        elif reply.forward_from:
            sid = reply.forward_from.id
            try:
                try:
                    name = first_name = reply.forward_from.first_name
                except TypeError:
                    name = "Unknown"
                if reply.forward_from.last_name:
                    last_name = reply.forward_from.last_name
                    name = f"{first_name} {last_name}"
            except AttributeError:
                pass
            title = name
        elif reply.forward_sender_name:
            title = name = sender_name = reply.forward_sender_name
            sid = 0
        elif reply.sender_chat:
            title = name = reply.sender_chat.title
            sid = reply.sender_chat.id
        elif reply.from_user:
            try:
                sid = reply.from_user.id
                try:
                    name = first_name = reply.from_user.first_name
                except TypeError:
                    name = "Unknown"
                if reply.from_user.last_name:
                    last_name = reply.from_user.last_name
                    name = f"{first_name} {last_name}"
            except AttributeError:
                pass
            title = name
        return sid, title, name

    async def t_or_c(message):
        if message.text:
            return message.text
        elif message.caption:
            return message.caption
        else:
            return ""

    async def get_emoji(message):
        if getattr(message.from_user, "emoji_status"):
            emoji_status = str(message.from_user.emoji_status.custom_emoji_id)
        else:
            emoji_status = ""
        return emoji_status

    @staticmethod
    async def upload_avatar(raw: bytes) -> str | None:
        """Upload avatar ke imgbb, balikin direct image URL.

        quote.yuri.ly tidak merender avatar dari data-URL base64 — hanya
        `photo.url` http(s) yang benar-benar di-fetch. Jadi avatar harus
        di-host dulu. Return None kalau gagal (quote tetap jadi).
        """
        try:
            files = {"source": ("avatar.jpg", raw, "image/jpeg")}
            data = {"type": "file", "action": "upload"}
            headers = {
                "origin": "https://imgbb.com",
                "referer": "https://imgbb.com/upload",
            }
            r = await Tools.fetch.post(
                "https://imgbb.com/json", files=files, data=data, headers=headers
            )
            return (r.json().get("image") or {}).get("url") or None
        except Exception:
            return None

    @staticmethod
    async def avatar_dict(client, uid) -> dict | None:
        """Ambil foto profil user -> upload imgbb -> `{"url": ...}`.

        Rawan: hasil `get_chat_photos` beda tiap versi kurigram. Pyrogram lama
        memberi `ChatPhoto` yang TIDAK punya `.file_id` (hanya `big_file_id`),
        jadi `download_media(photo)` melempar AttributeError yang tertelan
        `except` dan avatar selalu kosong tanpa jejak. Di sini file id diambil
        sebagai string lebih dulu — didukung semua versi.
        """
        try:
            photo = None
            async for item in client.get_chat_photos(uid, limit=1):
                photo = item
                break
            if photo is None:
                logger.info(f"avatar: no profile photo uid={uid}")
                return None

            file_id = (
                getattr(photo, "big_file_id", None)
                or getattr(photo, "file_id", None)
                or getattr(photo, "small_file_id", None)
            )
            if not file_id:
                logger.warning(
                    f"avatar: photo without file_id uid={uid} type={type(photo).__name__}"
                )
                return None

            raw = await client.download_media(file_id, in_memory=True)
            if not raw:
                logger.warning(f"avatar: download_media None uid={uid}")
                return None
            data = raw.getvalue() if hasattr(raw, "getvalue") else bytes(raw)
            if not data:
                logger.warning(f"avatar: empty bytes uid={uid}")
                return None

            url = await Quotly.upload_avatar(data)
            logger.info(f"avatar: uid={uid} bytes={len(data)} url={url}")
            return {"url": url} if url else None
        except Exception as e:
            logger.warning(f"avatar: failed uid={uid} {type(e).__name__}: {e}")
            return None

    @staticmethod
    async def attach_avatars(client, payload) -> None:
        """Isi `from.photo.url` tiap pesan dengan avatar user yang di-host.

        Payload userbot sebelumnya cuma set `avatar: True` tanpa `photo`,
        jadi quote.yuri.ly merender avatar inisial huruf. Fungsi ini ambil foto
        profil tiap pengirim dari Telegram, upload ke imgbb, lalu tempel
        URL-nya. Gagal ambil/upload = biarkan kosong (avatar inisial).
        """
        cache: dict[int, str | None] = {}
        for msg in payload.get("messages", []):
            sender = msg.get("from") or {}
            uid = sender.get("id")
            if not uid:
                continue
            if uid not in cache:
                photo = await Quotly.avatar_dict(client, uid)
                cache[uid] = photo["url"] if photo else None
            if cache[uid]:
                sender["photo"] = {"url": cache[uid]}

    async def quotly(payload):
        r = await Tools.fetch.post(
            "https://quote.yuri.ly/generate.png", json=payload
        )

        if not r.is_error:
            return r.read()
        else:
            raise QuotlyException(r.json())

    @staticmethod
    async def make_carbonara(
        code: str, bg_color: str, theme: str, language: str
    ) -> BytesIO:
        url = "https://carbonara.solopov.dev/api/cook"
        json_data = {
            "code": code,
            "paddingVertical": "56px",
            "paddingHorizontal": "56px",
            "backgroundMode": "color",
            "backgroundColor": bg_color,
            "theme": theme,
            "language": language,
            "fontFamily": "Cascadia Code",
            "fontSize": "14px",
            "windowControls": True,
            "widthAdjustment": True,
            "lineNumbers": True,
            "firstLineNumber": 1,
            "name": f"{BOT_NAME}-Carbon",
        }

        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=json_data) as resp:
                return BytesIO(await resp.read())

    @staticmethod
    async def get_message_content(message):
        if message.text:
            return message.text, "text"
        elif message.document:
            doc = await message.download()
            async with aiofiles.open(doc, mode="r") as f:
                content = await f.read()
            os.remove(doc)
            return content, "document"
        return None, None






