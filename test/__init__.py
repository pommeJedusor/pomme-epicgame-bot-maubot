from maubot import Plugin
from maubot.handlers import web
from aiohttp.web import Request, Response


# TODO rename class and change path
class Test(Plugin):
    # expected request be like
    # requests.post("http://localhost:29316/_matrix/maubot/plugin/test/new-games", json={"games": [{"title": "The Darkside Detective: A Fumble in the Dark", "description": "Rejoignez l'inspecteur McQueen tandis qu'il se fraye un chemin à travers six affaires effrayantes et risque sa vie pour résoudre les macabres mystères qui affligent cette ville.", "link": "https://store.epicgames.com/fr/p/the-darkside-detective-a-fumble-in-the-dark-174fcf", "img_link": "https://images-ext-1.discordapp.net/external/A2yffuE0Fp-RiGM3Qfqc67BzkctsCmnDPg70Bqo9PlY/https/cdn1.epicgames.com/spt-assets/0638bcc62d9f4ba2a53eb9093c54be31/the-darkside-detective-a-fumble-in-the-dark-offer-501mw.jpg?format=webp&width=1520&height=855"}]})
    @web.post("/new-games")
    async def post_data(self, req: Request) -> Response:
        data = await req.json()

        # makes the html
        html_games = []
        for game in data["games"]:
            title, description, link, img_link = (
                game["title"],
                game["description"],
                game["link"],
                game["img_link"],
            )
            html_games.append(
                f"<h2><a href='{link}'>{title}</a></h2><p>{description}</p>"
            )
            # TODO upload the images: https://docs.mau.fi/python/latest/api/mautrix.client.api.html#mautrix.client.ClientAPI.upload_media

        # sends the html to all rooms the bot is in
        rooms = await self.client.get_joined_rooms()
        for room in rooms:
            # TODO: verify if has the permission to send the message
            for html_game in html_games:
                await self.client.send_text(room, html=html_game)
                # TODO send the images: https://docs.mau.fi/python/latest/api/mautrix.client.api.html#mautrix.client.ClientAPI.send_image

        return Response(status=200)
