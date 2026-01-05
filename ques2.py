# Read input tuples from console
data = []
while True:
    try:
        line = input()
        if not line:
            break
        name, age, score = line.split(",")
        data.append((name, age, score))
    except:
        break

# Sort by name, then age, then score
data.sort(key=lambda x: (x[0], int(x[1]), int(x[2])))

print(data)
