
data = input("enter text to convert in cipher: ")
cipher = ''
for ch in data:
    if not ch.isalpha():
        continue
    else:
        code = ord(ch) + 1
        if ch.isupper():
            if code > ord('Z'):
                code = ord('A')
        else:
            if code > ord('z'):
                code = ord('a')
        cipher += chr(code)

print(cipher)