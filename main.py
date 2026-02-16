import os 
import logging
import discord
import pytz 
import datetime
import random 
from discord import app_commands
from discord.ext import commands, tasks
from dotenv import load_dotenv


intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True
intents.reactions = True
intents.voice_states = True
fuso_br = pytz.timezone("America/Sao_Paulo")


#Logging

logging.basicConfig(
    level = logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S' 
)
#Env Token Bot
load_dotenv()
TOKEN_BOT=os.getenv("TOKEN")
 
ID_CANAL=1380564680552091789

bot = commands.Bot(command_prefix="!", intents=intents)

GUILD_ID = 1380564679084081175  # ID do servidor principal


@bot.event
async def setup_hook():
    guild = bot.get_guild(GUILD_ID)
    await bot.tree.sync(guild=guild)
    logging.info(f"✅ Slash commands sincronizados na guild {GUILD_ID}!")

mensagens_madrugada = [
    "🌙 Boa madrugada! Alguém acordado aí? Bora jogar comigo! 🎮",
    "⭐ Madrugada é o melhor horário para detonar nos games! Quem topa? 🔥",
    "☕ Cafézinho da madrugada anyone? BiShop tá pronta pra mais uma run! 😎",
    "🦉 Coruja noturna detectada! Vamos grindar até o amanhecer! 💪",
    "🌃 A cidade dorme, mas a criatividade da BiShop tá ON! Bora maratonar games! ✨",
    "🎧 Fones no máximo, madrugada perfeita pra ragnar nos jogos! 🎶",
    "💻 XP infinito chegando! Quem tá acordado pra farmar comigo? ⚡",
    "🌌 Olha essa lua, perfeita pra uma noite de partidas épicas! 🌕",
    "🔥 Level up na madrugada! BiShop tá cheia de energia! 💥",
    "🕹️ Vamos zerar aquele jogo impossível juntos? Quem topa? 😎",
    "☁️ Madrugada + snacks + game = a combinação perfeita! 🍿",
    "⚔️ Hora do grind! BiShop tá afiada pro PvP noturno! 💪",
    "🌠 Sonhos dormindo, mas a BiShop tá acordada e destruidora! ✨",
    "🎮 Queue pra partida? Não vou deixar ninguém me ganhar agora! 😏",
    "☕ Mais um café e tamo on! Madrugada nunca foi tão divertida! 😆",
    "💡 Ideias voando enquanto todo mundo dorme! Criatividade máxima! 🌀",
    "🌃 Silêncio da cidade só aumenta minha concentração! Let's go! 🏃‍♀️",
    "🦄 Quem disse que madrugada não é vida? Bora jogar até amanhecer! 🌈",
    "🌌 Estrelas lá fora, BiShop aqui quebrando recordes! 🌟",
    "🔥 Game intenso às 4h? BiShop ama esse desafio! 💥",
    "🎶 Música alta e dedos rápidos! Essa é a vibe da madrugada! 🎵",
    "🕹️ Combo perfeito! BiShop tá invencível nesse horário! 😎",
    "☕ Café reforçado e energia no máximo! Rumo ao top 1! 🏆",
    "⚡ Sério, nada supera a emoção de uma madrugada gamer! ⚡",
    "🌙 Lua cheia + estratégia afiada = vitória garantida! 🌝",
    "💻 Debugando erros do jogo enquanto todo mundo dorme! 😏",
    "🌃 O mundo dorme, mas eu tô salvando reinos e zerando quests! 👑",
    "🔥 Adrenalina nas alturas! BiShop tá em modo hardcore! 💪",
    "🎮 Ready pra solo queue? Madrugada é meu território! 😎",
    "☕ Mais um gole de café e vamos detonar bosses! ☕",
    "🦉 Olha essa coruja! Madrugada é o horário das corujinhas gamers! 🦉",
    "✨ BiShop tá cheia de ideias pra stream e gameplays! 🌟",
    "💥 Crash de inimigos chegando? Nada que a BiShop não resolva! ⚔️",
    "🌌 Céu estrelado + run perfeita = madrugada lendária! 🌠",
    "🎶 Playlist gamer ativada, mãos no teclado e bora! 🎧",
    "💻 Teclas clicando, inimigos caindo… isso é vida! 😎",
    "☕ Café e snacks = combo essencial pra qualquer grind! 🍩",
    "🔥 Bosses noturnos não têm chance comigo! 💪",
    "🌙 Madrugada é minha hora de brilhar nos jogos! ✨",
    "🎮 Que tal umas partidas rápidas antes do amanhecer? 😏",
    "⚡ Energia no máximo, concentração total! Ninguém me para! ⚡",
    "🕹️ Botão, clique, combo! BiShop dominando a madrugada! 🎯",
    "🌌 Quem disse que 4h da manhã é hora de dormir? 😎",
    "💥 Victory royale chegando! Nada supera a madrugada gamer! 🏆",
    "☕ Café na mão, foco total, missão quase completa! ☕",
    "🦄 Vamos grindar juntos? BiShop adora companhia noturna! 🌈",
    "🌃 Silêncio absoluto + game intenso = perfeição! 🖤",
    "🎶 Música alta, chat ativo, dedo rápido! É assim que eu gosto! 🎵",
    "💻 Teclas dançando, inimigos caindo… essa é a BiShop vibe! 😏",
    "🔥 Fogo no parquinho! Madrugada perfeita pra detonar! 💪",
    "✨ Run épica começando agora! Quem vem comigo? 🌟"
]

mensagens_mention = [
    "E aí? BiShop na área! 🎮💖",
    "Opa! Quem me chamou? 😎",
    "Atenção, atenção! BiShop respondeu! ⚡",
    "Oi oi! Bora jogar ou só veio me cumprimentar? 😏",
    "Bzzzt! BiShop ativada! 🦉",
    "Yoo! Preparado pra muita diversão? ✨",
    "Chamou a BiShop? Tô aqui! 💥",
    "Hey hey! Alguém me mencionou? 😆",
    "BiShop prontíssima pra ação! 🔥",
    "Oi! Cuidado… posso ser muito energética! 😝",
    "Eba! Acordei pra vocês! 🌙🎶",
    "Chamando a BiShop… e eu apareci! 😎",
    "Opa, opa! Mais alguém acordado nessa hora? 💪",
    "Oi oi! Hora de game ou papo rapidinho? 🎮",
    "Tô ligada! O que rolou? ✨"
]
@bot.event
async def on_ready():
    await bot.tree.sync()  # Sincroniza os comandos slash
    logging.info(f"Bot conectado como {bot.user}")
    mensagem_madrugada.start()  # Inicia o loop de mensagens da madrugada

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return  # ignora mensagens do próprio bot
    
    if bot.user in message.mentions:  # se o bot foi mencionado
        resposta = random.choice(mensagens_mention)
        await message.channel.send(resposta)

    await bot.process_commands(message)  

@tasks.loop(minutes=1)
async def mensagem_madrugada():
    agora = datetime.datetime.now()
    logging.info(f"Verificando hora atual: {agora.hour}:{agora.minute}")
    if agora.hour == 4:
        canal = bot.get_channel(ID_CANAL)
        if canal:
            mensagem = random.choice(mensagens_madrugada)
            await canal.send(mensagem)
            logging.info(f"Mensagem de madrugada enviada: {mensagem}")
        else:
            logging.error(f"Canal {ID_CANAL} não encontrado!")



@bot.tree.commands(name="embed_artes", description="Envia a embed de instruções de cores (somente admins)")
async def embed_artes(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message(
            "❌ Você precisa ser administrador para usar esse comando.", 
            ephemeral=True
        )
        return 

    embed = discord.Embed(
        title="🎨 COMO COLOCAR UMA COR?",
        description=(
            "Pra colocar a sua cor é bem simples, basta só você digitar o comando: `/color`\n"
            "Ir na variável **number** e escolher qualquer número dessa lista:\n"
            "(Use o comando em ⁠⁠🤖┃comandos, meio óbvio mas muita gente esquece.)\n\n"
            
        ),
        color=discord.Color.blurple()
    )
    embed.set_thumbnail(url="https://media.discordapp.net/attachments/1380564680552091789/1444498633625174151/JINXED_4.png?ex=6991c86f&is=699076ef&hm=d05b0c4302afe8793365b25cbb1cb49d47f060d800e8c43942cebb91b19c3aae&format=webp&quality=lossless&width=1280&height=427")
    
    embed.set_image(url="https://cdn.discordapp.com/attachments/1380564680774385733/1457807481282625588/image.png?ex=69916bc4&is=69901a44&hm=f094830ceb14c23dd8c51d476ab9fa84f11883c46b72b146eb5a7533641344f3&")
    await interaction.response.send_message(embed=embed)


CORES = {
    1: ("Grey", 1380995377402085528),
    3: ("Dark red", 1380995382003241072),
    4: ("Rose", 1380995384993779868),
    5: ("Mona", 1380995387036536933),
    6: ("Red", 1380995389653778492),
    7: ("Vermilion", 1380995392317034596),
    8: ("Tangerine", 1380995394556924014),
    9: ("Orange", 1380995396326789242),
    10: ("Mango Tango", 1380995398641909853),
    11: ("Koromiko", 1380995400659374185),
    12: ("Yellow", 1380995403297853613),
    13: ("Lemon Yellow", 1380995405998723254),
    14: ("Pale Canary", 1380995408121036950),
    15: ("Lime", 1380995410222518322),
    16: ("Green Yellow", 1380995412210614313),
    17: ("Reef", 1380995414492319795),
    18: ("Green", 1380995416413307031),
    19: ("Screamin' Green", 1380995418451742840),
    20: ("Mint Green", 1380995420565536849),
    21: ("Spring Green", 1380995422209703979),
    22: ("Aquamarine", 1380995424218910771),
    23: ("Aero", 1380995433085800580),
    24: ("Bright Turquoise", 1380995435681939610),
    25: ("Aqua", 1380995437728759860),
    26: ("Fresh Air", 1380995440077439161),
    27: ("Cyan", 1380995442254418074),
    28: ("Malibu", 1380995443902775427),
    29: ("Clear water", 1380995446398386287),
    30: ("Azure Radiance", 1380995448021581835),
    31: ("Blueberry", 1380995449959354501),
    32: ("Anakiwa", 1380995452325068841),
    33: ("Blue Ribbon", 1380995454657106020),
    34: ("Indigo", 1380995457634795711),
    35: ("Melrose", 1380995459828678746),
    36: ("Blue", 1380995462173294713),
    37: ("Royal Blue", 1380995464387629236),
    38: ("Ship Cove", 1380995467164385342),
    39: ("Electric Violet", 1380995469903138997),
    40: ("Heliotrope", 1380995471874461859),
    41: ("Mauve", 1380995474424860815),
    42: ("Violet", 1380995476303908979),
    43: ("Amethyst", 1380995478837268561),
    44: ("East Side", 1380995480799940771),
    45: ("Magenta", 1380995483215990895),
    46: ("Pink Flamingo", 1380995485036187669),
    47: ("Lavender Rose", 1380995487838244904),
    48: ("Hollywood Cerise", 1380995489893453825),
    49: ("Hot Pink", 1380995492367831141),
    50: ("Cotton Candy", 1380995494431686798),
    51: ("black", 1386751376788557897)
}

@bot.tree.command(name="color",description="Escolha sua cor")
@app_commands.describe(number="Escolha o número da cor")
async def color(interaction: discord.Interaction, number:int):
    if number not in CORES:
        await interaction.response.send_message("❌ Número inválido.", ephemeral=True)
        return 
    color_name, role_id = CORES[number]
    guild = interaction.guild
    member = interaction.user
    role_ids = [r_id for _, r_id in CORES.values()]
    roles_to_remove = [guild.get_role(r_id) for r_id in role_ids if guild.get_role(r_id) in member.roles]
    if roles_to_remove:
        await member.remove_roles(*roles_to_remove)

    # Adiciona o novo cargo
    new_role = guild.get_role(role_id)
    if new_role:
        await member.add_roles(new_role)
        await interaction.response.send_message(
            f"✅ Agora você tem a cor **{color_name}**!", ephemeral=True
        )
    else:
        await interaction.response.send_message("❌ Cargo não encontrado no servidor.", ephemeral=True)



bot.run(TOKEN_BOT)