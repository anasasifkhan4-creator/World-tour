"""
Asia
    India
        The land of diversity, with snowy peaks to tropical islands, India is beautiful
    Bhutan
        Being one of the most Isolated country, bhutan trades with and recognizes few countries.
    Iran
        One of the oldest place on Earth. Iran had superpower empires frequently. 
    Palestine
        The meeting place of 3 religions: Islam, Judaism and christianity, It called the holiest land on Earth
Africa
    Chad
        Chad is a landlocked country in Central Africa, known for its diverse cultures, vast deserts, and historical significance.
    Niger
        Niger is a landlocked country in West Africa known for its vast Sahara Desert, rich cultural heritage, diverse ethnic groups, and significant uranium resources.        
    Egypt
        Egypt is one of the oldest places in human history. From powerful pharohs to pyramids, its history is rich
    Kenya
        The home of many african animals from Lions to Elephants.
Europe
    UK
        Also known as the british, they colanized 99 countries around the globe.
    France
        Due to the french revelution, ideas of freedom and equality inspired many revelution revelutions in the world
    Malta
    Ireland
North America
    USA
    Canada
    Mexico
    Guatemala
Oceania
    Australia
        Australia — The largest country in Oceania. Known for unique wildlife, the Outback, and cities like Sydney and Melbourne
    New Zealand
        Two main islands, known for stunning landscapes, Māori culture, and being the filming location of Lord of the Rings.
    Fiji
        An archipelago of ~330 islands in the South Pacific. Major tourism hub, known for beaches and coral reefs.
"""




print("Welcome to the world tour!")
print("Please select the Continent you would like to visit ")
continent = int(input(" 1.Asia\n 2.Africa\n 3.Europe\n 4.North-America\n5.Oceania "))
if continent == 1:
    print("Thank you for choosing Asia.")
    country = int(input(" 1.India\n 2.Bhutan\n 3.Iran\n 4.Palestine "))

    if country == 1:
        print("The land of diversity, with snowy peaks to tropical islands, India is beautiful")
    elif country == 2:
        print("Being one of the most Isolated country, bhutan trades with and recognizes few countries.")
    elif country == 3:
        print("One of the oldest place on Earth. Iran had superpower empires frequently.")
    elif country == 4:
        print("The meeting place of 3 religions: Islam, Judaism and christianity, It called the holiest land on Earth")
    else:
        print("sorry we do not have that country yet")

elif continent == 2:
    print("Thank you for choosing Africa. ")
    country = int(input(" 1.Chad\n 2.Niger\n 3.Egypt\n 4.Kenya "))

    if country == 1:
        print("Chad is a landlocked country in Central Africa, known for its diverse cultures, vast deserts, and historical significance.")
    elif country == 2:
        print("Niger is a landlocked country in West Africa known for its vast Sahara Desert, rich cultural heritage, diverse ethnic groups, and significant uranium resources.")
    elif country == 3:
        print("  Egypt is one of the oldest places in human history. From powerful pharohs to pyramids, its history is rich")
    elif country == 4:
        print("The home of many african animals from Lions to Elephants.")
    else:
        print("sorry we do not have that country yet")
elif continent == 3:
    print("Thank you for choosing Europe.")
    country = int(input(" 1.UK\n 2.France\n 3.Malta\n 4.Ireland "))

    if country == 1:
        print("Also known as the british, they colanized 99 countries around the globe.")
    elif country == 2:
        print("Due to the french revelution, ideas of freedom and equality inspired many revelution revelutions in the world")
    elif country == 3:
        print("Malta is a small island nation in the central Mediterranean, located south of Italy and composed of three main islands: Malta, Gozo, and Comino. It’s known for its strategic location, ancient history, and dense population.")
    elif country == 4:
        print("Ireland is a North Atlantic island in Northwestern Europe, divided between the Republic of Ireland and Northern Ireland")
    else:
        print("sorry we do not have that country yet")
elif continent == 4:
    print("Thank you for choosing North America ")
    country = int(input(" 1.USA\n 2.Canada\n 3.Mexico\n 4.Guetemala "))

    if country == 1:
        print("The United States of America is a large, diverse federal republic in North America, made up of 50 states and a federal capital district, Washington, D.C.")
    elif country == 2:
        print("Canada is a large, diverse country in North America, known for its vast wilderness, multicultural society, and high quality of life.")
    elif country == 3:
        print("Mexico is a federal republic in southern North America, the third‑largest country in Latin America, and the world’s largest Spanish‑speaking nation.")
    elif country == 4:
        print("Guatemala is a Central American country known for its strong Indigenous Maya heritage, mountainous landscapes, active volcanoes, and a complex political history.")
    else:
        print("sorry we do not have that country yet")
elif continent == 5:
    print("Thank you for choosing North America ")
    country = int(input(" 1.Australia\n 2.New zealand\n 3.Fiji "))

    if country == 1:
        print("The largest country in Oceania. Known for unique wildlife, the Outback, and cities like Sydney and Melbourne. Population")
    elif country == 2:
        print("Two main islands, known for stunning landscapes, Māori culture, and being the filming location of Lord of the Rings.")
    elif country == 3:
        print("An archipelago of ~330 islands in the South Pacific. Major tourism hub, known for beaches and coral reefs.")
    else:
        print("sorry we do not have that country yet")
else:
    print("Sorry we do not have that continent in the list")