import asyncio
import discord

TOKEN = "####" # 
SERVER_ID = 12345 

# state: (emoji, hex colour)
STATES = {
    "Abia":        ("🛍️", 0xE74C3C),
    "Adamawa":     ("⛰️", 0x3498DB),
    "Akwa Ibom":   ("🌴", 0x1ABC9C),
    "Anambra":     ("🏺", 0x9B59B6),
    "Bauchi":      ("🦁", 0xE67E22),
    "Bayelsa":     ("🐟", 0x2ECC71),
    "Benue":       ("🌾", 0xF1C40F),
    "Borno":       ("🌵", 0xD35400),
    "Cross River": ("🦍", 0x27AE60),
    "Delta":       ("🛢️", 0x2980B9),
    "Ebonyi":      ("🍚", 0xC0392B),
    "Edo":         ("🗿", 0x8E44AD),
    "Ekiti":       ("🏔️", 0x16A085),
    "Enugu":       ("⛏️", 0x7F8C8D),
    "Gombe":       ("🌄", 0xF39C12),
    "Imo":         ("🌳", 0x1F8B4C),
    "Jigawa":      ("🌽", 0xE5B80B),
    "Kaduna":      ("🚆", 0x5865F2),
    "Kano":        ("🕌", 0xE91E63),
    "Katsina":     ("🐎", 0xA84300),
    "Kebbi":       ("🎣", 0x00BCD4),
    "Kogi":        ("🌊", 0x3F51B5),
    "Kwara":       ("🏞️", 0x4CAF50),
    "Lagos":       ("🌆", 0xFF5722),
    "Nasarawa":    ("🌶️", 0xCDDC39),
    "Niger":       ("⚡", 0xFFC107),
    "Ogun":        ("🏭", 0x607D8B),
    "Ondo":        ("🍫", 0x795548),
    "Osun":        ("💧", 0x03A9F4),
    "Oyo":         ("🎓", 0x9C27B0),
    "Plateau":     ("🏔️", 0x009688),
    "Rivers":      ("🔥", 0xFF9800),
    "Sokoto":      ("📜", 0xB71C1C),
    "Taraba":      ("🍃", 0x8BC34A),
    "Yobe":        ("🐪", 0xBF9000),
    "Zamfara":     ("🥇", 0xFFD700),
    "FCT Abuja":   ("🏛️", 0x2E7D32),
    "Abroad":      ("🌍", 0x00ACC1),
}

client = discord.Client(intents=discord.Intents.default())

@client.event
async def on_ready():
    guild = client.get_guild(SERVER_ID)

    for state, (emoji, colour) in STATES.items():
        role_name = f"{emoji} {state}"

        for attempt in range(1, 6):
            try:
                roles = await guild.fetch_roles()
                if any(r.name == role_name for r in roles):
                    print(f"Skipped {role_name} (already exists)")
                    break

                await guild.create_role(
                    name=role_name,
                    colour=discord.Colour(colour),
                    mentionable=False,
                    hoist=False,
                )
                print(f"Created {role_name}")
                break
            except Exception as e:
                print(f"Attempt {attempt} failed for {role_name}: {e}")
                await asyncio.sleep(3 * attempt)
        else:
            print(f"GAVE UP on {role_name}")

        await asyncio.sleep(1)

    await client.close()

client.run(TOKEN)