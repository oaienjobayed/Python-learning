#এতদিন যেভাবে করতেন:
squares = []
for i in range(1, 6):
    squares.append(i * i)

print(squares)    # [1, 4, 9, 16, 25]

#List comprehension দিয়ে:
squares = [i * i for i in range(1, 6)]
print(squares)    # [1, 4, 9, 16, 25]

#আরও উদাহরণ
nums = [1, 2, 3, 4]

print([x * 2 for x in nums])           # [2, 4, 6, 8]
print([x + 10 for x in nums])          # [11, 12, 13, 14]

names = ["rahim", "karim"]
print([n.upper() for n in names])      # ['RAHIM', 'KARIM']

word = "hello"
print([c for c in word])               # ['h', 'e', 'l', 'l', 'o']

#even/big
"""""
আগে যেভাবে লিখতেন (জোড় আলাদা করা):
even = []
for x in nums:
    if x % 2 == 0:
        even.append(x)
"""""
nums = [5, 8, 3, 10, 7]

even = [x for x in nums if x % 2 == 0]
print(even)    # [8, 10]

big = [x for x in nums if x > 5]
print(big)     # [8, 10, 7]

#if/else থাকলে তা শুরুতে বসে (ternary-র মতো):
nums = [5, 8, 3, 10]

result = ["Even" if x % 2 == 0 else "Odd" for x in nums]
print(result)    # ['বিজোড়', 'জোড়', 'বিজোড়', 'জোড়']
