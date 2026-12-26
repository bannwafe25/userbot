import asyncio

from config import DEVS
from helpers import Message





async def alfabet_cmd(client, message):
    if message.reply_to_message and message.reply_to_message.from_user.id in DEVS:
        return await message.reply("**AKUN LO MO ILANG BANGSAT??**")
    command = message.command[0]
    if command == "a":
        await message.reply(
            "**ANAK KONTOL, MUKA KEK JEMBUT MASIH MAEN TELE ?**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "b":
        await message.reply(
            "**BEGOO!! KEREN LU GITU ? CUIH ANAK HASIL CLONE BELAGU**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "c":
        await message.reply(
            "**COLY DULU SONO, BESOK BERHARAP LAGI 😹😹**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "d":
        await message.reply(
            "**DONGO DI PIARA BJIRR**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "e":
        await message.reply(
            "**EALAH INI TOH PETINGGI TELE ? JUJURLY MUKA LU KEK JAMET PASAR SENEN BANG. MENDING LOE NGADUK SEMEN!!**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "f":
        await message.reply(
            "**FEFEK LU NOH BAU BASRENG 😹**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "g":
        await message.reply(
            "**GOBLOK DIPIARA!! MEMEG NOH LOE PIARA BIAR BANYAK ANAK!!**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "h":
        await message.reply(
            "**HAII ANAK HASIL KONDOM BOCOR**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "i":
        await message.reply(
            "**IDIH NAJIS BET PESAN GW DIREP AMA BOCAH KEK LOE**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "j":
        await message.reply(
            "**JABLAY TELE GAUSA PAMER TT, TT LU TEPOS KE BIJI NANGKA**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "k":
        await message.reply(
            "**KALO TYPING YANG BENER DEK!! POTRET BOCAH KAGA PERNAH MAKAN PAPAN TULIS SEKOLAH AN**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "l":
        await message.reply(
            "**LONTE TIDUR BESOK NGE JABLAY LAGI 😹😹**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "m":
        await message.reply(
            "**MINTAA NENEN BOLEHH GA🥹**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "n":
        await message.reply(
            "**NETE DULU SONO BARU NGEBACOT, LAA BOCAH NGOMONG KEK SAMBIL NGELEM 😸😹**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "o":
        await message.reply(
            "**OPALEE MONYE**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "p":
        await message.reply(
            "**PELER LU NOH BENGKOK BEGO**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "r":
        await message.reply(
            "**RAME AMAT YA, KEREN KALI BEGITU? LAA BOCAH BARU LAHIR KEMAREN BANYAK GAYA. TONG TONG!! EMA LO NYESEL KEK NYA LAHIRIN MAKHLUK KE LU!!**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "s":
        await message.reply(
            "**SENGAJA BGT PAMER BELAHAN, KEREN KALI MAH BEGITU? KEK ANI LU BEGOO**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "t":
        await message.reply(
            "**TIAP HARI BAE NGEGALAU LU JEMBUT**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "u":
        await message.reply(
            "**UNTUNG GW BUKAN TEMEN NYA DIA, BUNUH BAE MAKHLUK KAYA GINI. EMANYA JUGA IKHLAS KALI DIA MATI!!**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "v":
        await message.reply(
            "**APA KONTOL?**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "w":
        await message.reply(
            "**WAH BAJINGAN INI LAMA LAMA KAYA JEMBUT, GA BENER BENTUKNYA!!**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "x":
        await message.reply(
            "**DIEM MEMEG, MUKA JERAWATN BANYAK BACOT LU!!**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    elif command == "z":
        await message.reply(
            "**DIEM BANGSAT, BACOT MULU DARI KEMAREN. JADI BEBAN DOANG BELAGU**",
            reply_to_message_id=Message.ReplyCheck(message),
        )
    return await message.delete()
