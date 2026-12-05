<p align="center">
    <a href="https://github.com/pyrogrammod/pyrogrammod">
        <img src="https://pyrogrammod.readthedocs.io/en/latest/_static/pyrogram.png" alt="Pyrogram" width="128">
    </a>
    <br>
    <b>Telegram MTProto API Framework for Python</b> (Fork of <a href="https://github.com/pyrogram/pyrogram">Pyrogram</a>)
    <br>
    <a href="https://pyrogrammod.readthedocs.io/en/latest/">
        Homepage
    </a>
    •
    <a href="https://pyrogrammod.readthedocs.io/en/latest/">
        Documentation
    </a>
    •
    <a href="https://telegram.me/pyrogrammodnews">
        News
    </a>
</p>

# PyrogramMod <br>[![PyPI](https://img.shields.io/pypi/v/pyrogrammod.svg?logo=python&logoColor=%23959DA5&label=pypi&labelColor=%23282f37)](https://pypi.org/project/pyrogrammod/) [![Downloads](https://pepy.tech/badge/pyrogrammod)](https://pepy.tech/project/pyrogrammod)

> Elegant, modern and asynchronous Telegram MTProto API framework in Python for users and bots

``` python
from pyrogram import Client, filters

app = Client("my_account")


@app.on_message(filters.private)
async def hello(client, message):
    await message.reply("Hello from PyrogramMod!")


app.run()
```

**PyrogramMod** is a fork of [Pyrogram](https://github.com/pyrogram/pyrogram) that keeps up with the latest Telegram
API layers (currently **layer 237**) and the latest [Bot API](https://core.telegram.org/bots/api) features.
It lets you interact with the main Telegram API through a user account or a bot identity using Python, and it is a
drop-in replacement: you keep importing `pyrogram`.

### Key Features

- **Up to date**: New layers and Bot API features land here first: rich messages, ephemeral messages, poll options and
  votes, member tags, communities, on-chain gifts, wallet and more.
- **Easy**: Makes the Telegram API simple and intuitive, while still allowing advanced usages.
- **Typed, no raw objects**: Public methods take plain parameters and return `pyrogram.types` objects. The raw API stays
  available through `client.invoke(...)`.
- **Fast**: Boosted up by [TgCrypto](https://github.com/pyrogram/tgcrypto), a high-performance cryptography library written in C.
- **Async**: Fully asynchronous (also usable synchronously if wanted, for convenience).
- **Powerful**: Full access to Telegram's API to execute any official client action and more.

### Installing

Python 3.10 or newer is required. We recommend [uv](https://docs.astral.sh/uv/):

``` bash
uv add pyrogrammod tgcrypto
```

or, in an existing environment:

``` bash
uv pip install -U pyrogrammod tgcrypto
```

[TgCrypto](https://github.com/pyrogram/tgcrypto) is optional but recommended: it makes encryption much faster.
With plain pip it works the same:

``` bash
pip3 install -U pyrogrammod tgcrypto
```

Pre-releases (for example `2.5.0b1`) are not installed by default; to try them use
`uv add --prerelease allow pyrogrammod` or `pip3 install -U --pre pyrogrammod`.

### Resources

- Documentation: https://pyrogrammod.readthedocs.io/en/latest/
- Source code and issues: https://github.com/PyrogramMod/PyrogramMod/
- News: https://telegram.me/PyroGramModNews
- Community: https://telegram.me/PyrogramModCommunity

### Copyright & License

- Copyright (C) 2017-present Dan <<https://github.com/delivrance>> and the PyrogramMod contributors
- Licensed under the terms of the [GNU Lesser General Public License v3 or later (LGPLv3+)](COPYING.lesser)
- Original project: https://github.com/pyrogram/pyrogram
