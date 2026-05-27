# Heroku InfiniteLoop support for Friendly-Telegram
# Ported from Heroku Userbot

import asyncio
import logging
import typing
from functools import wraps

from telethon.tl.types import Message

from .. import loader, utils

logger = logging.getLogger(__name__)


class InfiniteLoop:
    """Background loop that runs a function at intervals"""
    
    _task = None
    status = False
    module_instance = None

    def __init__(self, func, interval, autostart=False, wait_before=False, stop_clause=None):
        self.func = func
        self.interval = interval
        self._wait_before = wait_before
        self._stop_clause = stop_clause
        self.autostart = autostart

    def stop(self, *args, **kwargs):
        if self._task:
            self.status = False
            self._task.cancel()
            logger.debug("Stopped loop for method %s", self.func)
        
    def start(self, *args, **kwargs):
        if not self._task:
            self._task = asyncio.ensure_future(self._actual_loop(*args, **kwargs))
            logger.debug("Started loop for method %s", self.func)

    async def _actual_loop(self, *args, **kwargs):
        while not self.module_instance:
            await asyncio.sleep(0.1)
        
        self.status = True
        
        while self.status:
            if self._wait_before:
                await asyncio.sleep(self.interval)
            
            try:
                await self.func(self.module_instance, *args, **kwargs)
            except asyncio.CancelledError:
                break
            except Exception:
                logger.exception("Error running loop!")
            
            if not self._wait_before:
                await asyncio.sleep(self.interval)
        
        self.status = False


def loop(interval=5, autostart=False, wait_before=False, stop_clause=None):
    """Decorator to create an infinite loop from a class method"""
    def decorator(func):
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            return InfiniteLoop(
                func, interval, autostart, wait_before, stop_clause
            )
        return wrapper
    return decorator


@loader.tds
class HerokuLoops(loader.Module):
    """Background loop management (Heroku-style)"""

    strings = {
        "name": "HerokuLoops",
        "no_loops": "🌀 <b>No active loops</b>",
        "loops_status": "🌀 <b>Active loops:</b>\n{}",
    }

    def __init__(self):
        self._loops = {}

    @loader.command()
    async def hloops(self, message):
        """Show active background loops"""
        if not self._loops:
            await message.edit(self.strings("no_loops"))
            return
        
        text = ""
        for name, loop in self._loops.items():
            status = "✅" if loop.status else "⏸"
            text += f"\n{status} <code>{name}</code>"
        
        await message.edit(self.strings("loops_status").format(text))

    @loader.command()
    async def hloopstop(self, message):
        """Stop a background loop: .hloopstop <name>"""
        args = utils.get_args_raw(message)
        if not args or args not in self._loops:
            await message.edit("🚫 <b>Loop not found</b>")
            return
        
        self._loops[args].stop()
        await message.edit(f"⏹ <b>Loop <code>{args}</code> stopped</b>")

    @loader.command()
    async def hloopstart(self, message):
        """Start a background loop: .hloopstart <name>"""
        args = utils.get_args_raw(message)
        if not args or args not in self._loops:
            await message.edit("🚫 <b>Loop not found</b>")
            return
        
        self._loops[args].start()
        await message.edit(f"▶️ <b>Loop <code>{args}</code> started</b>")
