import random
def roulette():
    print ('compa is in casino gegaan, hij loopt direct naar de roulette tafel')
    geld = 10
    doorgaan = True
    while doorgaan == True:
        print ('je hebt',geld , 'chips' )
        chips = int(input('hoeveel chips wil je inzetten? '))
        keuze = input('wil je op kleuren of getallen zetten? ')
        if keuze == 'kleuren':
            kleur = input('de dealer vraagt welke kleur je wilt, rood of zwart? ')
            

        if keuze == 'getallen':
            getal = int(input('op welke getal wil je gokken? '))
            

        
        getallen = random.randint(0, 41)
        if getallen % 2 == 0:
            print ("\033[31;1m ",getallen)
        else:
            print ("\033[30;1m ",getallen)
        print("\033[m")
        if keuze == 'kleuren':
            if kleur == "rood":
                if getallen % 2 == 0:
                    print ('het getal was inderdaad rood JE HEBT GEWONNEN , je krijgt', chips * 2 ,'terug')
                    geld += chips
                else:
                    geld = geld - chips
                    print ('helaas je hebt verloren, je hebt nu', geld, 'chips')
            if kleur == "zwart":
                if getallen % 1 == 0:
                    print ('het getal was inderdaad zwart JE HEBT GEWONNEN , je krijgt', chips * 2, 'terug')
                    geld += chips
                else:
                    geld = geld - chips
                    print ('helaas je hebt verloren, je hebt nu', geld, 'chips')
        if keuze == 'getallen':
            if getal == getallen:
                print("Wow, je hebt het getal goed geraden, je krijgt", chips *39, 'terug!!!')
                geld += chips *39
            else:
                geld = geld - chips
                print ('helaas je hebt verloren, je hebt nu', geld, 'chips')
        
        if geld == 0:
            return False
        if geld > 25:
            return True
            
        
