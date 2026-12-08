import re
import json
import sys


if len(sys.argv) != 3:
    sys.exit("You should have 3 argements")
elif sys.argv[1].find(".txt") == -1:
    sys.exit("Your 2nd argument should be your txt file name")
elif sys.argv[2].find(".json") == -1:
    sys.exit("Your 3rd argument should be your json file name")


def main():
    file = "input.txt"
    print(word_count(file))

def word_count(file):
    # Reading the file
    lines = []
    with open(file, "r", encoding= "utf-8") as f:
        for line in f:
            lines.append(line.rstrip().lower())

    # Making the full text in the file as a one big sentence
    sentence = "".join(lines)

    # Grabbing the occurence
    pattern = "[a-z0-9]+(?:'[a-z]+)?"
    list_words = re.findall(pattern, sentence)

    # Counting the occurrencies
    occ_count = {x:list_words.count(x) for x in list_words}

    # Writer in my json file
    with open("counts.json", "w") as f:
        json.dump(occ_count, f, indent= 2)
    return "words count solved!"
if __name__ == "__main__":
    main()
