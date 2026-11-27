"""""
mode	মানে	     ফাইল না থাকলে	       ফাইল থাকলে
"r"	পড়া (read)   	error	          পড়ে
"w"	লেখা (write)	     বানায়          পুরনো সব মুছে নতুন লেখে
"a"	শেষে যোগ (append)	 বানায়	      পুরনোর শেষে যোগ করে

"w" নিয়ে সাবধান: ফাইলে আগে কিছু থাকলে সব মুছে যায়।
"""

#with দিয়ে খোলা (সবচেয়ে ভালো উপায়)
#open() করলে শেষে close() করতে হয়। ভুলে গেলে সমস্যা হয়। with ব্যবহার করলে নিজে থেকে বন্ধ হয়ে যায়:
with open("notes.txt", "w") as file:
    file.write("Hello Python\n")
    file.write("আমি ফাইল শিখছি\n")

#ফাইল পড়া
#পুরোটা একবারে:
with open("notes.txt", "r") as file:
    text = file.read()
    print(text)

#লাইন ধরে ধরে (for দিয়ে):
with open("notes.txt", "r") as file:
    for line in file:
        print(line.strip()) #this strip work like \n

#সব লাইন list-এ:
with open("notes.txt", "r") as file:
    lines = file.readlines()

print(lines)    # ['Hello Python\n', 'আমি ফাইল শিখছি\n']

#যোগ করা ("a" mode)
with open("notes.txt", "a") as file:
    file.write("নতুন লাইন\n")

# ফাইল না থাকলে error সামলানো
try:
    with open("data.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("ফাইলটা পাওয়া যায়নি")

#সংখ্যা সেভ করা
#ফাইলে শুধু লেখা (string) যায়। সংখ্যা লিখতে str(),
# পড়ে ব্যবহার করতে int() লাগে (type casting আবার কাজে লাগল):
balance = 10000

with open("balance.txt", "w") as file:
    file.write(str(balance))

with open("balance.txt", "r") as file:
    saved = int(file.read())

print(saved + 500)

#list সেভ করা
names = ["Rahim", "karim", "salam"]

with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

loaded = []
with open("names.txt", "r") as file:
    for line in file:
        loaded.append(line.strip())
print(loaded)

