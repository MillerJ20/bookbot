def count_word(file):
    print("-------------- Word Count -------------")
    array = file.split()
    print(f"Found {len(array)} total words")

def count_letters(file):
    dict = {}
    array = file.split()
    for word in array:
        for c in word:
            c = c.lower()
            if c in dict:
                dict[c] += 1
            else:
                dict[c] = 1
    return dict

def pretty_print(dictionary):
    print("-------------- Character Count -------------")
    unsorted = make_array(dictionary)
    unsorted.sort(reverse=True, key=sort_on)
    for dict in unsorted:
        print(f"{dict['letter']}: {dict['num']}")
    
def make_array(dictionary):
    array = []
    for (key, value) in dictionary.items():
        subDict = {'letter': key, 'num': value}
        array.append(subDict)
    return array

def sort_on(items):
    return items["num"]
