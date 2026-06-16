f = open("data.txt","w")
f.write("Hello my name is John...")
f.close()
print("file Created")

f = open("data.txt","r")
print(f.read())
f.close()
print("file Read")

f = open("data.txt","a")
f.write("New line added...")
f.close()
print("file Append")