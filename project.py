import random
#This allows things to randomly generate
names = ["Leo", "Splurge", "Blorg", "Bobby", "Airc", "Patapim", "Eyad", "Kaiser", "Iasgi", "Bachira", "Egglert", "Bummings" , "Fredrick Faz" , "Kavin" , "Jayden" , "Nick" , "Arson" , "Keylen"]
howmany = int(input("How many?: "))
hair = ["Bald", "Blonde", "Brown", "Black", "Green", "Yellow", "Blue" , "Purple", "Orange", "Red" , "Long Brown" , "Long Black" , "Long Blonde" , "Short Brown" , "Short Black" , "Short Blonde"]
speed = ("Godspeed" , "Sluggish" , "Slow" , "Fast" , "Decently Fast" , "HOORIBLY Slow" , "Average" , "Very slow" , "Time Breaking")
power = random.uniform(1.0,501.0)
race = ["Mutant" , "Robot" , "Male" , "Female" , "Dragon" , "Symbiote" , "Fairy" , "Animatronic" , "Orc" , "Entity" , "Saiyan" , "Egoist" , "Demon" , "Curse" , "Serpent" , "Viltrumite"]
age = random.uniform(1.0,101.0)
job = ("True" , "False")
ability = ["Lifesteal" , "Invulnerability" , "Master Firebender" , "Warlock of Reality" , "Flight" , "Slightly Higher Jumps" , "Nothing" , "Poisonous Skin" , "Spike Manipulation" , "Omni Man" , "Copy" , "Thunderbolt" , "Human Magnet" , "Gun manipulation"]
intelligence = ["Albert Einstein would be cryin" , "Mid" , "Smart" , "Bum" , "Decent" , "About average" , "Below Average" , "Very Smart"]
weapon = ["Sword" , "Stick" , "Battle axe" , "Thors Hammer" , "Excaliber" , "Bone" , "Greatsword of 1000 Corpses" , "Bane of Tides" , "Poseidon's Trident" , "Sclae Whip" , "Poisonous Blow dart" , "Artemis's Bow" , "Ares's Sword" , "Yasopp's Gun" , "Luffy's Devil Fruit" , "Death Note" , "Goku's Super Saiyan" , "Railgun" , "Cannon from the Civil War" , "Ants"]
#These are my traits, they explain what my NPC's can inhabit.
for amount in range(0,howmany):
#Runs as many times as the user input which allows for the amount chosen.
    print("Hair: ", random.choice(hair))

    print("Speed: ", random.choice(speed))

    print("Power: ", power)

    print("Race: ", random.choice(race))

    print("Age:" , age)

    print("Job?:" , random.choice(job))

    print("Ability: ", random.choice(ability))

    print("IQ: ", random.choice(intelligence))

    print("Combat Weapon: ",random.choice(weapon))

    print("Name: ", random.choice(names))
    print()
#These print statments select a random trait from all my different NPCs

##What are they used for?
#These NPCs can be used for some ideas for a video game such as Roblox or Minecraft. The randomness makes them unique!



