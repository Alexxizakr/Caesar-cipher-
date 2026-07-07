up=["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
low=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t", "u","v","w","x","y","z"]
num=["0","1","2","3","4","5","6","7","8","9"]
sym=["!","@","#","$","%","^","&","*","(",")","-","_","=","+","{","]","[","]","|",";",":","'",'"',",","<",".",">","?","/"]
word=[]
index=[]
counter=0
bup=False
blow=False
bcheck=False
ccheck=False
text=str(input("Put in a word to cipher:"))
for letter in text:
    if letter in num or letter in sym:
        bcheck=False
    if letter in up or letter in low:
        bcheck=True
while not bcheck:
    print("Number and symbols must not be in the word")
    text = str(input("\nPut in a word to cipher:"))
    for letter in text:
        if letter in num or letter in sym:
            bcheck = False
        else:
            bcheck=True
for letter in text:
    if letter in up:
        bup=True
    if letter in low:
        blow=True
    if bup or blow:
        ccheck=True
    if not bup and not blow:
        ccheck=False
key=int(input("Enter a cipher key:"))
for letter in text:
    if letter in up:
        word.append(letter)
    if letter in low:
        word.append(letter)
    if letter==" ":
        word.append(" ")
for letter in word:
    counter = 0
    for i in low:
        if letter == i:
            index.append(counter)
        counter=counter+1
print(index)
for num in range(len(index)):
    if (index[num])==25:
        index[num]=key-1
    elif (index[num]+key)>25:
        index[num]=key-1
    elif index[num]+key<25:
        index[num]=index[num]+key

print(index)
print()
for num in range(0,len(index)):
    word[num]=low[index[num]]

print("OUTPUT:")
for letter in word:
    print(letter,end="")
