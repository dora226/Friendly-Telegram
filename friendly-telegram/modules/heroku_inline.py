# Heroku Inline Visual Module for Friendly-Telegram
# Ported from Heroku Userbot

import re
import string
import random
import logging

from telethon.tl.types import Message
from telethon.errors.rpcerrorlist import YouBlockedUserError
from telethon.tl.functions.contacts import UnblockRequest

from .. import loader, utils

logger = logging.getLogger(__name__)


@loader.tds
class HerokuInline(loader.Module):
    """Heroku-style inline visuals and bot management"""

    strings = {
        "name": "HerokuInline",
        "bot_username_invalid": "🚫 <b>Invalid bot username</b>",
        "bot_username_occupied": "🚫 <b>Bot username is already taken</b>",
        "bot_updated": "✅ <b>Bot settings updated</b>",
        "token_invalid": "🚫 <b>Invalid bot token format</b>",
        "no_bot": "🚫 <b>No bot configured</b>",
        "current_bot": "🤖 <b>Current bot:</b> <code>@{}</code>",
    }

    @loader.command()
    async def hsetbot(self, message):
        """Set custom inline bot username"""
        args = utils.get_args_raw(message).strip("@")

        if not args:
            current = self._db.get("friendly-telegram", "bot_username", None)
            if current:
                await message.edit(self.strings("current_bot").format(current))
            else:
                await message.edit(self.strings("no_bot"))
            return

        if (
            not args.lower().endswith("bot")
            or len(args) <= 4
            or any(
                litera not in (string.ascii_letters + string.digits + "_")
                for litera in args
            )
        ):
            await message.edit(self.strings("bot_username_invalid"))
            return

        try:
            await self._client.get_entity(f"@{args}")
        except ValueError:
            pass
        else:
            try:
                await self._client.get_entity(f"@{args}")
            except:
                pass
            else:
                await message.edit(self.strings("bot_username_occupied"))
                return

        self._db.set("friendly-telegram", "bot_username", args)
        self._db.set("friendly-telegram", "bot_token", None)
        await message.edit(self.strings("bot_updated"))

    @loader.command()
    async def hsettoken(self, message):
        """Set custom inline bot token"""
        args = utils.get_args_raw(message)
        if not args or not re.match(r"[0-9]{8,10}:[a-zA-Z0-9_-]{34,36}", args):
            await message.edit(self.strings("token_invalid"))
            return
        self._db.set("friendly-telegram", "bot_token", args)
        await message.edit(self.strings("bot_updated"))
