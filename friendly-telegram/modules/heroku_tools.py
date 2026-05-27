# Heroku Tools Module for Friendly-Telegram
# Ported from Heroku Userbot - Premium features

import logging
import asyncio
import platform
import sys

from telethon.tl.types import Message

from .. import loader, utils, version

logger = logging.getLogger(__name__)


@loader.tds
class HerokuTools(loader.Module):
    """Heroku premium tools and system info"""

    strings = {
        "name": "HerokuTools",
        "loading": "🔄 <b>Loading...</b>",
        "sysinfo": "💻 <b>System Info:</b>\n\n"
        "▫️ <b>OS:</b> <code>{}</code>\n"
        "▫️ <b>Python:</b> <code>{}</code>\n"
        "▫️ <b>Uptime:</b> <code>{}</code>",
    }

    @loader.command()
    async def hsysinfo(self, message):
        """Show system information (Heroku style)"""
        await message.edit(self.strings("loading"))
        
        try:
            import psutil
            uptime_seconds = int(asyncio.get_event_loop().time() - psutil.boot_time())
            uptime_str = f"{uptime_seconds // 3600}h {(uptime_seconds % 3600) // 60}m"
        except:
            uptime_str = "N/A"
        
        os_info = f"{sys.platform} ({platform.machine()})"
        py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
        
        await message.edit(
            self.strings("sysinfo").format(os_info, py_ver, uptime_str)
        )

    @loader.command()
    async def hping(self, message):
        """Ping the server"""
        start = asyncio.get_event_loop().time()
        msg = await message.edit("🏓 <b>Pong!</b>")
        end = asyncio.get_event_loop().time()
        ping = round((end - start) * 1000, 2)
        await msg.edit(f"🏓 <b>Pong!</b> <code>{ping}ms</code>")

    @loader.command()
    async def hcalc(self, message):
        """Calculate expression (Heroku-style eval)"""
        args = utils.get_args_raw(message)
        if not args:
            await message.edit("🚫 <b>Provide expression</b>")
            return
        
        try:
            from meval import meval
            result = await meval(args)
            await message.edit(f"🧮 <b>Result:</b> <code>{result}</code>")
        except Exception as e:
            await message.edit(f"❌ <b>Error:</b> <code>{e}</code>")

    @loader.command()
    async def hempty(self, message):
        """Delete all files in loaded_modules directory"""
        import os
        import shutil
        
        modules_dir = utils.get_base_dir() + "/loaded_modules"
        if os.path.exists(modules_dir):
            shutil.rmtree(modules_dir)
            os.makedirs(modules_dir)
            await message.edit("✅ <b>Loaded modules directory cleared</b>")
        else:
            await message.edit("🚫 <b>No loaded modules directory found</b>")
