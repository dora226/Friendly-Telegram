# Heroku Presets & Premium Emoji Module for Friendly-Telegram
# Ported from Heroku Userbot

from .. import loader, utils, main

PRESETS = {
    "fun": [
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/aniquotes.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/artai.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/inline_ghoul.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/lovemagic.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/mindgame.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/moonlove.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/scrolller.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/tictactoe.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/trashguy.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/truth_or_dare.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/sticks.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/premium_sticks.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/magictext.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/quotes.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/IrisLab.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/arts.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/Complements.py",
    ],
    "moderation": [
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/activists.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/banstickers.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/inactive.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/keyword.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/tagall.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/BanMedia.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/swmute.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/filter.py",
        "https://mods.codrago.life/id.py",
        "https://mods.codrago.life/autoclicker.py",
        "https://github.com/archquise/H.Modules/raw/refs/heads/main/aiogram3/hikarichat.py",
        "https://raw.githubusercontent.com/SenkoGuardian/SenModules/refs/heads/My-Modules/Gemini.py",
        "https://raw.githubusercontent.com/yummy1gay/modules/main/yg_checks.py",
        "https://raw.githubusercontent.com/coddrago/modules/main/chatmodule.py",
    ],
    "service": [
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/account_switcher.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/surl.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/httpsc.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/img2pdf.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/latex.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/pollplot.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/sticks.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/temp_chat.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/vtt.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/accounttime.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/searx.py",
        "https://raw.githubusercontent.com/Ruslan-Isaev/modules/refs/heads/main/whois.py",
        "https://raw.githubusercontent.com/radiocycle/Modules/refs/heads/master/Neofetch.py",
        "https://raw.githubusercontent.com/coddrago/modules/main/dbmod.py",
    ],
    "downloaders": [
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/uploader.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/web2file.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/instsave.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/tikcock.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/downloader.py",
        "https://github.com/amm1edev/ame_repo/raw/refs/heads/main/dl_yt_previews.py",
        "https://raw.githubusercontent.com/TheKsenon/MyHikkaModules/main/kuploader.py",
    ],
}

@loader.tds
class HerokuPresets(loader.Module):
    """Premium module presets from Heroku Userbot"""

    strings = {
        "name": "HerokuPresets",
        "no_preset": "🚫 <b>Preset not found</b>",
        "loading": "🔄 <b>Loading modules from {}...</b>",
        "loaded": "✅ <b>Loaded {} modules from {}</b>",
        "already_loaded": "⚠️ <b>Already loaded: {}</b>",
        "failed": "❌ <b>Failed to load: {}</b>",
    }

    @loader.command()
    async def hpresets(self, message):
        """Show available Heroku module presets"""
        await message.edit("<b>🎯 Heroku Premium Presets:</b>\n\n")
        text = "<b>🎯 Heroku Premium Presets:</b>\n\n"
        for preset in PRESETS:
            text += f"▫️ <code>{preset}</code> - {len(PRESETS[preset])} modules\n"
        text += f"\n<b>Usage:</b> <code>.hload &lt;preset&gt;</code>"
        await message.edit(text)

    @loader.command()
    async def hload(self, message):
        """Load a preset: .hload <preset_name>"""
        args = utils.get_args_raw(message)
        if not args or args not in PRESETS:
            presets_list = ", ".join(PRESETS.keys())
            await message.edit(f"🚫 <b>Available presets:</b> <code>{presets_list}</code>")
            return

        preset = args
        modules = PRESETS[preset]
        loaded = 0
        failed = []
        already = []

        await message.edit(self.strings("loading").format(preset))

        for url in modules:
            try:
                await message.client.load_module(url)
                loaded += 1
            except Exception as e:
                if "already loaded" in str(e).lower():
                    already.append(url.split("/")[-1])
                else:
                    failed.append(url.split("/")[-1])

        text = self.strings("loaded").format(loaded, preset)
        if already:
            text += "\n" + self.strings("already_loaded").format(", ".join(already[:3]))
        if failed:
            text += "\n" + self.strings("failed").format(", ".join(failed[:3]))
        await message.edit(text)
