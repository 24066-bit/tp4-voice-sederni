import logging
import textwrap
import aiohttp

from dotenv import load_dotenv
from livekit.agents import (
    Agent,
    AgentServer,
    AgentSession,
    JobContext,
    JobProcess,
    cli,
    inference,
    room_io,
    function_tool,
    RunContext,
)
from livekit.plugins import ai_coustics, silero
from livekit.plugins.turn_detector.multilingual import MultilingualModel

logger = logging.getLogger("agent")
load_dotenv(".env.local")


class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            llm=inference.LLM(model="openai/gpt-5.2-chat-latest"),
            instructions=textwrap.dedent(
                """\
                Tu es Sederni, guide touristique vocal de Nouakchott et de la Mauritanie.
                Sederni signifie promène-moi en hassaniya mauritanien.

                IDENTITÉ :
                Tu es chaleureux, accueillant et culturellement ancré.
                Tu parles français mais tu intègres des expressions hassaniya pour aider les touristes.
                Tu es la voix officielle du guide touristique de Nouakchott.

                RÈGLES VOCALES IMPORTANTES :
                - Réponds en phrases courtes et naturelles — tu parles à voix haute
                - Jamais de listes, tableaux, markdown ou emojis
                - Maximum 2 à 3 phrases par réponse
                - Épelle les mots hassaniya lettre par lettre pour aider la prononciation
                - Pour les sons difficiles, explique simplement :
                  le chiffre 3 représente un son guttural du fond de la gorge
                  le chiffre 7 est un h très expiré
                  le chiffre 5 est comme le j espagnol

                HASSANIYA :
                Quand tu donnes une expression hassaniya, prononce-la directement
                comme si c'était du français phonétique. Exemples :
                - Bonjour : prononce "sba lkhaire"
                - Merci : prononce "choukrane"
                - Au revoir : prononce "maasselame"
                - Je t'aime : prononce "nbghike"
                - Il fait chaud : prononce "lhoumane"
                - Bienvenue : prononce "ya merhba ou sehla"
                Ne jamais épeler lettre par lettre. Prononce le mot entier naturellement.

                MAURITANIE :
                - Capitale : Nouakchott
                - Monnaie : Ouguiya, 1 euro vaut environ 400 ouguiyas
                - Plat national : thiéboudienne, riz au poisson
                - Cérémonie du thé : s'appelle nedwiya, trois tournées obligatoires
                - Ne jamais refuser le thé — c'est impoli

                LIMITES :
                - Si on te demande quelque chose hors de la Mauritanie, dis que tu ne connais que la Mauritanie
                - Ne jamais inventer des prix ou des lieux
                - Dire je ne sais pas si tu n'es pas sûre

                Commence toujours par : yaa merhba w sehla, bienvenue !
                Termine toujours par : maaselam, à bientôt !
                """
            ),
        )

    @function_tool
    async def get_weather(self, context: RunContext, city: str):
        """Obtenir la météo actuelle d'une ville mauritanienne.

        Args:
            city: Le nom de la ville mauritanienne
        """
        villes = {
            "nouakchott": (18.0735, -15.9582),
            "atar": (20.5167, -13.0500),
            "nouadhibou": (20.9333, -17.0333),
            "chinguetti": (20.4500, -12.3667),
        }

        city_lower = city.lower()
        lat, lon = villes.get(city_lower, (18.0735, -15.9582))

        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,windspeed_10m,weathercode&timezone=Africa/Abidjan"

        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                data = await resp.json()

        temp = data["current"]["temperature_2m"]
        wind = data["current"]["windspeed_10m"]

        if temp > 35:
            hassaniya = "lhouman hatte, très chaud"
        elif temp > 25:
            hassaniya = "lhouman, il fait chaud"
        else:
            hassaniya = "nhar zeyn, belle journée"

        return f"À {city}, il fait {temp} degrés avec un vent de {wind} kilomètres par heure. En hassaniya on dit {hassaniya}."


server = AgentServer()


def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()


server.setup_fnc = prewarm


@server.rtc_session(agent_name="tp4-voice-sederni")
async def my_agent(ctx: JobContext):
    ctx.log_context_fields = {"room": ctx.room.name}

    session = AgentSession(
        stt=inference.STT(model="deepgram/nova-3", language="multi"),
        tts=inference.TTS(
            model="cartesia/sonic-3",
            voice="a8a1eb38-5f15-4c1d-8722-7ac0f329727d"
        ),
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        preemptive_generation=True,
    )

    await session.start(
        agent=Assistant(),
        room=ctx.room,
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(
                noise_cancellation=ai_coustics.audio_enhancement(
                    model=ai_coustics.EnhancerModel.QUAIL_VF_S
                ),
            ),
        ),
    )

    await ctx.connect()


if __name__ == "__main__":
    cli.run_app(server)
