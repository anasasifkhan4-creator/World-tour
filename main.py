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
        The home of many african animals deom Lions to Elephants.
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
"""
print("Welcome to the world tour!")
print("Please select the Continent you would like to visit ")
continent = int(input(" 1.Asia\n 2.Africa\n 3.Europe\n 4.North-America"))
if continent == 1:
    print("Thank you for choosing Asia.")
    country = int(input(" 1.India\n 2.Bhutan\n 3.Iran\n 4.Palestine"))

    if country == 1:
        print("The land of diversity, with snowy peaks to tropical islands, India is beautiful")
    elif country == 2:
        pass
    elif country == 3:
        pass
    elif country == 4:
        pass
    else:
        print("sorry we do not have that country yet")

elif continent == 2:
    pass
elif continent == 3:
    pass
elif continent == 4:
    pass
else:
    print("Sorry we do not have that continent in the list")