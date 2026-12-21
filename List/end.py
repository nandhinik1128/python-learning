s = "abcdefghij"

print("Vowels:", end=" ")

for ch in s:
    if ch in "aeiou":
        print(ch, end=" ")

print()

print("Consonants:", end=" ")

for ch in s:
    if ch.isalpha() and ch not in "aeiou":
        print(ch, end=" ")