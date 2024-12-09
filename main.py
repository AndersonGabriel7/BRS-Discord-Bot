import discord
from discord import app_commands
from discord.ext import commands

id_do_servidor = 1309934519423467540
id_canal_voz = 1312730131529469983  # Substitua pelo ID do canal de voz que será atualizado
token_bot = "MTMxMjQwMjUzMDczNDU3NTcwNw.GCvEiV.k-K8kGvva0ONf5SVQtORPZIFoO6ZDMaZYMQQnA"

class client(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.members = True  # Para rastrear mudanças de membros
        super().__init__(intents=intents)
        self.synced = False  # Sincronização de comandos
        self.voice_channel_id = id_canal_voz  # ID do canal de voz

    async def on_ready(self):
        await self.wait_until_ready()
        if not self.synced:  # Checar se os comandos slash foram sincronizados
            await tree.sync(guild=discord.Object(id=id_do_servidor))
            self.synced = True
        print(f"Entramos como {self.user}.")
        
    
    async def atualizar_nome_canal(self):
        # Atualiza o nome do canal de voz
        guild = self.get_guild(id_do_servidor)
        if guild:
            voice_channel = guild.get_channel(self.voice_channel_id)
            if voice_channel and isinstance(voice_channel, discord.VoiceChannel):
                novo_nome = f"📢╺╸{guild.member_count} Divulgadores"
                await voice_channel.edit(name=novo_nome)

    async def on_member_join(self, member):
        # Atualiza o nome do canal quando alguém entra
        if member.guild.id == id_do_servidor:
            await self.atualizar_nome_canal()

    async def on_member_remove(self, member):
        # Atualiza o nome do canal quando alguém sai
        if member.guild.id == id_do_servidor:
            await self.atualizar_nome_canal()

aclient = client()

tree = app_commands.CommandTree(aclient)

aclient.run(token_bot)