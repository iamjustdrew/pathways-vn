# The script of the game goes in this file.

#Name Defines
define player = Character("[playername]")
define a = Character("[characteraname]", who_color="#C789A2")
define b = Character("[characterbname]", who_color="#89C1C7")
define s = Character ("Unfamiliar Voice", who_color="#d0db2ff6")
define n = Character("███████")

#Character A Portraits
image a happy = im.Scale("Characters/Chara_A/A_1.png", 600, 900)
image a angry = im.Scale("Characters/Chara_A/A_2.png", 600, 900)
image a sad = im.Scale("Characters/Chara_A/A_3.png", 600, 900)

# Character B Portraits
image b happy = im.Scale("Characters/Chara_B/B_1.png", 600, 900)
image b angry = im.Scale("Characters/Chara_B/B_2.png", 600, 900)
image b sad = im.Scale("Characters/Chara_B/B_3.png", 600, 900)

# init/defaults
default characteraname = "Character A"
default characterbname = "Character B"
default a_friendliness = 0
default b_friendliness = 0

#Backgrounds
image bg night = "Backgrounds/Night.png"
image bg train = "Backgrounds/Train.png"


#SFX
define audio.positive_ping = "sfx/p_rel_up.wav"
define audio.negative_ping = "sfx/p_rel_down.wav"
define audio.phone_ring = "sfx/p_phone_1.wav"
define audio.phone_hang = "sfx/p_phone_2.wav"
define audio.died = "sfx/d_died.mp3"
define audio.phone_low = "sfx/phone_low.mp3"
#define music.disco = "music/Disco Ultralounge.mp3"
#define music.weasel = "music/Scheming Weasel faster.mp3"

#Persistant
default checked_phone = False
default checked_on_b = False

#Story Script Starts Here
label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg night

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    #show n neutral

    # These display lines of dialogue.

    n "This is a simple scenario written by me, ███████"

    n "Have fun and good luck!"


    scene bg train
    with dissolve

    "You wake up to the sound of metal creaking."
    "An unfamiliar ceiling looms above you."
    
    menu:
        "Look around the room":
            "You scan the room carefully."

        "Lay back down and close your eyes.":
            "You lay back down and close your eyes"
            "So this is how it all ends.... huh?"
            "It's a shame that you don't want to play along"

            jump game_over

    "As you look around, you notice that you've been relocated from your bed, to the middle of a stationary train car with a bunch of strangers."

    show a sad at center with dissolve
    "You see a young woman with a somewhat worried demeanor."
    hide a with dissolve

    show b sad at center with dissolve
    "You see a young man with a pensive expression on his face."
    hide b with dissolve

    "You try to recall what sequence of events could've possibly lead to you being in this room, but nothing immediate comes to mind"

    s "Hey, you! What's your name??"

    play music "music/Dispersion Relation.mp3" fadein 1.0

    # "Prompt user to input their name here"
    $ playername = renpy.input("What is your name?")
    $ playername = playername.strip()

    if playername == "":
        $ playername = "Generic Silent Protagonist"


    if playername == "Drew":
        "Ha."
        "I bet you think you're so funny by using my name."
        "Okay."
        "I'll play ball."

        s "[playername], huh?"
        a "That's quite the unusual name. My name is [characteraname]"

    else:
        s "[playername], huh?"
        a "That's quite the unusual name. My name is [characteraname]"

    show a sad at center, focus 
    with dissolve
    a "We all woke up on this train, just like you not too long ago"

    show a happy at center
    a "But it looks like so far everyone is getting along well."
    
    show a sad at center
    a "....for the most part...."

    

    "Her voice trails off as she glances towards the corner where a young man is sitting"

    show a sad at left, unfocus
    show b sad at right, focus
    with move
    
    b "Keep me out of this..."

    "[characteraname] looks away, clearly frustrated."
    show b sad at right, unfocus
    
    menu:
        "Reassure [characteraname]":
            
            player "I'm sure he's just having a hard time adjusting to this weird situation."

            show a happy at left, focus
            a "Yeah.... Thanks!"

            #Pushing player towards path a
            $ a_friendliness += 2
            play sound positive_ping
            show screen affinity_up(characteraname)
            pause 1.8
            hide screen affinity_up

        "Ask him if he's okay":
            show b happy at center, focus
            with dissolve
            b "I'm okay. Thanks."

            $ checked_on_b = True

            #Pushing player towards path b
            $ b_friendliness += 2
            play sound positive_ping
            show screen affinity_up(characterbname)
            pause 1.8
            hide screen affinity_up

        "Reassure both of them." if playername == "Drew":
            "I bet you thought you'd get to be friends with everyone after pretending to be me....."
            "But I don't really like that"
            "Sometimes you have to make enemies to make friends"
            jump game_over

    hide b with dissolve
    show a happy at center, focus
    with dissolve

    player "Maybe I can try calling someone on my cell phone?"

    a "We've all tried earlier, but you're more than welcome to try."

    "[characteraname] gives you a disapproving look. You consider that she might not approve of you trying to do so."

    menu:
        "Use your phone to call your parents":

            play sound phone_ring
            "You pull out your phone and attempt calling your parents"
            pause 3
     
            play sound phone_hang
            pause 2
            "It doesn't appear as if you're going to get a response"
            
            $ checked_phone = True

            #Pushing player towards path b
            show a angry at center
            $ a_friendliness -= 0.5
            play sound negative_ping
            show screen affinity_down(characteraname)
            pause 1.8
            hide screen affinity_down

        "If you've already tried, then I guess that it won't make much of a difference if I try":
            
            #Pushing player towards path a
            show a happy at center
            $ a_friendliness += 2
            play sound positive_ping
            show screen affinity_up(characteraname)
            pause 1.8
            hide screen affinity_up


    player "Maybe the guy from earlier has an idea? We haven't really checked with him to find a way out"

    a "Good idea, I'm going to see if I can find anything else in the train while you do that"

    hide a with dissolve
    "[characteraname] goes over to the far left corner of the train car to examine the doors"
    "You slowly walk over to the young man"
    
    play music "music/Beauty Flow.mp3" fadein 1.0

    if b_friendliness > 0:
        show b happy at center with dissolve
    else:
        show b angry at center with dissolve

    "Hey! I'm [playername]. What's your name?"

    if b_friendliness > 0:
        "The young man pauses for a moment as if to ponder if he should give you his name."
        b "My name is [characterbname]. Thanks for asking if I was okay earlier"
        
        menu:
            "No worries [characterbname], just wanted to be sure you were alright.":
                b "Thanks for showing your concern"

                $ b_friendliness += 1
                play sound positive_ping
                show screen affinity_up(characterbname)
                pause 1.8
                hide screen affinity_up

                "[characterbname] smiles at you, before turning away"

            "Anyone would have done it, no problem.":
                "[characterbname] nods at you in agreement, before turning away"
        
    else:
        "The young man glares at you."
        b "I don't really think you should be privy to that information."
        b "With that being said... leave me alone"
        "You feel as if you should not push your luck here."

        menu:

            "Apologize":
                $ b_friendliness += 2
                play sound positive_ping
                show screen affinity_up(characterbname)
                pause 1.8
                hide screen affinity_up

                b "Yeah, I just need to be alone right now."
            "Try to strike up small talk":
                "You try to strike up small talk with [characterbname]"
                
                show b angry at center
                "[characterbname] is glaring at you. You definitely should have not done this...."

                play sound negative_ping
                $ b_friendliness -= 1
                show screen affinity_down(characterbname)
                pause 1.8
                hide screen affinity_down
            "Just leave him be":
                "You decide it's best not to push the issue."
  


    hide b with dissolve

    if a_friendliness > b_friendliness:
        "You feel like [characteraname] trusts you more than the others."
        jump a_route
    elif b_friendliness > a_friendliness:
        "You feel like [characterbname] trusts you more than the others."
        jump b_route
    
    jump c_route

    return


#character a's route
label a_route:
    show a happy with dissolve
    "You are now on [characteraname]'s route"


    play music "music/Disco Ultralounge.mp3" fadein 1.0


    if a_friendliness >= 2 and not checked_phone:
        a "I get the feeling that you're someone I can rely on. Thanks for being here."
    elif a_friendliness >= 2:
        a "I get the feeling that I can rely on you."
    elif a_friendliness > 0:
        a "Well, you seem relatively reliable, so at least I'm not here on my own."
    elif a_friendliness > 0:
        a "Well... I guess we're stuck here together."
    else:
        a "Well, I guess it could be worse... maybe."

    return



#character b's route
label b_route:
    show b happy with dissolve
    "You are now on [characterbname]'s route."

    play music "music/Disco Ultralounge.mp3" fadein 1.0

    b "Have you checked your phone?"

    if checked_phone:
        player "Yeah, I did. No response at all"
    else:
        player "No, I haven't. Let me try it out."

        "You pull out your phone, and begin to unlock it..."
        play sound phone_low
        "and then the battery dies..."
        pause 2

        "What..."
        "Perfect..."
        "Timing...."

    if 0 <= b_friendliness < 2:
        b "Well, you seem relatively reliable, so at least I'm not here on my own."
    # Checked on B, Told B you wanted to ensure they were alright
    elif b_friendliness >= 2 and checked_on_b:
        b "Well, considering you checked in on me earlier, I'm glad to be here with someone like you."
    elif b_friendliness >= 2:
        b "I'm glad to be here with someone like you."
    else:
        b "Well, I guess it could be worse... maybe."
    return

# Check on b, didn't check phone for a, told b no problem
label c_route:

    "You are now on  ███████'s route."

    play music "music/Scheming Weasel faster.mp3" fadein 1.0

    n "How did you even end up here?????"
    n "Dude"
    n "You are being too nice to everyone."
    n "Look."
    n "I get that you don't want to offend anyone or that you're being personable here"
    n "But now everyone likes you equally."
    n "So this is my route. But I don't really want to get close to you or anything."
    n "Next time someone asks you for your name, tell them that you're 'Drew'."
    n "If you do that, I guess you can keep doing this whole 'make everyone happy thing.'"

    return

# game over dark souls reference for fun
label game_over:

    stop music fadeout 1.5

    scene black
    with fade

    play sound died

    pause 0.5

    show text "{size=80}{color=#ff0000}YOU DIED{/color}{/size}" at truecenter
    with dissolve

    pause 3

    hide text
    with dissolve

    menu:
        "Try Again":
            jump start

        "Quit":
            return
        
# Screens for affinity
screen affinity_up(name):

    frame:
        background "#0008"
        xalign 0.5
        yalign 0.2
        padding (20, 12)

        at popup_fade

        text "[name] Affinity Increased" color "#7CFF7C" size 32

screen affinity_down(name):

    frame:
        background "#0008"
        xalign 0.5
        yalign 0.2
        padding (20, 12)

        at popup_fade

        text "[name] Affinity Decreased" color "#ff6a6a" size 32



#affinity pop up fade
transform popup_fade:
    alpha 0.0
    linear 0.2 alpha 1.0
    pause 1.2
    linear 0.3 alpha 0.0


#Character portrait transitions
#transform left_slide:
#    xalign -0.3
#    yalign 1.0
#    linear 0.4 xalign 0.25

#transform right_slide:
#    xalign 1.3
#    yalign 1.0
#    linear 0.4 xalign 0.75

#Character focus states
transform focus:
    alpha 1.0

transform unfocus:
    alpha 0.7