continents = ["Africa", "Asia", "Europe", "North America", "South America", "Oceania"]

present = "Africa"
absent = "Antarctica"
print(f"Is {present!r} in the list?", present in continents)
print(f"Is {absent!r} in the list?", absent in continents)
print("Index of Europe:", continents.index("Europe"))
