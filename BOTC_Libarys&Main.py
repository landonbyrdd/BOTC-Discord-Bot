#  REQS
import random
import json
import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv("discord_token")

handler = logging.FileHandler(filename='discord.log',encoding='UTF-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot= commands.Bot(command_prefix='!', intents=intents)

# Game Lists

minions = {
"Assassin":"Once per game, at night*, choose a player: they die, even if for some reason they could not.",
"Baron":"There are extra Outsiders in play. [+2 Outsiders]",
"Boffin":"The demon (even if drunk or poisoned) has a not-in-play good character's ability. You both know which",
"Boomdandy":"If you are executed, all but 3 players die. After a 10 to 1 countdown, the player with the most players pointing at them, dies.",
"Cerenovus":"Each night, choose a player & a good character: they are 'mad' they are this character tomorrow, or might be executed.",
"Devil's Advocate":"Each night, choose a living player (different to last night): if executed tomorrow, they don't die.",
"Evil Twin":"You & an opposing player know each other. If the good player is executed, Evil wins. Good can't win if you both live.",
"Fearmonger":"Each night, choose a player: if you nominate & execute them, their team loses. All players know if you choose a new player.",
"Goblin":"If you publically claim to be the Goblin when nominated & are executed that day, your team wins.",
"Godfather":"You start knowing which Outsiders are in play. If 1 died today, choose a player tonight: they die. [-1 or +1 Outsider]",
"Harpy":"Each night, choose 2 players: tomorrow, the 1st player is mad that the 2nd is evil, or one or both might die.",
"Marionette":"You think you are a good character, but you are not. The demon knows who you are. [You neighbor the Demon]",
"Mastermind":"IF the demon dies bny execution (ending the game), play for 1 more day. If a player is then executed, thier team loses.",
"Mezepheles":"You start knowing a secret word. The 1st good player to say this word becomes evil that night.",
"Organ Grinder":"All players keep their eyes closed when voting and the vote tally is secret. Each night, choose if you are drunk until dusk.",
"Pit-Hag":"Each night*, choose a player & a character they become (if not in play). If a Demon is made, deaths tonight are arbitrary.",
"Poisoner":"Each night, choose a player: they are poisoned tonight and tomorrow day.",
"Psychopath":"Each day, before nominations, you may publicly choose a player: they die. If executed, you only die if you lose roshambo.",
"Scarlet Woman":"If there are 5 or more players alive & the Demon dies, you become the Demon. (Travellers don't count.)",
"Spy":"Each night, you see the Grimoire. You might register as good & as a Townsfolk or Outsider, even if dead.",
"Summoner":"You get 3 bluffs. On the 3rd night, choose a player: they become an evil Demon of your choice. [No Demon]",
"Vizier":"All players know you are the Vizier. You cannot die during the day. If good voted, you may choose to execute immediately.",
"Widow":"On your 1st night, look at the Grimoire & choose a player: they are poisoned. 1 good player knows a Widow is in play.",
"Witch":"Each night, choose a player: if they nominate tomorrow, they die. If just 3 players live, you lose this ability.",
"Wizard":"Once per game, choose to make a wish. If granted, it might have a price & leave a clue as to its nature.",
"Wraith":"You may choose to open your eyes at night. You wake when other evil players do.",
"Xaan":"On night X, all Townsfolk are poisoned until dusk. [X Outsiders]"
}
demons = {
"Al-Hadikhia":"Each night*, you may choose 3 players (all players learn who): each silently chooses to live or die, but if all live, all die.",
"Fang Gu":"Each night*, choose a player: they die. The 1st Outsider this kills becomes an evil Fang Gu & you die instead. [+1 Outsider]",
"Imp":"Each night*, choose a player: they die. If you kill yourself this way, a Minion becomes the Imp.",
"Kazali":"Each night*, choose a player: they die. [You choose which players are which Minions. -? to +? Outsiders]",
"Legion":"Each night*, a player might die. Executions fail if only evil voted. You register as a Minion too. [Most players are Legion]",
"Leviathan":"If more than 1 good player is executed, evil wins. All players know you are in play. After day 5, evil wins.",
"Lil' Monsta":"Each night, Minions choose who babysits Lil' Monsta & 'is the Demon'. Each night*, a player might die. [+1 Minion]",
"Lleech":"Each night*, choose a player: they die. You start by choosing a player: they are poisoned. You die if & only if they are dead.",
"Lord of Typhon":"Each night*, choose a player: they die. [Evil characters are in a line. You are in the middle. +1 Minion. -? to +? Outsiders]",
"No Dashii":"Each night*, choose a player: they die. Your 2 Townsfolk neighbors are poisoned.",
"Ojo":"Each night*, choose a character: they die. If they are not in play, the Storyteller chooses who dies.",
"Po":"Each night*, you may choose a player: they die. If your last choice was no-one, choose 3 players tonight.",
"Pukka":"Each night, choose a player: they are poisoned. The previously poisoned player dies then becomes healthy.",
"Riot":"On day 3, Minions become Riot & nominees die but nominate an alive player immediately. This must happen.",
"Shabaloth":"Each night*, choose 2 players: they die. A dead player you chose last night might be regurgitated.",
"Vigormortis":"Each night*, choose a player: they die. Minions you kill keep their ability & poison 1 Townsfolk neighbor. [-1 Outsider]",
"Vortox":"Each night*, choose a player: they die. Townsfolk abilities yield false info. Each day, if no-one is executed, evil wins.",
"Yaggababble":"You start knowing a secret phrase. For each time you said it publicly today, a player might die.",
"Zombuul":"Each night*, if no-one died today, choose a player: they die. The 1st time you die, you live but register as dead."
}
outsiders = {
"Barber":"If you died today or tonight, the Demon may choose 2 players (not another Demon) to swap characters.",
"Butler":"Each night, choose a player (not yourself): tomorrow, you may only vote if they are voting too.",
"Damsel":"All Minions know a Damsel is in play. If a Minion publicly guesses you (once), your team loses.",
"Drunk":"You do not know you are the Drunk. You think you are a Townsfolk character, but you are not.",
"Golem":"You may only nominate once per game. When you do, if the nominee is not the Demon, they die.",
"Goon":"Each night, the 1st player to choose you with their ability is drunk until dusk. You become their alignment.",
"Hatter":"If you died today or tonight, the Minion & Demon players may choose new Minion & Demon characters to be.",
"Heretic":"Whoever wins, loses & whoever loses, wins, even if you are dead.",
"Hermit":"You have all Outsider abilities. [-0 or -1 Outsider]",
"Klutz":"When you learn that you died, publicly choose 1 alive player: if they are evil, your team loses.",
"Lunatic":"You think you are a Demon, but you are not. The Demon knows who you are & who you choose at night.",
"Moonchild":"When you learn that you died, publicly choose 1 alive player. Tonight, if it was a good player, they die.",
"Mutant":"If you are 'mad' about being an Outsider, you might be executed.",
"Ogre":"On your 1st night, choose a player (not yourself): you become their alignment (you don't know which) even if drunk or poisoned.",
"Plague Doctor":"When you die, the Storyteller gains a Minion ability.",
"Politician":"If you were the player most responsible for your team losing, you change alignment & win, even if dead.",
"Puzzlemaster":"1 player is drunk, even if you die. If you guess (once) who it is, learn the Demon player, but guess wrong & get false info.",
"Recluse":"You might register as evil & as a Minion or Demon, even if dead.",
"Saint":"If you die by execution, your team loses.",
"Snitch":"Each Minion gets 3 bluffs.",
"Sweetheart":"When you die, 1 player is drunk from now on.",
"Tinker":"You might die at any time.",
"Zealot":"If there are 5 or more players alive, you must vote for every nomination."
}
townsfolk = {
"Acrobat":"Each night*, choose a player: if they are or become drunk or poisoned tonight, you die.",
"Alchemist":"You have a Minion ability. When using this, the Storyteller may prompt you to choose differently.",
"Alsaahir":"Each day, if you publicly guess which players are Minion(s) and which are Demon(s), good wins.",
"Amnesiac":"You do not know what your ability is. Each day, privately guess what it is: you learn how accurate you are.",
"Artist":"Once per game, during the day, privately ask the Storyteller any yes/no question.",
"Atheist":"The Storyteller can break the game rules, and if executed, good wins, even if you are dead. [No evil characters]",
"Balloonist":"Each night, you learn a player of a different character type than last night. [+0 or +1 Outsider]",
"Banshee":"If the Demon kills you, all players learn this. From now on, you may nominate twice per day and vote twice per nomination.",
"Bounty Hunter":"You start knowing 1 evil player. If the player you know dies, you learn another evil player tonight. [1 Townsfolk is evil]",
"Cannibal":"You have the ability of the recently killed executee. If they are evil, you are poisoned until a good player dies by execution.",
"Chambermaid":"Each night, choose 2 alive players (not yourself): you learn how many woke tonight due to their ability.",
"Chef":"You start knowing how many pairs of evil players there are.",
"Choirboy":"If the Demon kills the King, you learn which player is the Demon. [+the King]",
"Clockmaker":"You start knowing how many steps from the Demon to its nearest Minion.",
"Courtier":"Once per game, at night, choose a character: they are drunk for 3 nights & 3 days.",
"Cult Leader":"Each night, you become the alignment of an alive neighbor. If all good players choose to join your cult, your team wins.",
"Dreamer":"Each night, choose a player (not yourself or Travellers): you learn 1 good & 1 evil character, 1 of which is correct.",
"Empath":"Each night, you learn how many of your 2 alive neighbors are evil.",
"Engineer":"Once per game, at night, choose which Minions or which Demon is in play.",
"Exorcist":"Each night*, choose a player (different to last night): the Demon, if chosen, learns who you are then doesn't wake tonight.",
"Farmer":"When you die at night, an alive good player becomes a Farmer.",
"Fisherman":"Once per game, during the day, visit the Storyteller for some advice to help your team win.",
"Flowergirl":"Each night*, you learn if a Demon voted today.",
"Fool":"The 1st time you die, you don't.",
"Fortune Teller":"Each night, choose 2 players: you learn if either is a Demon. There is a good player that registers as a Demon to you.",
"Gambler":"Each night*, choose a player & guess their character: if you guess wrong, you die.",
"General":"Each night, you learn which alignment the Storyteller believes is winning: good, evil, or neither.",
"Gossip":"Each day, you may make a public statement. Tonight, if it was true, a player dies.",
"Grandmother":"You start knowing a good player & their character. If the Demon kills them, you die too.",
"High Priestess":"Each night, learn which player the Storyteller believes you should talk to most.",
"Huntsman":"Once per game, at night, choose a living player: the Damsel, if chosen, becomes a not-in-play Townsfolk. [+the Damsel]",
"Innkeeper":"Each night*, choose 2 players: they can't die tonight, but 1 is drunk until dusk.",
"Investigator":"You start knowing that 1 of 2 players is a particular Minion.",
"Juggler":"On your 1st day, publicly guess up to 5 players' characters. That night, you learn how many you got correct.",
"King":"Each night, if the dead equal or outnumber the living, you learn 1 alive character. The Demon knows you are the King.",
"Knight":"You start knowing 2 players that are not the Demon.",
"Librarian":"You start knowing that 1 of 2 players is a particular Outsider. (Or that zero are in play.)",
"Lycanthrope":"Each night*, choose an alive player. If good, they die & the Demon doesn’t kill tonight. One good player registers as evil.",
"Magician":"The Demon thinks you are a Minion. Minions think you are a Demon.",
"Mathematician":"Each night, you learn how many players’ abilities worked abnormally (since dawn) due to another character's ability.",
"Mayor":"If only 3 players live & no execution occurs, your team wins. If you die at night, another player might die instead.",
"Minstrel":"When a Minion dies by execution, all other players (except Travellers) are drunk until dusk tomorrow.",
"Monk":"Each night*, choose a player (not yourself): they are safe from the Demon tonight.",
"Nightwatchman":"Once per game, at night, choose a player: they learn you are the Nightwatchman.",
"Noble":"You start knowing 3 players, 1 and only 1 of which is evil.",
"Oracle":"Each night*, you learn how many dead players are evil.",
"Pacifist":"Executed good players might not die.",
"Philosopher":"Once per game, at night, choose a good character: gain that ability. If this character is in play, they are drunk.",
"Pixie":"You start knowing 1 in-play Townsfolk. If you were mad that you were this character, you gain their ability when they die.",
"Poppy Grower":"Minions & Demons do not know each other. If you die, they learn who each other are that night.",
"Preacher":"Each night, choose a player: a Minion, if chosen, learns this. All chosen Minions have no ability.",
"Princess":"On your 1st day, if you nominated & executed a player, the Demon doesn't kill tonight.",
"Professor":"Once per game, at night*, choose a dead player: if they are a Townsfolk, they are resurrected.",
"Ravenkeeper":"If you die at night, you are woken to choose a player: you learn their character.",
"Sage":"If the Demon kills you, you learn that it is 1 of 2 players.",
"Sailor":"Each night, choose an alive player: either you or they are drunk until dusk. You can't die.",
"Savant":"Each day, you may visit the Storyteller to learn 2 things in private: 1 is true & 1 is false.",
"Seamstress":"Once per game, at night, choose 2 players (not yourself): you learn if they are the same alignment.",
"Shugenja":"You start knowing if your closest evil player is clockwise or anti-clockwise. If equidistant, this info is arbitrary.",
"Slayer":"Once per game, during the day, publicly choose a player: if they are the Demon, they die.",
"Snake Charmer":"Each night, choose an alive player: a chosen Demon swaps characters & alignments with you & is then poisoned.",
"Soldier":"You are safe from the Demon.",
"Steward":"You start knowing 1 good player.",
"Tea Lady":"If both your alive neighbors are good, they can't die.",
"Town Crier":"Each night*, you learn if a Minion nominated today.",
"Undertaker":"Each night*, you learn which character died by execution today.",
"Village Idiot":"Each night, choose a player: you learn their alignment. [+0 to +2 Village Idiots. 1 of the extras is drunk]",
"Virgin":"The 1st time you are nominated, if the nominator is a Townsfolk, they are executed immediately.",
"Washerwoman":"You start knowing that 1 of 2 players is a particular Townsfolk."
}


# Count Layout [[Total players, townsfolk, outsiders, minions, demons]]
count = [[5,3,0,1,1],[6,3,1,1,1],[7,5,0,1,1],[8,5,1,1,1],[9,5,2,1,1],[10,7,0,2,1],[11,7,1,2,1],[12,7,2,2,1],[13,9,0,3,1],[14,9,1,3,1],[15,9,2,3,1]]

game_started = 0
players = []
current_game_simple = []
players_simple = []
current_script = []
night_order = []

try:
    with open('channels.json', 'r') as f:
        player_channels = json.load(f)
except FileNotFoundError:
    player_channels = {}

joined = []
recent_demon = []
demon_memory = 0


def clean_script_role(role):
    role = role.replace('"', '').strip().title()
    fixes = {
        "Snakecharmer": "Snake Charmer",
        "Lordoftyphon": "Lord of Typhon",
        "Lord Of Typhon": "Lord of Typhon",
        "Lilmonsta": "Lil' Monsta",
        "Lil Monsta": "Lil' Monsta",
        "Nodashii": "No Dashii",
        "Fanggu": "Fang Gu",
        "Alhadikhia": "Al-Hadikhia",
        "Al Hadikhia": "Al-Hadikhia",
        "Pit Hag": "Pit-Hag",
        "Pithag": "Pit-Hag",
        "Devils Advocate": "Devil's Advocate",
        "Devil'S Advocate": "Devil's Advocate",
        "Towncrier": "Town Crier",
        "Poppygrower": "Poppy Grower",
        "Highpriestess": "High Priestess",
        "Villageidiot": "Village Idiot",
        "Tealady": "Tea Lady",
    }
    return fixes.get(role, role)


def get_role_ability(role_type, role):
    if role_type in ["townsfolk", "evil townsfolk"]:
        return townsfolk[role]
    if role_type == "outsider":
        return outsiders[role]
    if role_type == "minion":
        return minions[role]
    if role_type == "demon":
        return demons[role]
    return "No ability found."


@bot.event
async def on_ready():
    print(f"We are ready to go in, {bot.user.name}")


@bot.event
async def on_member_join(member):
    guild = member.guild
    storyteller_role = discord.utils.get(guild.roles, name="Storyteller")
    overwrites = {
        guild.default_role: discord.PermissionOverwrite(read_messages=False),
        member: discord.PermissionOverwrite(read_messages=True, send_messages=True)
    }
    if storyteller_role is not None:
        overwrites[storyteller_role] = discord.PermissionOverwrite(read_messages=True, send_messages=True)
    category = discord.utils.get(guild.categories, name="Not Playing")
    if category is None:
        category = await guild.create_category("Not Playing")
    channel = await guild.create_text_channel(
        name=member.name.lower().replace(" ", "-"),
        overwrites=overwrites,
        category=category
    )
    player_channels[str(member.id)] = channel.id
    with open("channels.json", "w") as f:
        json.dump(player_channels, f)


@bot.command()
async def blood(ctx):
    global game_started
    if ctx.channel.name != "bot-commands":
        await ctx.send("This command can only be used in #bot-commands.")
        return
    game_started = 1
    await ctx.send(f"{ctx.author.mention} Started the Clocktower.")


@bot.command()
async def join(ctx):
    global recent_demon
    if ctx.channel.name != "bot-commands":
        await ctx.send("This command can only be used in #bot-commands.")
        return
    if game_started == 0:
        await ctx.send("No one has started the Clocktower")
        return
    player = ctx.author.id
    channel_id = player_channels.get(str(player))
    if channel_id is None:
        await ctx.send("No private player channel found for you.")
        return
    playing = bot.get_channel(channel_id)
    if playing is None:
        await ctx.send("Your player channel could not be found.")
        return
    playing_category = discord.utils.get(ctx.guild.categories, name="Playing")
    if playing_category is None:
        playing_category = await ctx.guild.create_category("Playing")
    await playing.edit(category=playing_category)
    await ctx.send(f"Moved {ctx.author.mention} to Playing.")
    if playing not in players_simple:
        players_simple.append(playing)
    if channel_id not in joined:
        joined.append(channel_id)
    recent_demon = players_simple.copy()


@bot.command()
async def clock(ctx):
    global game_started
    global joined
    if ctx.channel.name != "bot-commands":
        await ctx.send("This command can only be used in #bot-commands.")
        return
    game_started = 0
    await ctx.send(f"{ctx.author.mention} Halted the Clocktower.")
    not_playing_category = discord.utils.get(ctx.guild.categories, name="Not Playing")
    if not_playing_category is None:
        not_playing_category = await ctx.guild.create_category("Not Playing")
    for channel_id in joined:
        playing = bot.get_channel(channel_id)
        if playing is not None:
            await playing.edit(category=not_playing_category)
    joined.clear()
    players_simple.clear()
    players.clear()


@bot.command()
async def script(ctx, *, arg):
    global current_script
    if ctx.channel.name != "storyteller-commands":
        await ctx.send("This command can only be used in #storyteller-commands.")
        return
    if game_started != 1:
        await ctx.send("Start the clocktower to submit a script")
        return
    entry = arg.replace('{"id":"_meta","author":"","name":""},', '')
    entry = entry.replace(",", " ").replace("[", "").replace("]", "")
    current_script = [clean_script_role(r) for r in entry.split()]
    await ctx.send(f'{ctx.author.mention} has submitted the Script')


@bot.command(name="start")
async def start_command(ctx, arg):
    global players_simple, recent_demon, demon_memory, current_game_simple, players
    if ctx.channel.name != "storyteller-commands":
        await ctx.send("This command can only be used in #storyteller-commands.")
        return
    if arg != "r":
        await ctx.send("Use `!start r` to randomly assign roles.")
        return
    if len(players_simple) < 5:
        await ctx.send("Not enough players to start.")
        return
    if len(players_simple) > 15:
        await ctx.send("This bot currently supports 5-15 players.")
        return
    if len(current_script) == 0:
        await ctx.send("No script has been submitted.")
        return

    player_count = 1
    base_found = False
    for entry in count:
        if entry[0] == len(players_simple):
            townsfolk_count, outsider_count, minion_count, demon_count = entry[1], entry[2], entry[3], entry[4]
            base_found = True
            break
    if not base_found:
        await ctx.send("Could not find setup counts for this player count.")
        return

    script_townsfolk = [r for r in current_script if r in townsfolk]
    script_outsiders = [r for r in current_script if r in outsiders]
    script_minions = [r for r in current_script if r in minions]
    script_demons = [r for r in current_script if r in demons]

    if len(script_demons) == 0:
        await ctx.send("No demons in script.")
        return
    if len(script_minions) == 0 and minion_count > 0:
        await ctx.send("Not enough minions in script.")
        return
    if len(script_townsfolk) == 0:
        await ctx.send("No townsfolk in script.")
        return

    if len(recent_demon) == 0 or len(recent_demon) <= demon_memory:
        recent_demon = players_simple.copy()
        demon_memory = random.randint(1, len(players_simple) - 1)
    demon_player = random.choice(recent_demon)
    recent_demon.remove(demon_player)
    demon_role = random.choice(script_demons)

    forced_townsfolk, forced_outsiders, forced_minions = [], [], []
    remove_demon = False
    legion_mode = False

    if demon_role == "Fang Gu":
        outsider_count += 1
        townsfolk_count -= 1
    elif demon_role == "Vigormortis":
        outsider_count -= 1
        townsfolk_count += 1
    elif demon_role == "Lil' Monsta":
        minion_count += 1
        townsfolk_count -= 1
    elif demon_role == "Lord of Typhon":
        minion_count += 1
        townsfolk_count -= 1
    elif demon_role == "Kazali":
        mod = random.choice([-1, 0, 1])
        outsider_count += mod
        townsfolk_count -= mod
    elif demon_role == "Legion":
        legion_mode = True

    possible_setup_minions = [r for r in ["Baron", "Godfather", "Xaan", "Summoner"] if r in script_minions]
    while possible_setup_minions and len(forced_minions) < minion_count:
        chosen_setup_minion = random.choice(possible_setup_minions)
        possible_setup_minions.remove(chosen_setup_minion)
        if random.choice([True, False]):
            forced_minions.append(chosen_setup_minion)
            if chosen_setup_minion == "Baron":
                outsider_count += 2
                townsfolk_count -= 2
            elif chosen_setup_minion == "Godfather":
                mod = random.choice([-1, 1])
                outsider_count += mod
                townsfolk_count -= mod
            elif chosen_setup_minion == "Xaan":
                outsider_count += 1
                townsfolk_count -= 1
            elif chosen_setup_minion == "Summoner":
                remove_demon = True
                townsfolk_count += 1

    if "Balloonist" in script_townsfolk and random.choice([True, False]):
        forced_townsfolk.append("Balloonist")
        mod = random.choice([0, 1])
        outsider_count += mod
        townsfolk_count -= mod

    if "Huntsman" in script_townsfolk and random.choice([True, False]):
        forced_townsfolk.append("Huntsman")
        if "Damsel" not in script_outsiders:
            script_outsiders.append("Damsel")
        forced_outsiders.append("Damsel")
        outsider_count += 1
        townsfolk_count -= 1

    if "Choirboy" in script_townsfolk and random.choice([True, False]):
        forced_townsfolk.append("Choirboy")
        if "King" not in script_townsfolk:
            script_townsfolk.append("King")
        forced_townsfolk.append("King")

    if "Hermit" in script_outsiders and random.choice([True, False]):
        outsider_count -= 1
        townsfolk_count += 1

    outsider_count = max(0, outsider_count)
    minion_count = max(0, minion_count)
    townsfolk_count = max(0, townsfolk_count)

    outsider_count = max(outsider_count, len(set(forced_outsiders)))
    minion_count = max(minion_count, len(set(forced_minions)))
    townsfolk_count = max(townsfolk_count, len(set(forced_townsfolk)))

    total_needed = townsfolk_count + outsider_count + minion_count + (0 if remove_demon else 1)
    while total_needed > len(players_simple) and townsfolk_count > len(set(forced_townsfolk)):
        townsfolk_count -= 1
        total_needed -= 1
    while total_needed > len(players_simple) and outsider_count > len(set(forced_outsiders)):
        outsider_count -= 1
        total_needed -= 1
    while total_needed > len(players_simple) and minion_count > len(set(forced_minions)):
        minion_count -= 1
        total_needed -= 1
    while total_needed < len(players_simple):
        townsfolk_count += 1
        total_needed += 1
    if total_needed != len(players_simple):
        await ctx.send("Setup modifiers created an impossible setup for this player count.")
        return

    if legion_mode:
        players.clear()
        for p in players_simple:
            players.append([p, player_count, "demon", "Legion", True, False, False])
            player_count += 1
        for p in players:
            await p[0].send(f"🎭 **Your role is:** Legion\n\n**Ability:** {demons['Legion']}")
        await ctx.send("Legion game assigned.")
        return

    current_game_simple = players_simple.copy()
    if not remove_demon:
        current_game_simple.remove(demon_player)

    try:
        minion_players = random.sample(current_game_simple, minion_count)
        for m in minion_players:
            current_game_simple.remove(m)
        outsider_players = random.sample(current_game_simple, outsider_count)
        for o in outsider_players:
            current_game_simple.remove(o)
    except ValueError:
        await ctx.send("Not enough players available for this setup.")
        return

    townsfolk_players = current_game_simple

    minion_roles = []
    for role in forced_minions:
        if role in script_minions and role not in minion_roles and len(minion_roles) < minion_count:
            minion_roles.append(role)
    remaining_minions = [r for r in script_minions if r not in minion_roles]

    outsider_roles = []
    for role in forced_outsiders:
        if role in script_outsiders and role not in outsider_roles and len(outsider_roles) < outsider_count:
            outsider_roles.append(role)
    remaining_outsiders = [r for r in script_outsiders if r not in outsider_roles]

    townsfolk_roles = []
    for role in forced_townsfolk:
        if role in script_townsfolk and role not in townsfolk_roles and len(townsfolk_roles) < townsfolk_count:
            townsfolk_roles.append(role)
    remaining_townsfolk = [r for r in script_townsfolk if r not in townsfolk_roles]

    try:
        minion_roles += random.sample(remaining_minions, minion_count - len(minion_roles))
        outsider_roles += random.sample(remaining_outsiders, outsider_count - len(outsider_roles))
        townsfolk_roles += random.sample(remaining_townsfolk, townsfolk_count - len(townsfolk_roles))
    except ValueError:
        await ctx.send("Not enough roles in script for this setup.")
        return

    players.clear()
    if not remove_demon:
        players.append([demon_player, player_count, "demon", demon_role, True, False, False])
        player_count += 1
    for i, m in enumerate(minion_players):
        players.append([m, player_count, "minion", minion_roles[i], True, False, False])
        player_count += 1
    for i, o in enumerate(outsider_players):
        players.append([o, player_count, "outsider", outsider_roles[i], True, False, False])
        player_count += 1
    for i, t in enumerate(townsfolk_players):
        players.append([t, player_count, "townsfolk", townsfolk_roles[i], True, False, False])
        player_count += 1

    if "Bounty Hunter" in townsfolk_roles:
        good_townsfolk = [p for p in players if p[2] == "townsfolk" and p[3] != "Bounty Hunter"]
        if good_townsfolk:
            evil_townsfolk = random.choice(good_townsfolk)
            evil_townsfolk[2] = "evil townsfolk"

    for p in players:
        channel, role_type, role = p[0], p[2], p[3]

    if role == "Drunk":
        possible_fake_roles = [r for r in script_townsfolk if r not in townsfolk_roles] or script_townsfolk
        fake_role = random.choice(possible_fake_roles)
        ability = townsfolk[fake_role]
        await channel.send(f"🎭 **Your role is:** {fake_role}\n\n**Ability:** {ability}")

    elif role == "Lunatic":
        shown_demon = demon_role if demon_role is not None else random.choice(script_demons)
        ability = demons[shown_demon]
        await channel.send(f"🎭 **Your role is:** {shown_demon}\n\n**Ability:** {ability}")

    else:
        ability = get_role_ability(role_type, role)
        await channel.send(f"🎭 **Your role is:** {role}\n\n**Ability:** {ability}")

# ---------------- SEATING ORDER ----------------
    seating_order = players_simple.copy()
    random.shuffle(seating_order)

    seating_output = "Seating Order\n"
    seating_output += "-------------------------\n"

    for i, player_channel in enumerate(seating_order, start=1):
        seating_output += f"{i}. {player_channel.name.title()}\n"

    await ctx.send(f"```{seating_output}```")

    await ctx.send("Roles assigned successfully.")


@bot.command()
async def grimoire(ctx):
    if ctx.channel.name != "storyteller-commands":
        await ctx.send("This command can only be used in #storyteller-commands.")
        return

    if len(players) == 0:
        await ctx.send("No game is currently running.")
        return

    groups = {
        "Demon": [],
        "Minion": [],
        "Outsider": [],
        "Townsfolk": []
    }

    for p in players:
        channel, position, alignment, role, living, poisoned, mad = p

        # Do not show dead players
        if not living:
            continue

        status = "Alive"

        if poisoned:
            status += " | Poisoned"

        if mad:
            status += " | Mad"

        line = f"{position} | {channel.name} | {role} | {status}"

        if alignment == "demon":
            groups["Demon"].append(line)
        elif alignment == "minion":
            groups["Minion"].append(line)
        elif alignment == "outsider":
            groups["Outsider"].append(line)
        elif alignment == "townsfolk" or alignment == "evil townsfolk":
            groups["Townsfolk"].append(line)

    output = "📖 **Grimoire**\n\n"

    for group_name, lines in groups.items():
        if lines:
            output += f"{group_name}\n"
            output += "----------------------------\n"
            output += "\n".join(lines)
            output += "\n\n"

    await ctx.send(f"```{output}```")


@bot.command()
async def kill(ctx, player_channel: str):
    if ctx.channel.name != "storyteller-commands":
        await ctx.send("This command can only be used in #storyteller-commands.")
        return
    for p in players:
        if p[0].name == player_channel:
            p[4] = False
            await ctx.send(f"💀 {player_channel} has died.")
            return
    await ctx.send("Player not found.")


@bot.command()
async def revive(ctx, player_channel: str):
    if ctx.channel.name != "storyteller-commands":
        await ctx.send("This command can only be used in #storyteller-commands.")
        return
    for p in players:
        if p[0].name == player_channel:
            p[4] = True
            await ctx.send(f"✨ {player_channel} has been revived.")
            return
    await ctx.send("Player not found.")


@bot.command()
async def poison(ctx, player_channel: str):
    if ctx.channel.name != "storyteller-commands":
        await ctx.send("This command can only be used in #storyteller-commands.")
        return
    for p in players:
        if p[0].name == player_channel:
            p[5] = True
            await ctx.send(f"☠ {player_channel} is now poisoned.")
            return
    await ctx.send("Player not found.")


@bot.command()
async def unpoison(ctx, player_channel: str):
    if ctx.channel.name != "storyteller-commands":
        await ctx.send("This command can only be used in #storyteller-commands.")
        return
    for p in players:
        if p[0].name == player_channel:
            p[5] = False
            await ctx.send(f"💧 {player_channel} is no longer poisoned.")
            return
    await ctx.send("Player not found.")


@bot.command()
async def mad(ctx, player_channel: str):
    if ctx.channel.name != "storyteller-commands":
        await ctx.send("This command can only be used in #storyteller-commands.")
        return
    for p in players:
        if p[0].name == player_channel:
            p[6] = True
            await ctx.send(f"😵 {player_channel} is now mad.")
            return
    await ctx.send("Player not found.")


@bot.command()
async def unmad(ctx, player_channel: str):
    if ctx.channel.name != "storyteller-commands":
        await ctx.send("This command can only be used in #storyteller-commands.")
        return
    for p in players:
        if p[0].name == player_channel:
            p[6] = False
            await ctx.send(f"🧠 {player_channel} is no longer mad.")
            return
    await ctx.send("Player not found.")


bot.run(token, log_handler=handler, log_level=logging.DEBUG)
