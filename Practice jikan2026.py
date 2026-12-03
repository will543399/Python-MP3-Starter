import json

with open("Jikan.json", "r", encoding="utf-8") as f:
    data = json.load(f)

anime_list = data["data"]   # a list of 25 anime (each one is a dictionary)


# ------------------------------------------------------------
# Q1. Filtering and counting
# Print the title and score of every anime with a score
# greater than 9.0. Then print how many there were.
# ------------------------------------------------------------
'''
def titleprinting():
    for data in anime_list:
        if data["score"]>9:
            print(data["title"],data["score"])
titleprinting()


    '''



# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average score of all the anime
# in the list. Round the answer to 2 decimal places.
# ------------------------------------------------------------

def average():
    total=0
    for data in anime_list:
        total+=data["score"]  
    average=total//len(anime_list)
    print(average)
average()


# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title and episode count of the anime that has the
# most episodes.
# Hint: look closely at the "episodes" values. Does every
# anime have a number?
# ------------------------------------------------------------
'''
def titleprinting():
    
    greatest=0
    greatest_title=" "
    for data in anime_list:
        try:
            if data["episodes"]> greatest:
                greatest=data["episodes"]
                greatest_title=data["title"]
        
        except TypeError:
            continue
    print(greatest_title)        
    print(greatest)
titleprinting()


# ------------------------------------------------------------
# Q4. Nested lists
# Each anime has a "genres" list. Each item in that list is a
# dictionary with a "name" key (for example, "Comedy").
# Print the title of every anime that has the genre "Comedy".
# ------------------------------------------------------------
def genre():
    for data in anime_list:
        for genre in data["genres"]:
            if genre["name"]=="Comedy":
                print(data["title"])

genre()
'''