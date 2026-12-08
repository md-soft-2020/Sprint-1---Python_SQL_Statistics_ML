import re

def main():
    sentence = "hey,my_spacebar_is_broken"
    print(count_words(sentence))

def count_words(sentence):
    s = sentence.lower()
    pattern = "[a-z0-9]+(?:'[a-z]+)?"
    list_words = re.findall(pattern, s)
    occ_count = {x:list_words.count(x) for x in list_words}
    return occ_count

if __name__ == "__main__":
    main()