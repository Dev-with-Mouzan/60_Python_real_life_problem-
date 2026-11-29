from collections import Counter
name= ["ALi", "Ali", "ALi", "Bob", "bob", "Charlie", "charlie", "Charlie"]

list_count=Counter(name)
for name, count in list_count.items():
    print(f"{name}: {count}")

print("winner with higest votes: ",max(list_count, key=list_count.get))