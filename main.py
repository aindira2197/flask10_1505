movies = []

movie1 = {
    "name": "Avatar",
    "year": 2009
}

movie2 = {
    "name": "Titanic",
    "year": 1997
}

movie3 = {
    "name": "Interstellar",
    "year": 2014
}

movies.append(movie1)
movies.append(movie2)
movies.append(movie3)

for movie in movies:
    print(movie["name"], movie["year"])

for movie in movies:
    if movie["year"] > 2000:
        print("Yangi kino:", movie["name"])
