from acronym_resolver import expand_acronyms

text = input("Enter sentence: ")

results = expand_acronyms(text)

if len(results) == 0:
    print("No acronym found")

else:

    for result in results:

        print("\nAcronym :", result["acronym"])
        print("Expansion:", result["expansion"])
        print("Meaning :", result["meaning"])