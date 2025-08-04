c1 = "luke"
c2 = 'vader'
c3 = "r2d2"
c4 = 'c3po'
c5 = "yoda"
c6 = "chewy"


star_wars_characters = ["luke", 'vader', "r2d2", 'c3po', "yoda"]

print(star_wars_characters[0])
print(star_wars_characters[-1])

for item in star_wars_characters : 
    print(item.upper())


star_trek_characters = ["kirk", "spock", "mccoy", "scotty", "uhura"]

for item in star_trek_characters : 
    print(item.upper())

characters = [star_wars_characters, star_trek_characters]
print(characters)
print(len(characters))

for item in characters: 
    for other_item in item :
        print(other_item) 


english_to_spanish = {
    "hello": "hola",  
    "goodbye": "adiós",  
    "please": "por favor",
    "thank you": "gracias",
}

print(english_to_spanish["goodbye"])

english_to_spanish["yes"] = "sí"
english_to_spanish["no"] = "no"

if 'cat' in english_to_spanish:
    print(english_to_spanish['cat'])
else:
    print("The word 'cat' is not in the dictionary.")   


students = {}

students["Alice"] = ["Smith", 3.4, "Sophomore"]
students["Bob"] = ["Johnson", 3.8, "Junior"]
print(students) 
