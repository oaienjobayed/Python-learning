#ছোট প্রজেক্ট: স্থায়ী To-Do List
#প্রোগ্রাম বন্ধ করে আবার খুললেও কাজগুলো থাকবে।
"""""
pass দিলে error চুপচাপ সামলে যায়, tasks খালি list-ই থাকে, আর return tasks ঠিকভাবে চলে। 
pass মানে "কিছু করো না"। এটা একটা ফাঁকা জায়গা ভরার নির্দেশ, 
যেখানে Python-এর নিয়মে কিছু একটা লিখতেই হয় কিন্তু আপনি কিছু করাতে চান না।
"""""
def load_tasks():
    tasks = []
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        pass                      # ফাইল না থাকলে খালি list
    return tasks

def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

tasks = load_tasks()

while True:
    print("\n1. কাজ যোগ  2. সব দেখুন  3. কাজ মুছুন  4. বের হন")
    choice = input("অপশন: ")

    if choice == "1":
        task = input("নতুন কাজ: ")
        tasks.append(task)
        save_tasks(tasks)
        print("যোগ হয়েছে ✅")

    elif choice == "2":
        if len(tasks) == 0:
            print("কোনো কাজ নেই")
        else:
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

    elif choice == "3":
        num = int(input("কত নম্বর মুছবেন? "))
        if num >= 1 and num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"'{removed}' মুছে গেছে")
        else:
            print("ভুল নম্বর")

    elif choice == "4":
        print("ধন্যবাদ!")
        break

    else:
        print("ভুল অপশন")

