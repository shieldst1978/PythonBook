cities = {"Munich":{
            "country":"Germany",
            "population":1600000,
            "fun fact": "Where the annual Oktoberfest is held"
            },
        "London":{
            "country":"United Kingdom",
            "population":8900000,
            "fun fact": "Home of the mighty Arsenal"
            },
        "New York City":{
            "country":"United States of America",
            "population":8258000,
            "fun fact":"Known as the big apple"
            }
}
for city, info in cities.items():
    country = info["country"]
    population = info["population"]
    fun_fact = info["fun fact"]
    print (f"{city} is a city in {country} with a population of {population}\nFun fact: {city} is {fun_fact.lower()}.")