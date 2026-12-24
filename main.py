import random
import time
from just_playback import Playback


playback = Playback()
#import playback to use it to play music , I used playback because it was the easiest and simplest to me




musicfile="music/massobeats - lush (royalty free lofi music).mp3"
playback.load_file(musicfile)
#load the music
playback.play()
#play it
playback.loop_at_end(True)
#loop it for as long as the player plays




inventory = ["Max Health Potion"]
#make the inventory a list, we can find a way to display during fights later and we should be able to store with .append() is it?, it is .append()
health = 100
attack = 10
agility = 15


monstersbeat = 0
level = 1 


runningchanceodds = 50
#base stats
def playerstats(s):
    global health
    global attack 
    global agility
    #make these stats global bc I was running into errors
    if s == "show stats":
         playerdata=[f"{health}",f"{attack}",f"{agility}"]
         #print(f"Your stats are the following\n Health: {health} Attack: {attack} Agility: {agility}")
         #0 should bring health
         #1 should bring attack power
         #2 should bring agility power
         return playerdata
    if s == "addtoagility":
         agility = agility + 5
         #if they put their points into agility
    if s == "addtoattack":
         attack = attack + 5
         #if they put their points into attack
    if s == "level up":
        #made specific function call for leveling
        agility =  agility + 2
        # every level their agility will increase by 2 
        attack = attack + 2 
        #their attack value will also increase by 2 points 
runningchance = 50 
monsterhealthmin = 1 
monsterhealthmax = 45
monsterattackmin = 15
monsterattackmax = 25
#not sure if I have to do this for it to be global but I defined the variables outside the function (with normal difficulty of course)


gameover = f"The game has ended, you beat {monstersbeat} monsters and your inventory was {inventory}. \n Your stats were {agility} agility and {health} health points"
# A little game over sumamry that will print in the exit()brackets like     exit(gameover)


def monster(x):
    global runningchanceodds
    global monsterhealthmin
    global monsterhealthmax
    global monsterattackmin
    global monsterattackmax
    #I needed to make everything global because then the changes would not actually save
    monster_list = ['Goblin', 'Mali Monkey', 'Germhood', 'Dreamteeth', 'Vampire Alligator', 'Terrtooth', 'Voodoohag', 'Helltalon', 'Titanic Jackal', 'Barren Hag', "Baka Boy", "Riceful Talon", "Davenhood", "Busterteeth", "Hivex Lion", "Riga Hag", "Dohahood", "Castries Divers", "LaPaz Jackal", "Bangui Bobcat", "Jakarta Jabiru"  ]
    if x == "change difficulty normal":

        monsterhealthmin = 1
        monsterhealthmax = 45
        monsterattackmin = 15
        monsterattackmax = 25
        runningchanceodds = 50
        #change it to normal before I had this with no if function so t would rin everythime monster() is called, which caused it to always be a normal fight even if it was meant to be extra hard 
    #making each minimum and maximum so it can change with the diffuclties 
    if x == "change difficulty hard":
        runningchanceodds =75
        monsterhealthmin = 27
        monsterattackmin = 23
        monsterattackmax = 35
        monsterhealthmax = 57
        #before I only raised the maximum but due to how maths works theree is still high odds to get low numbers especially when picking from 1-55 for example, so I also raised the minimums
    if x == "change difficulty extra hard":
        runningchanceodds=100
        monsterhealthmin = 37
        monsterhealthmax = 75
        monsterattackmin = 35
        monsterattackmax = 45
        #m
    if x == "fight":
        #Here it is using the global min and max variables in order for it to actually take effect
        #normal monster list above ^^^
        randomnumformonster=random.randint(0,20)
        #change this above^ based on the amount of items/monster names in monster_list
        #have a random mosnter chosen
        current_monster = monster_list[randomnumformonster]
        #This searches the list for the number of the mo0nster
        monsterhealth = random.randint(monsterhealthmin,monsterhealthmax)
        #apply the variables given from the difficulties chosen above, for example on normal mode it will be 1,45 above 
        #chooses a random number for their health and attack
        monsterattack = random.randint(monsterattackmin,monsterattackmax)
        #same thing that I explained above on the health mode, for example here on normal mode it will be 15,25 above.
        # before it was hardcoded, used variables to have difficulties changed easier
        thismonster=[f"{current_monster}",f"{monsterhealth}", f"{monsterattack}"]
        # 0 should bring the monster name 
        # 1 should bring health 
        # 2 should bring the attack

        #print(f"The monster you have encountered is a {current_monster}\n It's stats are the following Health: {health} attack: {attack}")
        return thismonster




def fightingloop(g):
    if g == "start fight":
        #pull monster and player datasheets
        playerdata=playerstats("show stats")
        monsterdata=monster("fight")
        #tell them what they are getting into 
        global inventory
        global monstersbeat
        global level 
        print(f"Your stats are the following\n Health: {playerdata[0]}, Attack: {playerdata[1]}, Agility: {playerdata[2]}")
        print(f"Your current inventory is {inventory}")
        print(f"You have beat {monstersbeat} monsters")
        print(f"Your current level is {level}")
        print(f"The monster you have encountered is a {monsterdata[0]} \n it's stats are the following Health:{monsterdata[1]}, Attack power: {monsterdata[2]}")
        #ask them if they would want to try to run
        fightorrunmonster=input("Would you like to fight (1) or run(2)? ")
        if fightorrunmonster != "1" and fightorrunmonster != "2":
            fightorrunmonster="1"
        if fightorrunmonster == "2":
            runningchance=int(playerdata[2])
            global runningchanceodds
            #print(runningchanceodds)
            yeschance=float(runningchance)
            runningchance=runningchance/runningchanceodds
            yesornorun=['yes','no']
            yeschance=1-runningchance
            yeschance=float(yeschance)
            yeschance=yeschance*10
            runningchance=runningchance*10
            #make it a chance out of 50 /50 and then multiply by ten (doesnt really make a difference but I did it to make it easier to troubleshoot and so I could view the chances easier/ I didnt really like the decimals)
            #I took account of the agility when deciding if they are able to run or not 
            #print(yeschance)
            #print(runningchance)
            #had to swap yeschance and runningchance below because for some reason it flips odds I think it has to do with my one minus theory.
            willyoubeabletorun=random.choices(yesornorun, [runningchance,yeschance], k=1)
            willyoubeabletorun=str(willyoubeabletorun)
            #had to strip because earlier it would provide a bracketed answer as we used a list like ['yes']
            willyoubeabletorun=willyoubeabletorun.strip("[]''")

            if willyoubeabletorun == "yes":
                #just letting them now they were able to run away
                print("You narrowly run away, consider getting your agility higher to have better chances when running away.")
            if willyoubeabletorun == "no":
                #they were unable to runaway
                print("You are unable to run away, it appears you have to fight\n consider getting a higher agility")
                fightorrunmonster="1"
        if fightorrunmonster == "1":
            print(f"You now have to fight the {monsterdata[0]}!")
            monsterhealth = monsterdata[1]
            monsterhealth = int(monsterhealth)
            #needed to convert to int here so the addition/ subtraction later on with the variables works seamlessly
            monsterattack = monsterdata[2]
            monsterattack = int(monsterattack)
            #needed to convert to int here so the addition/ subtraction later on with the variables works seamlessly
            monstername= monsterdata[0]
            playerhealth = playerdata[0]
            playerhealth=int(playerhealth)
            #needed to convert to int here so the addition/ subtraction later on with the variables works seamlessly
            playerattack = playerdata[1]
            playerattack = int(playerattack)
            #needed to convert to int here so the addition/ subtraction later on with the variables works seamlessly
            while monsterhealth != 0:
                if playerhealth < 0:
                    playerhealth = 0
                if playerhealth == 0 or playerhealth < 0:
                    print(f"You have died while fighting against the {monstername}\n")
                    #what happens if they get to 0 or negative health
                    print("GAME OVER, Consider playing again!")
                    print(f"You beat {monstersbeat} monsters ")
                    exit(gameover)

                
                print(f"Your health is {playerhealth}, the {monstername} currently has {monsterhealth} health points and does {monsterattack} damage.\n")
                print(f"Your current inventory is {inventory}")
                #letting them know whats going to happen
                fightorheal=input(f"Would you like to heal for 5 hp (capping at 100) (1) or attack the {monstername} for {playerattack} (2) or use an item in your inventory (3)")
                if fightorheal != "1" and fightorheal !="2" and fightorheal !="3":
                    fightorheal="1"
                #ask them what they would like to do 
                if fightorheal == "1":
                    if playerhealth != 100:
                        if playerhealth == 96 or playerhealth == 97 or playerhealth == 98 or playerhealth == 99:
                            playerhealth = 100
                            #dont want the player to exceed 100 health if they health at 99 or  100 for example 
                        else:
                            playerhealth = playerhealth + 5
                        #heal the player
                    if playerhealth == 100:
                        print("You already have 100 HP!!!")
                        #let them know nothing will happen as they have 100 hp already
                if fightorheal == "2":
                    chanceofcriticalhit= random.randint(0,100)
                    if chanceofcriticalhit < 20:
                        print("You had a critical hit (2x damage)")
                        attack = playerattack * 2 
                    else:
                        attack = playerattack
                    monsterhealth = monsterhealth - attack
                    # keep track of the monsters health when the player attacks the monster
                    if monsterhealth == 0 or monsterhealth < 0:
                        break
                    print(f"You attack the {monstername} for {attack}, the {monstername}'s health is now {monsterhealth}")   
                    #let them know exactly what happened 
                if fightorheal == "3":
                    print(f"Your inventory is {inventory}")
                    inventoryitemchoice= input("Which item from your inventory would you like to choose, respond with (1 for the first item and so on and so on).      ")
                    inventoryitemchoice=int(inventoryitemchoice)
                    inventoryitemchoice = inventoryitemchoice - 1 
                    #must subtract 1 s in lists the first choice is called by index 0
                    try:
                        actualinventoryitem=inventory[inventoryitemchoice]
                    
                    except IndexError:
                        print("There is no item in this slot, your turn will be skipped!")
                        continue
                    #if theres an index error thaen they inputted a number that does not fit the list 
                    if actualinventoryitem == "Max Health Potion":
                        playerhealth = 100
                        print(f"Your current health is now {playerhealth}")
                        inventory.pop(inventoryitemchoice)
                    if actualinventoryitem == "Strength potion":
                        playerattack = playerattack + 5
                        print(f"Your attack power is now {playerattack}, this is only for this fight")
                        inventory.pop(inventoryitemchoice)
                    if actualinventoryitem == "Monster Weakness Potion":
                        monsterattack = monsterattack - (monsterattack * 0.3)
                        print(f"The monster's attack damage is now {monsterattack}")
                        inventory.pop(inventoryitemchoice)
                    if actualinventoryitem == "Monster Instant Damage":
                        monsterhealth = monsterhealth - 25
                        print(f"The monster's health is now {monsterhealth}")
                        inventory.pop(inventoryitemchoice)
                    #actuall game theory of what all the potions do and how they are applied 
                chanceofdodgingmonster=random.randint(0,100)
                if chanceofdodgingmonster < 20:
                    playerhealth= playerhealth
                    print(f"You somehow dodged the monster's attack, Your health is now {playerhealth}")
                else:
                    playerhealth = playerhealth - monsterattack
                    print(f"The {monstername} attacks you, your health is now {playerhealth}.")
            print(f"You have defeated the {monstername}, Nice job!")
            monstersbeat = monstersbeat + 1
            print(f"You have now beat {monstersbeat} monsters")
            #let them know they defeated the mosnter ^^^^
            agilityorattack=input("You will gain 5 points toward whichever aspect you choose, Agility (1) or Attack power(2)?")
            if agilityorattack != "1" and agilityorattack != "2":
                agilityorattack="1"
                #set it to 1 as this means they put something that was not correct
            if agilityorattack == "1":
                playerstats("addtoagility")
                playerstats("show stats")
                print(f"Your 5 points toward agility have been added.")
                #show them their stats and add 5 to agility
            if agilityorattack == "2":
                playerstats("addtoattack")
                playerstats("show stats")
                print(f"Your 5 points toward attack have been added.")
                #show their stats and add 5 to attack
            print("Your health will recover by the next fight!")
            #it will heal as I set heaalth = 100 in the begginining and in fighting loop we set the variable to another name to have a temporary for while we fight
            #This is also why we have to call the functions to add to the variables as every variable is not global, it is also easier and organizaed thsi way

            if monstersbeat == 100:
                print("You beat 100 monsters wow!")
                #just something fun I decided to put here 
            if monstersbeat % 5 == 0:
                #percentage checks if the remainder so that we can see what it would be, this will make it so it only activated every 5 levels 5,10,15,20,etc as it is equal to 0 
                level = level + 1
                # increase their level by one as they have beat 5 monsters
                print(f"You have leveled up, your current level is {level}")
                #let them know tjhey have leveled up, I also need to explain how leeling works in the beggining when I explain the other stuff
                print("You have gained +2 attack and agility!")
                playerstats("level up")
                #run levevel up in the playerstats function 
                print("A random item has also been added to your inventory!")
                #give them an item for beating a boss --- should change this to every level so they get it ever level instead because then they will have too many items  (DONE)
                rewardtoaddtoinventory = ["Strength potion", "Max Health Potion", "Monster Weakness Potion", "Monster Instant Damage"]
                #give them a random potion and add it to their inventory list viz append() like I said earlier
                rewardtogive=random.choice(rewardtoaddtoinventory)
                inventory.append(f"{rewardtogive}")

            #add their stats and level them up after each level



def endlessfighting():
    print(f"The game will be played via your choices, where a scenario is given and you will enter (1) (2) or (3)")
    print(f"There are levels, you gain a level once you beat 5 monsters and there are also some perks from leveling up!")
    print(f"You also have an inventory.")
    print("If you need to leave at any point please use CTRL + C")
    whatdifficulty = input("What difficulty would you like, normal (1) or hard (2) or extra hard (3)")
    if whatdifficulty != "2" and whatdifficulty != "2" and whatdifficulty != "3":
        whatdifficulty = "1"
    if whatdifficulty == "1":
        monster("change difficulty normal")
        #do nothing because normal is already applied by default
    if whatdifficulty == "2":
        monster("change difficulty hard")
        #change the monsters stats to harder modes
    if whatdifficulty == "3":
        monster("change difficulty extra hard")
        #change the monsters stats to an even harder mode
        
    endlessfighting = True
    while endlessfighting == True:
        fightingloop("start fight")
            #start a fight with an infinite loop that will continue forever


    

#Below is the main story parts so there isnt really much for me to comment
print("Welcome to My text-based RPG game!\n")
print("The game will be played via choices (1) or (2) or (3) after a question you must write 1 or 2 or 3 anything else will take you through choice one\n")
print(f"There are also levels, you gain one level once you beat 5 bosses there are also some perks from leveling up.")
print(f"You also have an inventory!")
print(f"If you need to leave at any point please use CTRL + C")
#above shows the instructions and key parts like ending the game with ^c and inventory
monster("change difficulty normal")
musicornah = input("Would you like to have music off (1) or on (2), (it is on by default, music by massobeats - lush)")
if musicornah != "1" and musicornah != "2":
    musicornah="1"
if musicornah=="1":
    playback.stop()
if musicornah == "2":
    print("")
Endlessornormal = input("Would you like to play endless mode (where you will continously fight monsters) (1) or normal mode (beat the main story) (2)")
if Endlessornormal != "1" and Endlessornormal !="2":
    Endlessornormal = "1"
if Endlessornormal == "1":
    endlessfighting()
backstoryornah=input("Would You like the back story (1) or not (2)? ")
backstoryornah = str(backstoryornah)
if backstoryornah != "1" and backstoryornah !="2":
    backstoryornah="1"
#ask them if they would like the backstory, endlesss mode, and music ^^^
if backstoryornah == "1":

    print("Context: You wake up after a normal day, but for some reason you are on a random island you have never seen before.\n")
    print("You get out of a random bed and must dedcide where to go first")
    bathorclosed=input("Go to the Bathroom (1) or the closed door(2)?\n")

    if bathorclosed != "1" and  bathorclosed != "2":
        bathorclosed ="1"
    if bathorclosed == "1":
        print("You enter the bathroom there is nothing unusual, you also use the bathroom and go back to the closed door")
    if bathorclosed == "2":
        print("You inspect the closed door but do not discover anything.")


    #var=input("(1) (2)")
    print("You try the dorknob, and it opens into a dark hallway, the visibility is very low and you cannot see much. This is odd, you think, as you woke up to daylight and the window behind you shows the suns reflection from the ocean.\n")
    hallwayorwindow = input("You now have a choice if you would like to go through hallway (1) or jump out via the window(2)")
    if hallwayorwindow != "1" and hallwayorwindow != "2":
        hallwayorwindow = "1"
    if hallwayorwindow == "1":
        print("You explore through the dark hallway, cautious of any individuals, you walk through the dark hallway and at the end you feel a door.\n")
        print("You try to open the door but it does not budge and you hear yelling and footsteps coming through the door.\n")
        print("This scares you and you run back through the hallway and jump out the window\n")
    if hallwayorwindow == "2":
        print("you jump out of the window and you get shocked by how beautiful this island truly is, it seems like nature documentaries you used to watch.\n")
        print("This is not good news for you, however, as you are a teenager and want your normal life back, and this bizarre island means you are ridiculously far from home!\n")
    print("Behind you, you hear footsteps and someone yelling at you. This leaves you with another choice!\n")
    runortalk=input("Do you try to outrun the person behind you (1) or attempt to talk to the person (2).")
    if runortalk != "1" and runortalk != "2":
        runortalk = "1"
    if runortalk == "1":
        print("You run as fast and as far as you can, the person behind you also starts running after you!\n")
        print("Slowly but surely, the person behind you catches up to you and you start screaming scared that this person wants to harm you\n")
        print("Tired from running, you give up and decide to talk to this person")
    if runortalk == "2":
        print("You decide to talk to this individual, cautious that they may want to harm you\n")
    print("You say: Who are you and where am I!\n")
    print("Person says: އައި އޮންލީ ޓްރައި ހެލްޕް ޔޫ އައި ފެއިންޑް ޔޫ އިއްޔެ ނުރައްކާތެރި ދޯންޏެއްގައި (Foreign Language you don't understand)\n")
    print("You try to sign out that you don't understand.\n")
    print("The person understands and tries to sign to you that they want to give you food and help you out.\n")
    print("You trust and believe this individual and they guide you to the front of the house \n")
    print("They open the door and give you some tea and toast.\n")
    print("They also turn on the TV and it opens to a news broadcast.\n")
    print("As you watch the TV you see a map and your current location. For some reason it shows that you are in the MALDIVES!!\n")
    whotocall=input("You see a phone, do you want to call your family (1) or emergency services(2)\n")
    if whotocall != "1" and whotocall != "2":
        whotocall="1"
    if whotocall == "1":
        print("You call your family. The phone rings for a while and someone picks up!\n")
        print("You call out to them but instead you hear a rushed rustling and the sounds of the ocean as if they are in danger and the phone cuts to unavailable.\n")
        print("You get more worried and decide to call emergency services\n")
    if whotocall == "2":
        print("You dial the number you saw on the TV that says emergency.\n")
    print("You call emergency services, the phone rings and someone picks up, the speak in the foreign language from earlier and you try to tell them that you speak English \n")
    print("They tell you to wait in english and somebody else is on the phone who also speaks english (it's a little bit broken but it'll work), you explain to them what happens.\n")
    print("They explain to you that the maldives has seen an influx in human trafficking boats where it is likely that you came from there.\n")
    print("You ask them where you should go and what you should do.\n")
    print("They tell you that they will send a police officer to you, so you should just wait.\n")
    print ("The person you were with comes into the room and looks agitated with you and asks who you were on the phone with.\n")
    calltruthorlie=input("Do you lie to this individual and tell them that you were just playing with it (1) or continue to trust them and tell them that you were calling emergency services(2)\n")
    if calltruthorlie != "1" and calltruthorlie != "2":
        calltruthorlie="1"
    if calltruthorlie == "1":
        print("You lie to the individual and tell them you were just playing with it. They become skeptical of you and act very weird around you\n")
        print("The person goes away and puts something in their pocket and comes back, you become very scared, but you attempt to hide your feelings\n")
    if calltruthorlie == "2":
        print("You  tell them that you were calling emergency services as you wanted to know where you are and where your parents are.\n")
        print("The person says އައި ޑޯންޓް ހޭވް އެނީ ސެލް ސާވިސް އައި ވިލް ހެވް ޓު ޕޭ ލޮޓް (foreign language you don't know)\n")
        print("They try to signal that someone will beat you up but you don't fully understand.\n")
    print("You continue to watch TV and wait until someone comes to the house\n")
    print("After a while of waiting a cop car pulls up to the house and the person you were with starts hiding and signals you to hide with them.\n")
    hideorcops=input("Do you hide with the random person(1) or go to the police (2).\n")
    if hideorcops != "1" and hideorcops != "2":
        hideorcops="1"
    if hideorcops=="1":
        print("You go with the random person you just met this morning and hide with them. You try to signal why they are hiding but they are way to scared to help you or pay attention to you.\n")
        print("You become very scared and decide to hide from the cops and you hide with the random person, your not really sure why your hiding!\n")
        print("Meanwhile the cops are banging on the door and are very confused as to why you would call them and not answer the door.")
        print("The cops suddenly start screaming and yelling very loud and afraid, they are yelling މިއީ ޤާތިލުގެ ގެއެއް ނޫންހެއްޔެވެ؟. \n")
        print("Finally, the women that you were speaking earlier with over the phone yells: The police think that this is a house of a very known maldivian murderer please come out!\n")
        print("You feel very torn apart on what to do, but you know that the police are usually always right and the ones to trust so you decide to get up and walk out\n")
        print("As you get up the person that you were with this whole time decides to grab your arm and stops you from walking away. This increases your suspicion, so you decide to run as hard and fast as you can to the door and go outside\n")
    if hideorcops=="2":
        print("You walk the opposite way from the person's hiding area to the door.\n")
    print("You are now with the police who seem somewhat normal compared to everyone else you have interacted with.\n")
    print("The English officer whom you were speaking to earlier debriefs you on everything that has happened and you ask them where your parents likely are.\n")
    print("They tell you that they are not very sure and tell you that there has been a lot of weird stuff occuring in the Maldives recently\n")
    print("They tell you that there has been an increase in crime and human trafficking directly in the Maldives of all places\n")
    print("The Maldives used to be such a nice place to live and a key place for vacations but now it is one of the most feared.\n")
    print("They tell you that you must go to the embassy of your country by yourself as the police need to deal with the increase of crime\n")
#betweeen theis comment and the one before there is nothing to add as it is just print statements with the story 
# also if you wondered the other language I wrote is divehi is realll if you would like to translate it, it relates back to the story, what they are yelling above (މިއީ ޤާތިލުގެ ގެއެއް ނޫންހެއްޔެވެ؟.) translates to "Isn't this the house of the murderer?." according to google translate 
if backstoryornah == "2":
    print('\n')


#all of that above was kind of the backstory below is the parts where they kind of fight


print("Now for the RPG main parts, You will have some key decisions and you will also have to fight some monsters.")
print("Your goal is to find an embassy (so you can talk to a person who can help you) in the Maldives to find your home country")
rightorleftsplitend = input("The path you were left on has a split end, would you like to go right(1) or left(2)")
if rightorleftsplitend != "1" and rightorleftsplitend != "2":
    rightorleftsplitend = "1"
if rightorleftsplitend == "1":
    print("Nice! you have decided the right path.")
if rightorleftsplitend == "2":
    print("Interesting... you have decided to take the left path.")
print("You encounter your first monster, take into account your player stats and the monster's stats.")
fightingloop("start fight")
print("You are now left with a predicimant, as it is now night time.")
nighttimewhattodo=input("You are left with two options, take shelter in a nearby cave (1) or try to survive in the forest you have wandered into (2).\n")
if nighttimewhattodo != "1" and nighttimewhattodo != "2":
    nighttimewhattodo="1"
if nighttimewhattodo == "1":
    print("You enter the dark cave and try to make yourself comfortable ")
    print(" As you try to find a good sleeping spot, you come across a monster")
    #start a fight as monsters have found them 
    fightingloop("start fight")
    print("Well that was a tough fight.")
    print("You find the perfect spot to go to sleep and found materials to make a fire.")
    makeafireornot=input("Do you want to light a fire and then go to sleep (1) or silently go to sleep in the cold (2)")
    if makeafireornot!= "1" and makeafireornot != "2":
        makeafireornot == "1"
    if makeafireornot == "1":
        print("You have decided to light the fire")
        print("You sleep warm and cozy, but you wake up to the sound of growling.")
        print("It appears that the fire attracted a monster")
        fightingloop("start fight")
    if makeafireornot =="2":
        print("You decide to not light a fire.")
        print("Although it is cold, you dont have to deal with the chance of monsters being attracted to the fire.")
if nighttimewhattodo == "2":
    print("You wander throughout the forest but you can't find a good place to fall asleep.")
    print("After a while, you decide to just fall asleep on the forest ground.")
    print("This was not a good decision as a monster found you.")
    fightingloop("start fight")
    print("Although that was a tough fight, another monster pops up behind you!")
    fightingloop("start fight")
print("After you overcame the tough night, it is now daytime. You can now make some headway looking for the embassy")
print("You decide to find more civilization.")
print("As you enter the main city/town that you were in earlier it appears that there is no humans now but rather just monsters.")
print("As you continue to traverse through the run down town, you have to face a monster")
fightingloop("start fight")
print("You manage to make it back to the port where you were earlier. You see one boat with fellow humans, but the embassy is to your right and appears to have humans in the building.")
embassyorboat=input("Would you like to go the embassy(1) or join your fellow humans on the boat(2)")
if embassyorboat!= "1" and embassyorboat != "2":
    embassyorboat="1"
if embassyorboat =="1":
    print("You have chosen to go to the embassy, as you enter the embassy something feels off.")
    print("You enter the embassy, there is not a single person!!!")
    print("But rather there is a monster")
    print("Fighting these monsters really are tiring.")
    fightingloop('start fight')
    print("You rush outside to try and catch the boat")
    print("You just barely miss it and now you are stuck on the island alone and there's no one to help you")
    print("Game Over!")
    exit(gameover)
if embassyorboat == "2":
    print("There is one last monster blocking your path to the boat!")
    monster("change difficulty extra hard")
    fightingloop("start fight")
    #start a fight
    #make the monster extra hard mode as this is the final boss before they finish the game 
    print("You run after the boat yelling at the boat")
    print("The boat slows down and you are just barely able to get on. ")
    print("You are skeptical of the boat, not sure if you are on a trafficking boat or a boat with genuine individuals.")
    print("The boat arrives at the closest coast near it, which is India.")
    print("You are now in India!")
    print("You now must find an embsasy in India!")
    print("There appears to not be any monsters in India")
    print("After a decent time of looking around and talking, you run into the police who help guide you to your embassy")
    print("You are now returned to your beloved relatives and friends.")
    print("You have completed the game!")
    #I was planning to make it continue on and on from here but I decided it would be better to just jump to and endless option instead.
#just some story mode stuff above and some key decisions as they will decide what to do 
endlessornah = input("Would you like to try endless and continue, endless is where you will continously fight monsters? Yes(1) or No (2)")
if endlessornah != "1" and endlessornah != "2":
    endlessornah = "1"
if endlessornah == "1": 
    print("")
    endlessfighting()
if endlessornah == "2":
    exit(gameover, "you should play endless next time!")
#play endless or not (end their game if not/they dont wanna play anymore  )