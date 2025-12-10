from roulette import roulette

staten = {
    "staat1":  {
    "text":"""Compa zit bij de pond in Culemborg met zijn dikke 180er runner, al zijn vrienden lachen hem uit,
maar hij heeft schijt en hij meent het. Hij pakt zijn Lidl tasje met 3 redbulls en stokbrood met tonijn. 
""",
    "choices": {
        "Rij direct naar Belgie": "staat2",
        "Ga eerst tanken en haal extra snackjes bij de Aldi": "staat7"
               }
    },
 
"staat2":  {
    "text": """Bij de grens van België ziet de politie Compa die aan het headbangen is tijdens het rijden
Hij wordt staande gehouden bij de grens van Belgie.
De agent vraagt om papieren. Compa zegt ik heb alle papieren a sukkel ik ben Compa el Patron.
De agent moet lachen en laat hem los, maar ineens begint de runner een raar geluid te maken""",
    "choices": {
        "Gooi water op de motor": "staat3",
        "Bel een monteur": "staat4"

                }
    },
 
"staat3":  {
    "text": """Compa gooit water op de motor er komt direct een grote witte wolk uit.
Veel mensen denken dat het brand is.""",
    "choices": {
        "Wacht tot het stopt": "staat6",
        "Probeer te rijden terwijl het rookt": "staat11"

                }
    },
"staat4": {
    "text": """Een monteur met zonnebril en een gouden ketting komt aan.
Hij zei ‘’ik ben mahmoud ikke goedgoed jou scooter maken, vroeger ikke DJ en drugshandelaar ’’.
Hij maakt de Runner met ducttape en door een beetje erop te trappen""",
    "choices": {
        "Betaal hem en rij verder": "staat5",
        "Laat hem de Runner op de speciale manier GEKKKK maken": "staat8"
                }
    },
"staat5": {
    "text": """Compa komt in Frankrijk en hij ziet een vrouw die overvallen wordt.
Compa wilt natuurlijk de dag redden en KNALT tegen de dief aan.
De vrouw is superblij en een bijstaander geeft hem een beker wijn.""",
    "choices": {
        "Drink het": "staat9",
        "Zeg beleefd nee en rij verder": "staat10"
                }
   },
 
"staat6": {
    "text": """De rook is weg maar compa is verdwaald.
Zijn TomTom zegt “herberekenen”.
Hij ziet 2 wegen: een stoffig, een glad""",
    "choices": {
        "Neem de stoffige weg": "staat12",
        "Neem de gladde weg": "staat10"
                }
    },
 
"staat7": {
    "text": """Compa koopt croissants, benzine en 5 redbulltjes.
De kassier zegt: “succes het lukt je Compa”. Hij start zijn runner vol vertrouwen""",
    "choices": {
        "Rij richting Belgie": "staat2",
        "Rij via Duitsland, lijkt sneller": "staat13"
               }
    },
 
"staat8": {
    "text": """De DJ-monteur zet een jonko in de uitlaat en doet er een Volkswagen polo 2012 motorblok onder.
De scooter bromt als een straaljager.
Compa lacht “Ik vlieg bijna dit is gekkkkk” """,
    "choices": {
        "Test het meteen uit op de snelweg vol gas": "staat14",
        "Rij rustig verder richting Frankrijk": "staat5"
               }
    },
"staat9": {
    "text": """De wijn blijkt geen druivensap te zijn.
Compa rijdt in een rotonde en komt er 7 keer niet uit. Hij is helemaal duizelig.
Compa zegt “dit was zeker geen normaal drankje”. """,
    "choices": {
        "Neem de afslag achter de vrachtwagen met stokbroodjes ": "staat10",
        "Blijf rijden tot de Runner zelf stopt": "staat11"
               }
    },
"staat10": {
    "text": """De zon schijnt heerlijk, de weg is lang. Compa rijdt richting spanje, met een redbulltje in zijn hand.
Onderweg ziet hij een casino genaamt “El Jaspero” """,
    "choices": {
        "Speel roulette met 10 euro": "staat15",
        "Rij door naar de Algeciras": "staat16"
               }
    },
"staat11": {
    "text": """De Runner begeeft het midden op de snelweg.
Compa probeert het nog aan te duwen, maar hij rolt achteruit.
De camera valt, en het beeld stopt met opnemen.

SLECHT EINDE""",
    "choices": {}

    },
"staat12": {
    "text": """De stoffige weg leidt naar een verlaten dorp.
De oude man zegt: “Hey Compa uitkijken he!, de woestijn is een hele gevaarlijke plek”.
Compa knikt maar het boeit hem niks en rijdt verder. """,
    "choices": {
        "Ga richting de bergen": "staat16",
        "Luister naar de oude man zijn advies en keer terug": "staat5"
               }
    },
"staat13": {
    "text": """Compa rijdt door Duitsland met 160 km/u.
Hij begint helemaal te tweaken: “GEEN SNELHEIDSLIEMIET MATTIEE”. Plots is de tank leeg. """,
    "choices": {
        "Probeer de tank te vullen met Red Bull": "staat11",
        "Wacht op hulp": "staat16"
               }
    },
"staat14": {
    "text": """De Runner vliegt letterlijk door de lucht heen.
Compa begint hem helemaal te tweaken: “Wallah ik zei het nog dat die bijna vliegt”.
Uiteindelijk beland Compa ergens in oeganda terecht en wordt hij opgeofferd ergens in het bos.

CURSED EINDE""",
    "choices": {} 
},

 
    
 
"staat16": {
    "text": """Compa rijdt de boot in met zijn scooter in Algeciras.
Een Marokkaanse 3amo helpt hem te parkeren.
In Tanger stapt hij van de Runner, hij kijkt naar de zon en zegt: “Missie geslaagd.”

GOED EINDE""",
    "choices": {}
    },

"staat17": {  
    "tekst": """Compa begint te tweaken en wordt helemaal gek.
Hij heeft al zijn geld verloren door het gokken en gaat naar paramaribo toe om met blackas te chillen.
Diep in de nacht verraden de blackas hem en ze gooien hem in een put.

DEPRESSIEF EINDE""",
    "choices": {}

}
}

 
 



 
 
def start():
    staat = staat1
    print (staat["text"])
    for i in staat1["choices"]:
        print (i)
 
    keuze = input("welke kant ga je op ").lower()
    if keuze == "links":
        print (staat3["text"])
    elif keuze == "boven":
        print (staat2["text"])
    elif keuze == "rechts":
        print (staat2["text"])
    else:
        print(staat3["text"])     
def inputcheck(keuze,keuzes,huidigestaat):
    if keuze in keuzes:
        return keuzes[keuze], True
    else:
        return huidigestaat, False
def FSM(staat):
    while True:
        if staat == "staat15":
            win = roulette()
            if win == True:
                staat = "staat16"
            else:
                staat = "staat17"
        print(staten[staat]["text"])
        if staten[staat]["choices"] == {}:
            return None
        print()
        print("uw keuzes zijn")
        correctantwoord = False
        while correctantwoord == False:
            for keuze in staten[staat]["choices"]:
                print (keuze)
            invoer = input("wat is uw keuze ")
            staat, correctantwoord = inputcheck(invoer,staten[staat]["choices"],staat)

     
FSM("staat1")
