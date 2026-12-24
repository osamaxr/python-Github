try:
 file_name=input("Enter file name:")
 with open(file_name,"r") as file:
    text=file.read()

except FileNotFoundError:
    print("No File found")
    exit()

letter=0
num=0
space=0
special_ch=0

for ch in text:
    if ch.isalpha():
        letter=letter+1
    elif ch.isdigit():
        num=num+1
    elif ch==" ":
        space=space+1
    elif not ch.isalpha() and not ch.isspace() and not ch.isalnum():
        special_ch=special_ch+1

print("Letters=",letter)
print("Numbers=",num)
print("Spaces=",space)
print("Special Characters=",special_ch)


total=0
for ch in text:
    if ch in text:
        total=total+1
    else:
        print("No Words")
print("total words:",total)

Lines=text.splitlines()
print("Total lines",len(Lines))

total_vowels=0
for vowel in "aeiou":
    number=text.lower().count(vowel)
    print(vowel,":",number)
    total_vowels=total_vowels+number
print("Total Vowels=",total_vowels)

consonants=0
for ch in text.lower():
    if ch.isalpha()and ch not in "aeiou":
        consonants=consonants+1
print("Total consonents =", consonants)

import string
for punctuation in string.punctuation:
    text=text.replace(punctuation,"")

words=text.split()
frequency={}
for word in words:
    if word in frequency:
        frequency[word]=frequency[word]+1
    else:
        frequency[word]=1

# print("Repeated words:")
# for word,number in frequency.items():
#     print(word,"=",number)

top_words=sorted( frequency,key=frequency.get,reverse=True)
print("Top 5 words")
for word in top_words[:5]:
    print(word,"=",frequency[word])