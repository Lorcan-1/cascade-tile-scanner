
import os
import re
import time

TileNames = {
    "IntSchool": "Schoolyard",
    "IntHydroponics": "Agri-zone",
    "IntPark": "Albrecht park",
    "IntParkA": "Albrecht park",
    "IntShuttleBay": "Hangar",
    "IntCargoBay": "Cargo bay",
    "IntMelicaLab": "Glacial laboratory",
    "IntLunaroCourt": "Lunaro",
    "IntAmphitheatre": "Amphitheatre",
    "IntLivingQuarters": "Habitat",
    "IntIndoctrinationHall": "hall of legends",
    "IntCellBlockA": "Brig",
    "IntParkB": "Serenity",
    "IntParkC": "Angel roost",
}

ExoCount = {
    "icy Glacial laboratory": 3,
    "Glacial laboratory": 3,
    "hall of legends": 3,
    "Brig": 3,
    "Agri-zone": 3,
    "Serenity": 4,
    "Habitat": 3,
    "Lunaro": 3,
    "Angel roost": 4,
    "Amphitheatre": 3,
    "Albrecht park": 4,
    "Cargo bay": 3,
    "Hangar": 5,
    "Schoolyard": 4,
}

eelog = os.path.join(
    os.getenv("LOCALAPPDATA"),
    "Warframe",
    "EE.log"
)

TotalValue = 0
TileCount = 0
CooldownDeadline = None
FoundTiles = set()

with open(eelog, "r", encoding="utf-8", errors="ignore") as f:
    f.seek(0, os.SEEK_END)

    while True:

        if CooldownDeadline is not None:
            if time.time() < CooldownDeadline:
                time.sleep(0.1)
                continue

            f.seek(0, os.SEEK_END)

            CooldownDeadline = None
            FoundTiles.clear()

        line = f.readline()

        if not line:
            time.sleep(0.1)
            continue

        if "/Lotus/Levels/Zariman/" not in line:
            continue

        Match = re.search(
            r"/Lotus/Levels/Zariman/([^/\s\]]+)",
            line
        )

        if not Match:
            continue

        Asset = Match.group(1)

        if "Int" not in Asset:
            continue

        if Asset in FoundTiles:
            continue

        if Asset not in TileNames:
            continue

        FoundTiles.add(Asset)

        TileName = TileNames[Asset]
        TileValue = ExoCount.get(TileName, 0)

        if TileValue >= 4:
            Color = "\033[92m"
        elif TileValue == 3:
            Color = "\033[91m"
        else:
            Color = "\033[97m"

        print(f"{Color}Room: {TileName} | exos: {TileValue}\033[0m")

        TotalValue += TileValue
        TileCount += 1

        if TileCount == 3:
            if TotalValue > 11:
                print(f"\033[38;5;220mTotal exos: {TotalValue}\033[0m")
            else:
                print(f"Total exos: {TotalValue}")

            print("-" * 30)

            TotalValue = 0
            TileCount = 0
            CooldownDeadline = time.time() + 15
