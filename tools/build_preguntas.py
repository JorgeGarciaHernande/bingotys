#!/usr/bin/env python3
"""Genera preguntas.json para la maratón. Estándar con opciones: (pregunta, [4 opciones], índice correcto).
Escritas (difíciles y emojis): (pregunta, respuesta, [también vale])."""
import json, os

CATS = [
    {"id": 1, "name": "Historia", "color": "#e8735a"},
    {"id": 2, "name": "Emojis", "color": "#e0b04a"},
    {"id": 3, "name": "Personajes", "color": "#7cc49a"},
    {"id": 4, "name": "Estudios y creadores", "color": "#6aa7d8"},
    {"id": 5, "name": "Hardware", "color": "#a98bd6"},
    {"id": 6, "name": "Frases y memes", "color": "#e8913f"},
]

MC = {
1: [
("¿En qué año salió el NES en Norteamérica?", ["1983","1985","1987","1990"], 1),
("¿Qué juego de Atari, símbolo de la crisis de 1983, terminó enterrado en un basurero de Nuevo México?", ["Pac-Man","Pong","E.T.","Asteroids"], 2),
("¿Qué empresa lanzó Pong en 1972?", ["Nintendo","Atari","Sega","Magnavox"], 1),
("Antes de los videojuegos, Nintendo fabricaba…", ["Relojes","Televisores","Cartas hanafuda","Juguetes de madera"], 2),
("¿Cuál fue la primera consola de Sony?", ["PlayStation","PSP","PS2","Walkman Game"], 0),
("¿Cuál fue la última consola que fabricó Sega?", ["Saturn","Dreamcast","Genesis","Game Gear"], 1),
("¿En qué año salió la Xbox original?", ["1998","2001","2003","2005"], 1),
("¿Qué juego de 2017, nacido de un mod de ArmA, popularizó los battle royale?", ["Fortnite","Apex Legends","PUBG","H1Z1"], 2),
("¿Qué portátil lanzó Nintendo en 1989?", ["Game Boy","Game Gear","Virtual Boy","Game & Watch"], 0),
("¿Qué empresa hizo la Genesis / Mega Drive?", ["Nintendo","Atari","Sega","NEC"], 2),
("¿Qué juego de arcade de 1980 tiene un personaje amarillo que come puntos?", ["Pac-Man","Galaga","Dig Dug","Frogger"], 0),
("¿En qué año salió Space Invaders?", ["1972","1978","1985","1991"], 1),
("¿Qué consola usaba el Expansion Pak para más memoria?", ["SNES","Nintendo 64","GameCube","Saturn"], 1),
("¿En qué año salió la versión completa (1.0) de Minecraft?", ["2009","2011","2013","2015"], 1),
("En el Donkey Kong de 1981, el héroe se llamaba \"Jumpman\". ¿Quién era?", ["Luigi","Mario","Wario","Link"], 1),
],
3: [
("¿Cómo se llama el hermano de Mario?", ["Wario","Luigi","Toad","Waluigi"], 1),
("¿Cómo se llama el protagonista de The Legend of Zelda?", ["Zelda","Link","Ganon","Epona"], 1),
("¿De qué saga es Master Chief?", ["Destiny","Gears of War","Halo","Doom"], 2),
("¿Cómo se llama el protagonista de God of War?", ["Ares","Kratos","Atreus","Zeus"], 1),
("¿De qué saga es Lara Croft?", ["Uncharted","Tomb Raider","Resident Evil","Perfect Dark"], 1),
("¿Quién es el villano principal de la saga Zelda?", ["Bowser","Ganondorf","Ridley","Sephiroth"], 1),
("¿De qué saga es Samus Aran?", ["Metroid","Star Fox","F-Zero","Kid Icarus"], 0),
("¿Cómo se llama el rival malvado de Mario con gorra amarilla?", ["Waluigi","Wario","Bowser Jr.","Kamek"], 1),
("¿De qué saga es Solid Snake?", ["Splinter Cell","Metal Gear","Hitman","Syphon Filter"], 1),
("¿Cómo se llama el zorro de dos colas amigo de Sonic?", ["Knuckles","Shadow","Tails","Amy"], 2),
("¿De qué saga es Dante, el cazademonios de abrigo rojo?", ["Bayonetta","Devil May Cry","Onimusha","Castlevania"], 1),
("¿De qué saga es Geralt de Rivia?", ["Dragon Age","The Witcher","Skyrim","Kingdom Come"], 1),
("¿De qué color es Kirby?", ["Amarillo","Rosa","Azul","Blanco"], 1),
("¿En qué juego es protagonista Arthur Morgan?", ["Red Dead Redemption 2","Mafia III","L.A. Noire","GTA V"], 0),
("¿Qué Pokémon tiene el número 1 de la Pokédex?", ["Pikachu","Bulbasaur","Mew","Charmander"], 1),
],
4: [
("¿Quién creó a Mario y The Legend of Zelda?", ["Hideo Kojima","Shigeru Miyamoto","Masahiro Sakurai","Satoru Iwata"], 1),
("¿Qué estudio desarrolló Elden Ring?", ["Bandai Namco","FromSoftware","Capcom","Square Enix"], 1),
("¿Quién creó la saga Metal Gear?", ["Hideo Kojima","Shinji Mikami","Hideki Kamiya","Yu Suzuki"], 0),
("¿Qué estudio hizo The Witcher 3?", ["Bethesda","BioWare","CD Projekt Red","Techland"], 2),
("¿Qué estudio hizo The Last of Us?", ["Insomniac","Naughty Dog","Santa Monica Studio","Sucker Punch"], 1),
("¿Qué compañía hace Grand Theft Auto?", ["Ubisoft","Rockstar Games","EA","Activision"], 1),
("¿Qué compañía desarrolla Fortnite?", ["Epic Games","Riot Games","Valve","Blizzard"], 0),
("¿Qué estudio desarrolla los juegos principales de Pokémon?", ["Game Freak","HAL Laboratory","Retro Studios","Intelligent Systems"], 0),
("¿Qué estudio hizo el primer Halo?", ["343 Industries","Bungie","Respawn","Valve"], 1),
("¿Quién creó Minecraft?", ["Markus \"Notch\" Persson","Gabe Newell","Toby Fox","Phil Spencer"], 0),
("¿Quién creó Kirby y Super Smash Bros.?", ["Masahiro Sakurai","Shigeru Miyamoto","Koji Kondo","Eiji Aonuma"], 0),
("¿Qué compañía hace Resident Evil y Devil May Cry?", ["Konami","Capcom","Sega","Koei Tecmo"], 1),
("¿Qué compañía hizo Half-Life?", ["id Software","Valve","Epic Games","Bungie"], 1),
("¿Qué estudio hizo Baldur's Gate 3?", ["BioWare","Obsidian","Larian Studios","inXile"], 2),
("¿Qué estudio hizo Hollow Knight?", ["Supergiant Games","Team Cherry","Matt Makes Games","Moon Studios"], 1),
],
5: [
("¿Cuántos botones de acción (A y B) tenía el control del NES?", ["2","3","4","6"], 0),
("¿Qué formato de juegos usaba el GameCube?", ["Cartuchos","Mini discos de 8 cm","CD normales","Blu-ray"], 1),
("¿Qué consola de Nintendo tenía dos pantallas?", ["Game Boy Advance","Nintendo DS","Virtual Boy","Wii U"], 1),
("¿Qué consola estrenó el control de movimiento llamado Wiimote?", ["Wii","Switch","GameCube","Wii U"], 0),
("¿Qué formato de disco usa el PS3?", ["DVD","CD","Blu-ray","UMD"], 2),
("¿De cuántos bits se le dice al Super Nintendo?", ["8","16","32","64"], 1),
("¿Qué accesorio de Xbox 360 detectaba tu cuerpo sin control?", ["PlayStation Move","Kinect","EyeToy","Wii Fit Board"], 1),
("¿Qué portátil lanzó Sony en 2004?", ["PS Vita","PSP","PocketStation","Xperia Play"], 1),
("¿Qué consola tenía un control con tres agarraderas en forma de \"M\"?", ["Nintendo 64","Saturn","Dreamcast","Jaguar"], 0),
("¿Qué consola usa Joy-Con?", ["Wii U","Switch","3DS","Wii"], 1),
("¿Qué empresa fabrica las tarjetas gráficas GeForce?", ["AMD","Intel","NVIDIA","Qualcomm"], 2),
("¿Qué consola sufría el famoso \"anillo rojo de la muerte\"?", ["PS3","Xbox 360","Wii","Xbox One"], 1),
("¿Qué portátil para PC lanzó Valve en 2022?", ["ROG Ally","Steam Deck","Legion Go","Ayaneo"], 1),
("¿Qué consola de Nintendo de 1995 mostraba todo en rojo y negro?", ["Virtual Boy","Game Boy Color","Pokémon Mini","Game & Watch"], 0),
("¿Qué formato usaban los juegos de la PSP?", ["Cartucho","UMD","MiniDVD","Tarjeta SD"], 1),
],
6: [
("\"It's dangerous to go alone! Take this.\" ¿De qué juego es?", ["Zelda","Final Fantasy","Dragon Quest","Metroid"], 0),
("\"The cake is a lie\" ¿de qué juego es?", ["Half-Life","Portal","BioShock","Minecraft"], 1),
("\"All your base are belong to us\" sale de…", ["Contra","Zero Wing","Metal Slug","Street Fighter II"], 1),
("\"Press F to pay respects\" es de…", ["Battlefield 4","Call of Duty: Advanced Warfare","Halo 3","Gears of War 2"], 1),
("¿Quién dice \"Hey! Listen!\"?", ["Navi","Tails","Cortana","Pikachu"], 0),
("\"Do a barrel roll!\" ¿de qué juego es?", ["F-Zero","Star Fox 64","Pilotwings","Ace Combat"], 1),
("\"Finish him!\" ¿de qué saga es?", ["Street Fighter","Tekken","Mortal Kombat","Smash Bros."], 2),
("\"Thank you Mario! But our princess is in another castle!\" ¿De qué juego es?", ["Super Mario Bros.","Super Mario 64","Mario Kart","Paper Mario"], 0),
("¿De qué juego es el \"Hadouken\"?", ["Tekken","Street Fighter","King of Fighters","Mortal Kombat"], 1),
("¿Qué es un \"speedrun\"?", ["Pasar el juego lo más rápido posible","Jugar sin morir","Jugar sin HUD","Correr en un juego de carreras"], 0),
("\"Praise the sun!\" ¿de qué saga es?", ["Elden Ring","Dark Souls","Bloodborne","Sekiro"], 1),
("El grito \"LEEROY JENKINS!\" nació en…", ["World of Warcraft","EverQuest","RuneScape","Diablo II"], 0),
("\"Wake up, Samurai. We have a city to burn.\" ¿De qué juego es?", ["Ghost of Tsushima","Cyberpunk 2077","Sekiro","Metal Gear Rising"], 1),
("¿Qué significa NPC?", ["Non-Player Character","New Player Content","Normal Power Combo","No Player Camera"], 0),
("\"Snake? Snake? SNAAAKE!\" ¿De qué saga es?", ["Metal Gear","Splinter Cell","Snake (Nokia)","Contra"], 0),
],
}

EMOJI_STD = [
("🍄👨‍🔧👸🐢","Super Mario Bros.",["Mario"]),("🦔💨💍","Sonic",["Sonic the Hedgehog"]),("🧱⛏️🐷🧟","Minecraft",[]),
("🗡️🛡️🧝‍♂️👸🔺","The Legend of Zelda",["Zelda"]),("⚡🐭🎒","Pokémon",[]),("🟡👻🍒","Pac-Man",[]),
("🚗🌴🔫💰🌆","Grand Theft Auto",["GTA"]),("🏝️🚌🪂🏗️🔫","Fortnite",[]),("🧟☂️🔫🏚️","Resident Evil",[]),
("🪓🧔👦🐺❄️","God of War",["God of War 2018"]),("🦍🛢️👨","Donkey Kong",[]),("🧱⬇️🎵🇷🇺","Tetris",[]),
("🐦😠🐷","Angry Birds",[]),("🌌🪖🔫👽💍","Halo",[]),("🐺⚔️👁️🃏","The Witcher 3",["The Witcher"]),
]

HARD = {
1: [
("¿Cómo se llamó la primera consola doméstica comercial (1972)?","Magnavox Odyssey",["Odyssey"]),
("¿En qué año se fundó Nintendo?","1889",[]),
("El \"Nintendo PlayStation\" iba a ser un accesorio para qué consola?","Super Nintendo",["SNES","Super Famicom"]),
("¿Quién era la mascota de Sega antes de Sonic?","Alex Kidd",[]),
("¿Qué consola de Atari de 1977 popularizó los cartuchos intercambiables?","Atari 2600",["Atari VCS"]),
("¿Cómo se llamaba el robot accesorio del NES?","R.O.B.",["ROB","Robotic Operating Buddy"]),
("¿Qué juego de 1997 llevó los RPG japoneses al mainstream en occidente?","Final Fantasy VII",["FF7","Final Fantasy 7"]),
("¿En qué año salió World of Warcraft?","2004",[]),
("¿Qué plataforma lanzó Valve en 2003?","Steam",[]),
("¿En qué ciudad de Nuevo México se desenterraron los cartuchos de E.T. en 2014?","Alamogordo",[]),
("¿Qué consola de Atari de 1993 se anunciaba como \"de 64 bits\"?","Atari Jaguar",["Jaguar"]),
("¿En qué universidad se creó Spacewar! (1962)?","MIT",["Massachusetts Institute of Technology"]),
("¿En qué país se creó Tetris (1984)?","Unión Soviética",["URSS","Rusia"]),
("¿Cómo se llamaba la versión japonesa del NES?","Famicom",["Family Computer"]),
("¿Qué juego venía con el NES junto a Duck Hunt en muchos paquetes?","Super Mario Bros.",["Mario Bros"]),
],
2: [
("🔥💀🛡️☀️","Dark Souls",[]),("👻🔦🏚️💚","Luigi's Mansion",[]),("🏰🌙🧛‍♂️💧🔔","Castlevania",["Symphony of the Night"]),
("🐐🏙️💥","Goat Simulator",[]),("🍰🤖🧪🌀","Portal",["Portal 2"]),("🤠🐴🏜️🌄","Red Dead Redemption",["Red Dead Redemption 2","Red Dead"]),
("🦋🌊⏪📸","Life is Strange",[]),("🪲🗡️🌑🔔","Hollow Knight",[]),("🍄🧟👨‍👧🦒","The Last of Us",[]),
("🐉🗣️🏔️⚔️","Skyrim",["The Elder Scrolls V"]),("🐸🚗🛣️","Frogger",[]),("🌻🧟🏡","Plants vs. Zombies",["Plants vs Zombies"]),
("🏴‍☠️🌊🦜⛵","Sea of Thieves",[]),("🏎️🍌🐢💣","Mario Kart",[]),("💀🍝❤️🐐","Undertale",[]),
],
3: [
("¿Cómo se llama el hermano gemelo de Dante?","Vergil",["Virgil"]),
("¿Cuál es el nombre de pila de Master Chief?","John",["John-117","John 117"]),
("¿Cómo se llama el villano de cabello plateado de Final Fantasy VII?","Sephiroth",[]),
("¿Cómo se llama el hijo de Kratos en God of War (2018)?","Atreus",["Loki"]),
("¿De qué saga es la frase \"War. War never changes\"?","Fallout",[]),
("¿Cómo se llama la IA villana de Portal?","GLaDOS",[]),
("¿Cómo se llama el líder del equipo Star Fox?","Fox McCloud",["Fox"]),
("¿En qué juego la frase \"Would you kindly\" es clave en la historia?","BioShock",[]),
("¿Cómo se llama el protagonista de Half-Life?","Gordon Freeman",["Gordon"]),
("¿Cómo se llama el villano de Far Cry 3 que habla de la \"definición de locura\"?","Vaas",["Vaas Montenegro"]),
("¿Cómo se llama el protagonista de Hades (2020)?","Zagreus",[]),
("En Resident Evil 4, ¿cómo se llama la hija del presidente que rescatas?","Ashley",["Ashley Graham"]),
("¿Cómo se llama la vampira alta de Resident Evil Village?","Lady Dimitrescu",["Alcina Dimitrescu","Dimitrescu"]),
("¿Cómo se llama el científico villano de Sonic?","Dr. Eggman",["Eggman","Robotnik","Dr. Robotnik"]),
("¿Cómo se llama el compañero de Banjo?","Kazooie",[]),
],
4: [
("¿Quién dirigió el primer Devil May Cry?","Hideki Kamiya",["Kamiya"]),
("¿Quién es el director de Dark Souls y Elden Ring?","Hidetaka Miyazaki",["Miyazaki"]),
("¿Quién creó Undertale?","Toby Fox",[]),
("¿Qué estudio creó Crash Bandicoot?","Naughty Dog",[]),
("¿Qué estudio creó el Spyro original?","Insomniac Games",["Insomniac"]),
("¿Qué presidente de Nintendo abría los Nintendo Direct con \"Directly to you\"?","Satoru Iwata",["Iwata"]),
("¿Qué estudio hizo Titanfall y Apex Legends?","Respawn Entertainment",["Respawn"]),
("¿Qué estudio hizo Hades?","Supergiant Games",["Supergiant"]),
("¿Cómo se llama el estudio de Kojima tras salir de Konami?","Kojima Productions",[]),
("¿Qué estudio polaco hizo Dying Light?","Techland",[]),
("¿Quién creó Tetris?","Alexey Pajitnov",["Pajitnov","Alexei Pajitnov"]),
("¿Qué compañía hizo Doom (1993)?","id Software",["id"]),
("¿Quién compuso la música de Super Mario Bros. y Zelda?","Koji Kondo",["Kondo"]),
("¿Qué estudio de Sega hace la saga Yakuza / Like a Dragon?","Ryu Ga Gotoku Studio",["RGG","Ryu Ga Gotoku"]),
("¿Qué estudio de Sony hizo Ghost of Tsushima?","Sucker Punch Productions",["Sucker Punch"]),
],
5: [
("¿Cómo se llamaba el procesador del PS3?","Cell",["Cell Broadband Engine"]),
("¿Cuál fue el nombre clave del Wii antes de salir?","Revolution",["Nintendo Revolution"]),
("¿Qué accesorio del Nintendo 64 hacía vibrar el control?","Rumble Pak",[]),
("Escribe el código Konami (usa flechas o palabras).","↑↑↓↓←→←→BA",["arriba arriba abajo abajo izquierda derecha izquierda derecha b a","up up down down left right left right b a"]),
("¿Cuánta RAM tenía el PS4?","8 GB",["8","8gb","8 GB GDDR5"]),
("¿Qué accesorio del SNES permitía jugar Game Boy en la tele?","Super Game Boy",[]),
("¿Cómo se llamaba la pistola de luz del NES?","Zapper",["NES Zapper"]),
("¿Qué consola tenía una memoria con pantallita (VMU) dentro del control?","Dreamcast",[]),
("¿Cómo se llamaba la portátil a color de Sega?","Game Gear",[]),
("¿Qué empresa diseñó los chips del PS5 y del Xbox Series X?","AMD",[]),
("La \"barra de sensor\" del Wii en realidad no detecta nada. ¿Qué tiene adentro?","Luces infrarrojas",["LEDs infrarrojos","infrarrojo","leds"]),
("¿Qué consola presumía el \"Blast Processing\" en sus comerciales?","Sega Genesis",["Mega Drive","Genesis"]),
("¿Cuánto pesaba el juego Super Mario Bros. (1985)?","40 KB",["40","40kb"]),
("¿Qué consola de Nintendo de 2012 tenía un control con pantalla táctil?","Wii U",[]),
("¿Cómo se llamaba la consola de 1993 que hacían Panasonic y otras marcas con el mismo estándar?","3DO",["3DO Interactive Multiplayer"]),
],
6: [
("¿Cómo se llama el famoso Pokémon glitch de Rojo y Azul?","MissingNo.",["MissingNo","Missingno"]),
("¿En qué juego existe el \"Minus World\", un nivel -1 al que llegas por un glitch?","Super Mario Bros.",["Mario Bros"]),
("¿En qué juego de Atari 2600 está uno de los primeros easter eggs: el nombre de su programador escondido?","Adventure",[]),
("¿Cómo se llama la tortuga en una nube que te rescata en Mario Kart?","Lakitu",[]),
("¿En qué app se hizo viral el meme \"Ugandan Knuckles\" (2018)?","VRChat",[]),
("¿De qué saga es la leyenda del \"Gandhi nuclear\"?","Civilization",["Sid Meier's Civilization","Civ"]),
("¿En qué juego el BLJ (salto largo hacia atrás) rompe las escaleras infinitas?","Super Mario 64",["Mario 64"]),
("¿Cuál es el videojuego más vendido de la historia?","Minecraft",[]),
("¿Qué compañía usaba el lema \"Genesis does what Nintendon't\"?","Sega",[]),
("¿Qué personaje de Street Fighter grita \"Yoga Fire\"?","Dhalsim",[]),
("¿En qué juego de NES el código Konami te daba 30 vidas?","Contra",[]),
("¿Qué Pokémon evoluciona en Gyarados?","Magikarp",[]),
("¿Qué shooter de 1996 hizo famoso el \"rocket jump\"?","Quake",["Team Fortress","TF2"]),
("¿Cómo se llama el pueblo donde empiezas en Pokémon Rojo y Azul?","Pueblo Paleta",["Pallet Town","Paleta"]),
("En la saga Souls, ¿qué mensaje sale en pantalla al morir?","YOU DIED",["Has muerto","You died"]),
],
}

out = {"version": 1, "cats": CATS, "q": []}
n = 0
def add(cat, diff, kind, text, answer, opts=None, alt=None):
    global n
    n += 1
    q = {"id": n, "c": cat, "d": diff, "k": kind, "t": text, "a": answer}
    if opts is not None: q["o"] = opts
    if alt: q["alt"] = alt
    out["q"].append(q)

for cat, items in MC.items():
    for t, o, a in items:
        assert len(o) == 4 and 0 <= a < 4
        add(cat, "s", "mc", t, a, opts=o)
for e, a, alt in EMOJI_STD:
    add(2, "s", "emoji", e, a, alt=alt)
for cat, items in HARD.items():
    for t, a, alt in items:
        add(cat, "h", "emoji" if cat == 2 else "open", t, a, alt=alt)

from collections import Counter
cnt = Counter((q["c"], q["d"]) for q in out["q"])
assert all(v == 15 for v in cnt.values()) and len(cnt) == 12, cnt
dst = os.path.join(os.path.dirname(__file__), "..", "preguntas.json")
with open(dst, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
print("ok", len(out["q"]), "preguntas")
