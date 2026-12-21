# Problem 55: Duplicate File Renamer
# A folder has files with repeated names. Rename duplicates like a(1).txt, a(2).txt while keeping the first as it is. Print the final list.
# Input ['a.txt','a.txt','b.txt','a.txt']
# Output ['a.txt','a(1).txt','b.txt','a(2).txt']

files = ['a.txt','a.txt','b.txt','a.txt']
counts = {}
result = []

for file in files:
    if file in counts:
        counts[file] += 1
        name, ext = file.split('.')
        result.append(f"{name}({counts[file]}).{ext}")
    else:
        counts[file] = 0
        result.append(file)

print(result)