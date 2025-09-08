def get_num_words(book):
    number_of_words = book.split()
    return len(number_of_words)

def get_num_chars(book):
    char_count = {}
    for letter in book:
        lower_cased_letter = letter.lower()
        if lower_cased_letter not in char_count:
            char_count[lower_cased_letter] = 1
        else:
            char_count[lower_cased_letter] += 1
    return char_count

def sort_on(d):
    return d["num"]

def sort_chars(chars):
    items = [{"char": ch, "num": n} for ch, n in chars.items()]
    items.sort(reverse=True, key=sort_on)
    return items
    """
    count = []
    sorted_chars = {}
    for letter in chars:
        count.append(chars[letter])
    count.sort(reverse=True)
    for i in range(0, len(count)):
        for letter in chars:
            if count[i] == chars[letter]:
                sorted_chars[letter] = count[i]
    """