"""""
Error	                কখন হয়
ValueError	            int("abc")
ZeroDivisionError	    10 / 0
IndexError	            lst[10] (list-এ ৩টা জিনিস থাকলে)
KeyError	            d["phone"] (key নেই)
TypeError	            "a" + 5
NameError	            না বানানো variable ব্যবহার
"""

#try / except
try:
    age = int(input("age"))
    print("Your age is", age)
except:
    print("give number")

#নির্দিষ্ট error ধরা (ভালো অভ্যাস)
#শুধু except: লিখলে সব error ধরা পড়ে, আর আসল ভুল লুকিয়ে যায়।
try:
    age = int(input("বয়স: "))
    print("আপনার বয়স", age)
except ValueError:
    print("সংখ্যা দিন!")

#একাধিক except
try:
    a = int(input("প্রথম সংখ্যা: "))
    b = int(input("দ্বিতীয় সংখ্যা: "))
    print("ভাগফল:", a / b)
except ValueError:
    print("সংখ্যা দিন!")
except ZeroDivisionError:
    print("০ দিয়ে ভাগ করা যায় না!")

#else আর finally
try:
    n = int(input("সংখ্যা: "))
except ValueError:
    print("ভুল ইনপুট")
else:
    print("সফল:", n)         # error না হলেই চলে
finally:
    print("শেষ")             # error হোক বা না হোক, সবসময় চলে

#সবচেয়ে কাজের ব্যবহার: ঠিক ইনপুট না পাওয়া পর্যন্ত জিজ্ঞেস করা
#while আর try/except একসাথে:
while True:
    try:
        age = int(input("বয়স: "))
        break                      # সফল হলে loop থেকে বের
    except ValueError:
        print("ভুল! সংখ্যা দিন।")

print("আপনার বয়স", age)

#Function বানিয়ে সবখানে ব্যবহার
def get_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("wrong! give number please")

age = get_number("age: ")#get_number function একবার বানানো হয়েছে।
                         # age এর জন্য একবার ডাকা হয়েছে, marks এর জন্য আবার ডাকা হয়েছে।
marks = get_number("number: ") #দুবারই ভুল ইনপুট সামলায়।
print(age, marks)

#নিজে error তোলা: raise
def set_age(age):
    if age < 0:
        raise ValueError("বয়স ঋণাত্মক হতে পারে না")
    return age

try:
    set_age(-5)
except ValueError as e:
    print(e)        # বয়স ঋণাত্মক হতে পারে না

#ছোট প্রজেক্ট: নিরাপদ ক্যালকুলেটর
def get_float(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("wrong! give number please")

x = get_float("first number: ")
y = get_float("second number: ")
op = input("simble (+ - * /): ")

try:
    if op == "+":
        print("result:", x + y)
    elif op == "-":
        print("result:", x - y)
    elif op == "*":
        print("result:", x * y)
    elif op == "/":
        print("result:", x / y)
    else:
        print("wrong simble")
except ZeroDivisionError:
    print("not divided by 0")
