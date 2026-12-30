str1="listen"
str2="silent"
if len(str1) !=len(str2):
    print("not Anagram")
else:
    for char in str1:
        if str1.count(char)!=str2.count(char):
            print("not anagram")
            break
    else:
        print("anagram")
