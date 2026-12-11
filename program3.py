def remove(text):
    n = int(input("Enter the index to remove: "))
    a = ""
    for i in range(len(text)):
        if i != n:
            a += text[i]
    return a


text = input("Enter a string: ")
print(remove(text))