def sort_dictionaries(cc):
    def sort_on(char):
        return char["num"]

    sorted = []
    for e in cc:
        character = {}
        character["char"] = e
        character["num"] = cc[e]
        sorted.append(character)
    sorted.sort(key=sort_on, reverse=True)
    return sorted

def get_num_words(text):
    return len(text.split())

def get_chars_dict(text):
    chars = {}
    for c in text:
        lowered = c.lower()
        if lowered in chars:
            chars[lowered] += 1
        else:
            chars[lowered] = 1
    return chars

