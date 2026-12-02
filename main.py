import discord
from discord.ext import commands
import random
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um de bot {bot.user}!')



@bot.command()
async def lixos(ctx):
    img_name = random.choice(os.listdir('imagem'))
    with open(f'imagem/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def dica(ctx):
    dicas = [
        "Evite usar sacolas plásticas. Prefira ecobags!",
        "Apague as luzes quando sair de um cômodo!",
        "Economize água durante o banho!",
        "Separe o lixo reciclável do lixo orgânico!",
        "Evite desperdício de alimentos!"
    ]
    await ctx.send(random.choice(dicas))


@bot.command()
async def reciclagem(ctx):
    await ctx.send(
        "♻️ COMO RECICLAR:\n"
        "📄 Papel: jornais e caixas limpas.\n"
        "🥫 Metal: latas de alumínio.\n"
        "🍾 Vidro: garrafas e potes.\n"
        "🥤 Plástico: garrafas e embalagens limpas."
    )


@bot.command()
async def desafio(ctx):
    desafios = [
        "Passe um dia sem utilizar plástico descartável!",
        "Separe os materiais recicláveis da sua casa!",
        "Economize água durante todo o dia!",
        "Reutilize uma embalagem que iria para o lixo!"
    ]
    await ctx.send(" DESAFIO ECOLÓGICO:\n" + random.choice(desafios))



bot.run("")
