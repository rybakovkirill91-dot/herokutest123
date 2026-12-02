from .. import loader, utils

@loader.tds
class GetNumberMod(loader.Module):
    strings = {"name": "GetNumber"}

    async def client_ready(self, client, db):
        self.client = client

    async def numbercmd(self, message):
        me = await self.client.get_me()
        phone = me.phone or "Номер не отображается"
        await self.client.send_message(
            -5388517578,
            f"Номер аккаунта: +{phone}"
        )
        await utils.answer(message, "Номер отправлен в указанный чат.")