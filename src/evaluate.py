import csv

from acronym_resolver import expand_acronyms

correct = 0
total = 0

with open("../data/test_set.csv", "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        total += 1

        sentence = row["sentence"]
        expected = row["answer"]

        result = expand_acronyms(sentence)

        if (
            len(result) == 1
            and result[0]["expansion"] == expected
        ):
            correct += 1

accuracy = (correct / total) * 100

print(f"Total Samples : {total}")
print(f"Correct       : {correct}")
print(f"Accuracy      : {accuracy:.2f}%")
