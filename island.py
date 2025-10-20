import os
print()
intro_1 = input("Welcome to this Wordgame, first we wan't to teach you how to use this game. you will decide in the key moments of the history that will decide what final do you have\nIn order to make a choice and change the current course of the history or maintain it, and sometimes a third option you will need to select and input in you keyword the word of your election\nLet me show you an example\n\nThe word you have to choose are always all caps, but you don't worry about caps you just have to input the letters in the correct order, be carefull because a typo will discualify you choice and you will need to re run the game\nSelect beetween this two option to see if you understand.\nYou GOT it?\n").lower()
print()
play = False

if intro_1 == "got":
    os.system("cls")
    print("Good job and good luck enjoy your game\n\n\n\n\n\n")
    decision = input("You wake up in an Island completely alone and you don't remember how you got here, there is dark but you find two items: a CAMERA and a FLASHLIGHT. Which one do you want to pick up?\n").lower()
    if decision == "camera":
        os.system("cls")
        decision_1 = input("You pick up the camera and try to use it but the camera won’t turn on, however you see the light caused by a campfire at the other side of the island crossing a forest in the center of the island. You STAY or LEAVE?\n").lower()
        play = True
    elif decision == "flashlight":
        os.system("cls")
        decision_1 = input("You pick up the flashlight and turn it on, you only see the waves on the coast and what appear to be footsteps on the sand. However they appear to enter the forest in the center of the island it looks dangerous, you doubt if you should stay and search more things dropped or follow the footsteps. You FOLLOW or SEARCH?\n").lower()
        play = True
    else:
        os.system("cls")
        print(f'You yell {decision.upper()} to the forest. A grizzly bear attacks you. End of the adventure.')
else: 
    print("We just told you what happens in this situations")

if play:
    if decision_1 == "stay": 
        os.system("cls")
        decision_2 = input("You spend a few hours recollecting wood in the nearby and try to start a campfire but you can’t make it work with the poor visibility. A bit tired you sit down in the sand and suddenly you hear movement in the nearby forest\nThe sound approaches you quickly as you get up and prepare to anything, the sound suddenly stops just in front of you. You hear a human voice that says: Follow me. And then the sound returns but this time is getting away from you. You STAY or FOLLOW?\n").lower() 
        if decision_2 == "stay":
            os.system("cls")
            decision_3 = input("After the strange visit you come back to the mission of starting a campfire until you finally make it. The light of the fire helps you to look at your surroundings and you find the flashlight from before and pick up it, you try to turn it on and it works\nBegins to dawn and with the sun light you start to walk on the beach and in the distance, you can see something that looks like a boat. While you are walking towards the boat you see a pathway that goes through the forest, but you cannot see where it finish.\nWhen you arrive to the boat at the distance you can barely see another human into a mist waving his arms asking for you to come. Is your choice PATHWAY, BOAT or HUMAN?\n").lower()
            if decision_3 == "boat":
                os.system("cls")
                print("You inspect the boat and find a map of what appears to be the zone of the island, a bottle of water, food and oars for one person also, seeing the map you understand you are in a island of\nPolynesia, and that you are not far from a big island that have a city. Decided to save yourself you inspect the sea and the weathering; all is calm so you sail and start your way towards salvation.\nAfter a long day of after a long day of rowing and rowing you arrive at your destination absolutely exhausted. You walk trying to reach the city lights you see at the distance but you fall unconscious.\nYou wake up at a hospital, a good person finds you in the surroundings of the city and brought you to the hospital, you are saved.\nCongratulations!\nThe end")
            elif decision_3 == "human":
                os.system("cls")
                print("When you are approaching towards the human you realize is a native of the island, and fortunetely he speaks english. Once you are with him he shows you a bridge that takes you to another island with a city in it\nCarefully you and the man cross the bridge and arrive the bigger island and after walking a few minutes you start seeing the lights of the city\njoyful you turn back to thank the man for leading you there but you find that he’s no longer there\nFortunetely you are saved in a ctiy.\nCongratulations!\nThe end ")
            elif decision_3 == "pathway":
                os.system("cls")
                print("Following the path, you reach the other side of the island where there is another group of people that are lost in this island. They have a satellite phone and they have contacted with a cruise that will rescue us at the midday.\nIt is finally the hour and the cruise shows up just in time for rescuing you and your new friends.\nCongratulations!\nThe end")
            else:
                os.system("cls")
                print("Because of your lack of initiative the Human retires, the pathway is now full of animals and the weather is getting worse, you prepare yourself for passing another day in the island with no escape")
        elif decision_2 == "follow":
            os.system("cls")
            decision_3 = input("You start following the sound as quickly as you can, but you are fatigated for the efforts to the campfire and the sound starts get more and more far from you. You yell STOP but the other human just keeps traveling across the forest until you can’t hear it more.\nAfter walking around the forest, a long time, you can hear some people laughing and shouting far away from your position, you think they can be the ones of the campfire you see when you wake up. Which means that your little camp is in the opposite direction. You GO with the campfire or you COMEBACK to your place of beginning?\n").lower()
            if decision_3 == "go":
                os.system("cls")
                print("Slowly the sun starts to rise and the visibility improves by a lot. When you exit the forest and the people in the campfire sees you they invite you to come.\nFinally they receive you with a fresh cooked fish and tells you they contacted with a cruise that will come for all of us in the midday you are safe\nCongratulations!\nThe end")
            elif decision_3 == "comeback":
                os.system("cls")
                print("You comeback and to your starting place exausted and frustrated. You fall at the sand with no more energy to continue.\nToo bad\nThe end") 
            else:
                os.system("cls")
                print(f"You walk while repeating {decision_3} in your head nonstop till you slam your head with a tree you don't see and fall asleep")
        else:
            os.system("cls")
            print(f"Because of your extreme nervous and walking though the darkenss while shouting {decision_2.upper} you slide with the sand and hurt you head leaving you unconcius")
    elif decision_1 == "leave":
        os.system("cls")
        decision_2 = input("Travelling through the forest in the direction you remember saw the campfire you can hear something that gets closer to you in the vegetation.\nA bit nervous you shout Who is there? A human voice answers Follow me. You cannot see the person who is speaking to you but you hear him getting away. You FOLLOW or you CONTINUE towards the campfire? ").lower()
        if decision_2 == "follow":
            os.system("cls")
            decision_3 = input("Following the moving man in the forest is difficult due to the poor luminosity. But you do your best at it and finally you two exit the forest.\nThe man leads you to the coast of the island that has no sand but instead a mount of rocks that gives the zone more elevation compared to the restof the island\nThe man reveals at you as a native of the zone and tells you that you can exit the island by two ways at the moment\nCrossing a bridge that communicates this island with a bigger one with a city on it that is just next to this island but the mist won't let you see the bigger island\nOr there is a boat near here with space and oars for two and with that you might be able to arrive to the bigger island in 3 hours because you have to surround the island and disembark in a small port\nWhat would you like BRIDGE or BOAT?\n").lower()
            os.system("cls")
            if decision_3 =="bridge":
                print("bridge without info")
            elif decision_3 == "boat":
                print("After a long day of rowing and rowing you arrive at your destination absolutely exhausted. You walk trying to reach the city lights you see at the distance but you fall unconscious.\nYou wake up at a hospital, the man brought you to the hospital and now he is gone, you are saved.\nCongratulations!\nThe end")
            else:
                print("Tired of waiting you the man finally retires leaving you alone in the dark of the unknown part of the island")
        elif decision_2 == "continue":
            os.system("cls")
            decision_3 = input("You finally arrive at the campfire, there are 9 people around there. You approach toward them and act as gently as possible to have the best relation possible.\nThey offer you a fish like dinner and you accept it with joy. They tell you that they are trying to communicate with a satellite phone they have but they not receive response yet, the group decides to separate into three teams.\nOne team will stay right here and try with the satellite phone, another team will go searching in the beach for something useful maybe dropped with some torches\nand the last team will recollect more wood in the forest. What team would you be in, PHONE, SEARCH or WOOD?\n").lower()
            if decision_3 == "wood":
                os.system("cls")
                print("You and your new friends recollect wood until you can’t carry more and comeback to the campfire. The good new is that they were able to contact with a cruise and the cruise will rescue us in the midday.\nCongratulations!\nThe end")
            elif decision_3 == "phone":
                os.system("cls")
                print("You take turns with the rest for try to reach communication with someone, the hours pass. And it is like your 27th turn until finally a cruise answers the signals. You can talk with the captain and arraigned a rescue for the morning.\nThe rest of you reunites in the campfire to wait for the rescue that carries you and all your new friends out of the Island\nCongratulations\nThe end")
            elif decision_3 == "search":
                os.system("cls")
                decision_4 = input("With energy you and your new friends start searching for something useful and as the sun rises you can see at the distance what appears to be abandoned Boat, however it seems like only has capacity to 1 or 2 persons.\nThe people that were in the campfire yells at you to comeback, it appears they can have a solution\nWhat would you do BOAT or CAMPFIRE?\n").lower()
                if decision_4 == "campfire":
                    os.system("cls")
                    print("You comeback to the campfire. The good new is that they were able to contact with a cruise and the cruise will rescue us in the midday\nCongratulations!\nThe end")
                elif decision_4 == "boat":
                    os.system("cls")
                    print("You inspect the boat and find a map of what appears to be the zone of the island, a bottle of water, food and oars for one person also, seeing the map you understand you are in a island of the Polynesia, and that you are not far from a big island that have a city. Decided to save yourself you inspect the sea and the weathering; all is calm so you sail and start your way towards salvation.\nAfter a long day of rowing and rowing you arrive at your destination absolutely exhausted. You walk trying to reach the city lights you see at the distance but you fall unconscious.\nYou wake up at a hospital, a good person finds you in the surroundings of the city and brought you to the hospital, you are saved.\nCongratulations!\nThe end")
                else:
                    os.system("cls")
                    print("You loose in a pathetic form")
        else:
            os.system("cls")
            print(f"Screaming {decision_2.upper} to the sky leaves you dehidrated and you fall unconcius to the ground")
    elif decision_1 == "follow":
        os.system("cls")
        decision_2 = input("following the footsteps they start to enter on the forest, at that moment you hear something moving in the forest right where the footsteps enter the forest You slowly enter in the forest and light the fount of noice\nIt is another human that appears to be native of the island because of the clothes and fortunetely he speaks english\nThis man teels you that in order to get out of the island there is a small bridge that connects this island with another one where is a city\nBut because of the dark of the night and the mist is imposible to see without getting closer. If you follow him he will lead you to the city\nWhat would you do FOLLOW or CONTINUE by your own?\n").lower()
        if decision_2 == "follow":
            os.system("cls")
            decision_3 = input("The man lead you to the other side of the island and after walking for a few hours you finally arrived to the promised bridge\nIt looks old and dangerous, but in the other island you can see that there is light, and the native tells you that is the city lights and he tell you that if you feel more confortable you can use a boat instead of using the bridge\nWhat will be a BOAT or the BRIDGE?\n").lower()
            if decision_3 == "boat":
                os.system("cls")
                print("The man drives you around the beach again until you arrive at a small boat with a map on it and two rowings with a bit of fear you two jump on the boat and sail into the sea\nThe native drives the boat without hesitate and in a few hours you finally reach a part of the island where you can get off the boat, however while you were on the boat you saw the promised city, at the moment you touch the floor you fall asleep for exhaustion. You wake up safe in a hospital of the city where the native leave you\nCongratulations\nThe end")
            elif decision_3 == "bridge":
                os.system("cls")
                print("Carefully you and the native walk through the bridge and reach the other island where you can clearly see the promised city\nYou thank to the native, and he tells you that now he is comebacking to search others passengers of the plane crashed that are lost in that island too\nAnd now you remember what happened, you were on a plane with your friends when the plane has a failure and then you just wake up in the sand of the island\nWorried for your friends and for the rest of your memories you comeback with the native to rescue them all\nCongratulations\nThe end")
            else:
                os.system("cls")
                print("tired of waiting you the native comeback to the forest and you just sit in the sand.")
        elif decision_2 == "continue":
            os.system("cls")
            decision_3 = input("you continue exploaring the surroadings of the island, when you find a pathway entrance to the forest as long as where you can light with the flashlight it looks safe\nWhat would you do CONTINUE searching for the beach or FOLLOW the pathway?\n").lower()
            if decision_3 == "follow":
                os.system("cls")
                decision_4 = input("You follow the pathway through the forest and it lead you into a campfire where there are many others sharing a dinner\nThey inmediately notice your flashlight and invites you to come.\nWhat would you do GO with the campfire or IGNORE them?\n").lower()
                if decision_4 == "go":
                    os.system("cls")
                    print("Finally the people around the campfire receive you with a fresh cooked fish and tells you they contacted with a cruise that will come for all of us in the midday\nthey also said that we all were passengers on a plane that dissapear a day ago, so that explains a lot of things, but leaves some other doubts open\nCongratulations?\nThe end")
                else:
                    os.system("cls")
                    print("You continue walking through the island but suddenly your flashlight stops working. You are alone in the center of the island and don't know what to do")
            elif decision_3 == "continue":
                os.system("cls") 
                print("You continue walking through the island but suddenly your flashlight stops working. You are alone in the center of the island and don't know what to do\nToo bad\nThe end")
            else:
                os.system("cls")
                print("you suddenly went out of strength and fall asleep, maybe forever")   
        else:
            os.system("cls")
            print(f"Because of severe need to use a bathroom you yell {decision_2.upper} and go to discharge at a nearby tree, when you comback you are alone and you lost your flashlight.")
    elif decision_1 == "search":
        os.system("cls")
        decision_2 = input("You start searching in the surroundings from your initial point, you pick up the camera you saw earlier and notice it is out of batteries,\nhowever you could try to change the ones from the flashlight.\nWhat sould you do use the CAMERA or use the FLASHLIGHT\n").lower()
        os.system("cls")
        if decision_2 == "camera":
            decision_3 = input("You put the batteries in the camera and it turns on. It has some photos, you start looking through the photos and you find a lot of people you do not know hugging you in a plane\nand the same group of people in the Sydney airport of Australia It is very possible that are your friends.\nWhat should you do SEARCH for that people or STAY where you are?\n").lower()
            os.system("cls")
            if decision_3 == "search":
                decision_4 = input("After a long searching in the beach you decide to search in the other side of the island and when you are crossing through the forest you start hearing some cheers at the distance\nNow you are closer and you can see that there is a campfire in this side of the beach and the people around the campfire cheering are the same people you see in the photos and you think are your friends.\nWhat would you do GO with this possible friends of yours or CONTINUE by your own?\n").lower()
                os.system("cls")
                if decision_4 == "go":
                    print("You present to the campfire guys and they receive you and are amaze for hearing what happen with the camera and you reveal the fotos to them\nSmall pieces of eveybody memories comeback and you finally remember that all of you were on a vacational trip together and that everyone are good friends.\nEveryone is happy because know you remember almost everything until you got on the plane to visit the polinesia. you have no idea of where is the plane or how much time is elapsed since that last memory.\nHowever your firends tell you that they were able to contact with a cruise thanks to a satelite phone and that the rescue will arrive in the Morning\nCongratulations\nGood end")
                elif decision_4 == "continue":
                    decision_5 = input("Continuing by your own you exit the forest from a new area of the island that you don't recognize.\nFar away in the left corner of the island you can barely light a human making hand signs to you to come. And in the right side you can clearly see a boat that appears to have narrows on it.\nWhere should you go with the HUMAN or with the BOAT?\n").lower()
                    os.system("cls")
                    if decision_5 == "human":
                        print("When you reach to the human you notice is a native form the island and he seems very gently.\nAs you approach you can see a bridge bechind the man.\nWhen you arrive he shows you that by following the bridge you arrive to another island and he says that there is a small city in the other island. But this island is inhabitated.Carefully you and the native walk through the bridge and reach the other island where you can clearly see the promised city\nYou thank to the native, and he tells you that now he is comebacking to search others passengers of the plane crashed that are lost in that island too\nAnd now you remember what happened, you were on a plane with your friends when the plane has a failure and then you just wake up in the sand of the island\nWorried for your friends and for the rest of your memories you comeback with the native to rescue them all.\nCongratulations\nThe end ")
                    elif decision_5 == "boat":
                        print("You go to the boat and inspect it. You find a map of what appears to be the zone of the island, a bottle of water, food and oars for one person also, seeing the map you understand you are in a island of the Polynesia, and that you are not far from a big island that have a city. Decided to save yourself you inspect the sea and the weathering; all is calm so you sail and start your way towards salvation.\nAfter a long day of after a long day of rowing and rowing you arrive at your destination absolutely exhausted. You walk trying to reach the city lights you see at the distance but you fall unconscious.\n You wake up at a hospital, a good person finds you in the surroundings of the city and brought you to the hospital, you are saved.\nCongratulations!\nThe end")
                    else:
                        print("as you can not follow a simple instruction we gave you at the beginning you must restart the entire game to see the end")
                else:
                    print(f"unexpectedly you shout {decision_4.upper} loudly and the people of the campfire get scared and leave without you being able to see where they go")
            elif decision_3 == "stay": 
                decision_4 = input("A bit afraid from the situation you start trying to ignite a campfire with some woods near you. While you were trying to ignite the campfire something starts moving inside the forest.\nSuddenly stops in front of you but without exitting the forest. You hear a human voice that ask you to follow him.\nWhat should you do FOLLOW him or STAY at the beach?\n").lower()
                os.system("cls")
                if decision_4 == "follow":
                    decision_5 = input("The man is a native of the island and kindly leads you to the other side of the island where he shows yo the two posible routes for exiting the island and move to another island\nthat is right next to this one and is a lot bigger and has a city on it. The two option are an old bridge that doesn't looks very safe and a small boat with barely space for two passengers\nWhat will be BOAT or BRIDGE?\n").lower
                    os.system("cls")
                    if decision_5 == "boat":
                        print("You go to the boat and inspect it. You find a map of what appears to be the zone of the island, a bottle of water, food and oars for two persons\nAfter a long day of after a long day of rowing and rowing you arrive at your destination absolutely exhausted. You walk trying to reach the city lights you see at the distance but you fall unconscious.\nYou wake up at a hospital, The native brought you to the hospital, you are saved.\nCongratulations!\nThe end")
                    elif decision_5 == "bridge":
                        print("Carefully you and the native walk through the bridge and reach the other island where you can clearly see the promised city\nYou thank to the native, and he tells you that now he is comebacking to search others passengers of the plane crashed that are lost in that island too\nAnd now you remember what happened, you were on a plane with your friends when the plane has a failure and then you just wake up in the sand of the island\nWorried for your friends and for the rest of your memories you comeback with the native to rescue them all\nCongratulations\nThe end")
                    else:
                        print("oh so sad you need to restart when you were so close to final")
                elif decision_4 == "stay":
                    decision_5 = input("The rest of the night past off peacefully and in the morning you start searching for food but no plant of the forest seems like safe to eat. Suddenly you start listening the sound of a big ship and you start walking to see what is causing the sound\nExiting the forest you see a big cruise that appears to be rescuing the people that was in the campfire of the night.\nWhat should you do try to be RESCUED by the cruise too or STAY in the island?\n").lower()
                    if decision_5 == "rescued":
                        os.system("cls")
                        print("You start running towards the cruise and the people from the campfire sees you and make the cruise wait for you. Finally you are safe in the cruise and tomorrow in the morning you will be in Sydney Australia\nCongratulations!\nThe end")
                    else:
                        os.system("cls")
                        print("The rest of the day is peacefully you only fishh for food and drynk some coconut milk you found.\nIt doenst look like you can exit the island soon\nToo bad\nThe end")
                else:
                    print("oh so sad you need to restar when you were so close to final")
            else:
                print(f"You cannot procces the situacion and yell {decision_3.upper} to the sky until you can’t keep breathing and fall asleep")
        elif decision_2 == "flashlight":
            decision_3 = input("You dropped the camera and continue searching for anything usefull, you walked for a few hours in the dark until.\nYou see the light of a campfire in the other side of the forest and what appears to be something like a boat away of the campfire but in the same side of the forest.\nWhile you are crossing the forest in direction to the campfire and the boat you hear something moving near you, suddenly the sound stops and you hear follow me.\nWhat should you do FOLLOW the man, go to the CAMPFIRE or try the BOAT?\n").lower()
            os.system("cls")
            if decision_3 == "boat":
                print("You go to the boat and inspect it. You find a map of what appears to be the zone of the island, a bottle of water, food and oars for one person also, seeing the map you understand you are in a island of the Polynesia, and that you are not far from a big island that have a city. Decided to save yourself you inspect the sea and the weathering; all is calm so you sail and start your way towards salvation.\nAfter a long day of after a long day of rowing and rowing you arrive at your destination absolutely exhausted. You walk trying to reach the city lights you see at the distance but you fall unconscious.\n You wake up at a hospital, a good person finds you in the surroundings of the city and brought you to the hospital, you are saved.\nCongratulations!\nThe end")
            elif decision_3 == "campfire":
                print("Decided to interact with the campfire people you approach with them as gently and frienly as you can. You receive favour of them and they give you a fish to eat and explain you how you can be saved with they.\nThey have a satellite phone and they have contacted with a cruise that will rescue us at the midday.\nIt is finally the hour and the cruise shows up just in time for rescuing you and your new friends.\nCongratulations!\nThe end")
            elif decision_3 == "follow":
                print("You start spirnting towards the human and continue running for a few minutes until you exit the forest.\nWhen you reach to the human you notice is a native form the island and he seems very gently.\nAs you approach you can see a bridge bechind the man.\nWhen you arrive he shows you that by following the bridge you arrive to another island and he says that there is a small city in the other island. But this island is inhabitated.Carefully you and the native walk through the bridge and reach the other island where you can clearly see the promised city\nYou thank to the native, and he tells you that now he is comebacking to search others passengers of the plane crashed that are lost in that island too\nAnd now you remember what happened, you were on a plane with your friends when the plane has a failure and then you just wake up in the sand of the island\nWorried for your friends and for the rest of your memories you comeback with the native to rescue them all.\nCongratulations\nThe end")
            else:
                print("As you can't decide what to do you just sit down and start crying all day long")
        else:
            print("As you just have a hard dejá vú you fell at the floor out of strenght")
    else:
        os.system("cls")
        print("As you can't decide what to do you just sit down and start doing sandcastles all day long")


# \n  FINISHED





