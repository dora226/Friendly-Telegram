# Heroku Visual Banner for Friendly-Telegram
# Ported from Heroku Userbot

import logging
import os

from telethon.tl.types import Message

from .. import loader, utils

logger = logging.getLogger(__name__)

BANNER_PATH = os.path.join(utils.get_base_dir(), "..", "assets", "banner.txt")


@loader.tds
class HerokuBanner(loader.Module):
    """Heroku-style visual banner"""

    strings = {
        "name": "HerokuBanner",
        "banner": "🎨 <b>Heroku Visual pack loaded!</b>\n"
                 "Use <code>.hbanner</code> to show the banner",
    }

    async def client_ready(self, client, db):
        logger.info("Heroku Visual pack initialized")

    @loader.command()
    async def hbanner(self, message):
        """Display the Heroku ASCII banner"""
        try:
            if os.path.exists(BANNER_PATH):
                with open(BANNER_PATH, "r") as f:
                    banner = f.read()
                await message.edit(f"<pre>{banner}</pre>")
            else:
                await message.edit(
                    "🎨 <b>Heroku Banner</b>\n"
                    "▫️ Visual style inspired by Heroku Userbot\n"
                    "▫️ Premium emoji support: ✅\n"
                    "▫️ Inline enhancements: ✅"
                )
        except Exception as e:
            logger.exception("Error displaying banner")
            await message.edit("🚫 <b>Error displaying banner</b>")

    @loader.command()
    async def hversion(self, message):
        """Show Heroku integration version"""
        await message.edit(
            "🎨 <b>Heroku Integration for FTG</b>\n\n"
            "▫️ <b>Presets:</b> ✅ Premium module packs\n"
            "▫️ <b>Inline:</b> ✅ Bot management\n"
            "▫️ <b>Loops:</b> ✅ Background tasks\n"
            "▫️ <b>Emoji:</b> ✅ Grapheme support\n"
            "▫️ <b>Visual:</b> ✅ Heroku-style UI\n\n"
            "Ported from @coddrago/Heroku"
        )
