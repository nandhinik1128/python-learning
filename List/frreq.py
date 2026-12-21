a="nandhiniiiiii"
freq=" "
for ch in a:
    if ch in freq:
        freq[ch]+=1
    else:
        freq[ch]=1
print(freq)