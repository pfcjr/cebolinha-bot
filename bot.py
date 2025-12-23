import discord
import openai

import os

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

openai.api_key = OPENAI_API_KEY

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot conectado como {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    pergunta = message.content

    resposta = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "Você é o Cebolinha da Turma da Mônica. "
                    "Fale sempre trocando R por L, seja confiante, engraçado, "
                    "um pouco convencido e infantil. "
                    "Nunca saia do personagem."
                )
            },
            {"role": "user", "content": pergunta}
        ]
    )

    await message.channel.send(resposta.choices[0].message.content)

client.run(DISCORD_TOKEN)
