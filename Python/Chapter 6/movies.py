movies = {"superman":{
            "release year":1978,
            "director":"Richard Donner",
            },
        "superman":{
            "release year":2025,
            "director":"James Gunn",
            },
        "Mission: Impossible - The Final Reckoning":{
            "release year":2025,
            "director":"Christopher McQuarrie",
            }
}
for film, info in movies.items():
    year = info["release year"]
    director = info["director"]
    print (f"{film} was released in {year} and directed by {director}.")