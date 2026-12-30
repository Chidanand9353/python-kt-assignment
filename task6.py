sen= input("enter a sentence:")
words=sen.split()
longest="" 
for word in words:
    if len(word) > len(longest):
        longest=word

print("longest word:",longest)
