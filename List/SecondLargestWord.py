s="Python is a programmining language"
w=s.split()
first=""
second=""
for n in w:
    if len(n)>len(first):
        second=first
        first=n
    elif len(n)>len(second) and len(first)>len(second):
        second=n
print(n)