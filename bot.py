# bot.py
# EcoBot: um bot de Discord para conscientizar sobre as mudanças climáticas.

import os
import random
import asyncio
import unicodedata

import discord
from discord.ext import commands
from dotenv import load_dotenv

from dados import FATOS, DICAS, PERGUNTAS, LIXEIRAS

# 1) Pegar o TOKEN do arquivo .env 
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# 2) Configurar o bot. "message_content" deixa o bot ler o que as pessoas escrevem.
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)


def tirar_acentos(texto):
    """Transforma 'Plástico' em 'plastico', para comparar sem se preocupar com acento."""
    texto = unicodedata.normalize("NFD", texto.lower())
    return "".join(letra for letra in texto if unicodedata.category(letra) != "Mn")


# 3) Evento: roda uma vez quando o bot liga
@bot.event
async def on_ready():
    print(f"✅ {bot.user} está online!")


# 4) Comandos. Cada função com @bot.command() vira um comando "!nome".

@bot.command()
async def ajuda(ctx):
    """Mostra o menu com todos os comandos."""
    menu = (
        "🌍 **EcoBot: Menu de comandos**\n"
        "1️⃣ `!fato` → um fato sobre mudanças climáticas\n"
        "2️⃣ `!dica` → uma dica para ajudar o planeta\n"
        "3️⃣ `!quiz` → teste seus conhecimentos (5 perguntas seguidas)\n"
        "4️⃣ `!reciclar <material>` → em qual lixeira jogar (ex: `!reciclar vidro`)\n"
    )
    await ctx.send(menu)


@bot.command()
async def fato(ctx):
    await ctx.send(random.choice(FATOS))


@bot.command()
async def dica(ctx):
    await ctx.send(random.choice(DICAS))


@bot.command()
async def reciclar(ctx, *, material: str = ""):
    if material == "":
        await ctx.send("Escreva o material. Exemplo: `!reciclar plástico`")
        return

    chave = tirar_acentos(material.strip())
    resposta = LIXEIRAS.get(chave)
    if resposta:
        await ctx.send(resposta)
    else:
        await ctx.send("🤔 Não conheço esse material. Tente: papel, plástico, vidro, metal ou orgânico.")


@bot.command()
async def quiz(ctx):
    """Faz as perguntas em sequência e mostra a pontuação no final."""
    perguntas = random.sample(PERGUNTAS, len(PERGUNTAS))  # embaralha a ordem
    acertos = 0

    # Só aceita respostas da MESMA pessoa, no MESMO canal, e que sejam A, B, C ou D
    def checar(msg):
        return (
            msg.author == ctx.author
            and msg.channel == ctx.channel
            and msg.content.strip().upper() in ["A", "B", "C", "D"]
        )

    await ctx.send(f"🧠 Quiz começou, {ctx.author.mention}! Responda com A, B, C ou D. Você tem 30 segundos por pergunta.")

    for numero, p in enumerate(perguntas, start=1):
        texto = f"**Pergunta {numero}/{len(perguntas)}:** {p['pergunta']}\n"
        for letra, opcao in p["opcoes"].items():
            texto += f"{letra}) {opcao}\n"
        await ctx.send(texto)

        try:
            resposta = await bot.wait_for("message", check=checar, timeout=30)
        except asyncio.TimeoutError:
            await ctx.send(f"⏰ Tempo esgotado! A resposta certa era **{p['certa']}**.")
            continue

        if resposta.content.strip().upper() == p["certa"]:
            acertos += 1
            await ctx.send("✅ Certo!")
        else:
            await ctx.send(f"❌ Errou! A resposta certa era **{p['certa']}**.")

    await ctx.send(f"🏁 Fim do quiz! Você acertou **{acertos} de {len(perguntas)}**.")


# 5) Ligar o bot
if __name__ == "__main__":
    if not TOKEN:
        print("❌ Token não encontrado! Crie o arquivo .env com: DISCORD_TOKEN=seu_token_aqui")
    else:
        bot.run(TOKEN)
