import discord
from discord.ext import commands
import random

# Criar bot com prefixo '!'
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


# Lista de dicas de ecologia
dicas_ecologia = [
    " Reduza o consumo de plástico usando sacolas reutilizáveis!",
    " Sempre separe o lixo para reciclagem.",
    " Feche a torneira enquanto escova os dentes.",
    " Plante uma árvore! Cada árvore ajuda a combater o aquecimento global.",
    " Use bicicleta ou transporte público em vez de carro.",
    " Use lâmpadas LED para economizar energia.",
    " Compre produtos de origem sustentável.",
    " Proteja os polinizadores plantando flores nativas.",
    " Evite jogar lixo na natureza.",
    " Economize água em casa!"
]

@bot.event
async def on_ready():
    print(f'{bot.user} conectado com sucesso!')

@bot.command(name='dica')
async def dar_dica(ctx):
    """Envia uma dica aleatória de ecologia"""
    dica = random.choice(dicas_ecologia)
    await ctx.send(dica)

@bot.command(name='dicas')
async def listar_dicas(ctx):
    """Lista todas as dicas disponíveis"""
    mensagem = " **Dicas de Ecologia:**\n\n"
    for i, dica in enumerate(dicas_ecologia, 1):
        mensagem += f"{i}. {dica}\n"
    await ctx.send(mensagem)

# Substituir 'SEU_TOKEN' pelo token do seu bot
bot.run('')
