def rem(l, word):
    n = []
    for item in l:
        if not (item == word):
            n.append(item.strip(word))
    return n

l = [ "gagan"  , "udit" , "rohan" , "chaman"]

print(rem(l, "an"))