__MODULES__ = "Anime"
__HELP__ = """<blockquote>Command Help **Anime**</blockquote>
<blockquote expandable>--**Basic Commands**--

    **You can get random anime image from yande.re**
        `{0}anime`</blockquote>
<b>   {1}</b>
"""


from command import anime_cmd
from helpers import CMD


@CMD.UBOT("anime")
async def _(_, message):
    return await anime_cmd(_, message)
