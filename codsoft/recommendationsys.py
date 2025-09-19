data = {
    "movies": [
        {"id":1, "title":"Inception", "genres":["Sci-Fi","Action"]},
        {"id":2, "title":"The Matrix", "genres":["Sci-Fi","Action"]},
        {"id":3, "title":"Titanic", "genres":["Romance","Drama"]},
        {"id":4, "title":"Avengers", "genres":["Action","Adventure"]},
        {"id":5, "title":"The Notebook", "genres":["Romance","Drama"]},
        {"id":6, "title":"Interstellar", "genres":["Sci-Fi","Adventure"]}
    ],
    "books": [
        {"id":1, "title":"1984", "genres":["Dystopian","Political Fiction"]},
        {"id":2, "title":"Pride and Prejudice", "genres":["Romance","Classic"]},
        {"id":3, "title":"Dune", "genres":["Sci-Fi","Adventure"]},
        {"id":4, "title":"The Great Gatsby", "genres":["Classic","Tragedy"]},
        {"id":5, "title":"The Hobbit", "genres":["Fantasy","Adventure"]}
    ],
    "products": [
        {"id":1, "title":"iPhone 14", "genres":["Electronics","Smartphone"]},
        {"id":2, "title":"MacBook Air", "genres":["Electronics","Laptop"]},
        {"id":3, "title":"AirPods Pro", "genres":["Electronics","Audio"]},
        {"id":4, "title":"Kindle", "genres":["Electronics","Reading"]},
        {"id":5, "title":"Fitbit Charge", "genres":["Fitness","Wearable"]}
    ]
}

print("Choose category:")
print("1. Movies")
print("2. Books")
print("3. Products")

choice = input("Enter 1, 2 or 3: ").strip()

categories = {"1":"movies", "2":"books", "3":"products"}

if choice not in categories:
    print("Invalid choice")
    exit()

cat = categories[choice]
items = data[cat]

print("\nAvailable "+cat.capitalize()+":")
for i in items:
    print(str(i["id"])+". "+i["title"]+" ("+", ".join(i["genres"])+")")

liked = []
print("\nEnter liked item IDs one by one, type 'done' when finished:")

while True:
    val = input("ID: ").strip()
    if val.lower() == "done":
        break
    if not val.isdigit():
        print("Enter a number or 'done'")
        continue
    val = int(val)
    found = False
    for it in items:
        if it["id"] == val:
            found = True
            if val not in liked:
                liked.append(val)
                print("Added:", it["title"])
            else:
                print("Already added")
            break
    if not found:
        print("Invalid ID")

if not liked:
    print("No liked items, exiting.")
    exit()

liked_items = [it for it in items if it["id"] in liked]

print("\nYou liked:")
for it in liked_items:
    print("- "+it["title"]+" ("+", ".join(it["genres"])+")")

user_genres = []
for it in liked_items:
    user_genres.extend(it["genres"])

genre_freq = {}
for g in user_genres:
    genre_freq[g] = genre_freq.get(g,0)+1

rec = []
for it in items:
    if it["id"] in liked:
        continue
    score = sum(genre_freq.get(g,0) for g in it["genres"])
    if score>0:
        rec.append((it, score))

rec.sort(key=lambda x: x[1], reverse=True)

print("\nRecommendations:")
if not rec:
    print("No recommendations found")
else:
    for r in rec:
        print("- "+r[0]["title"]+" (score: "+str(r[1])+")")

print("\nThanks for using the Recommendations ! Enjoy 🥳")

