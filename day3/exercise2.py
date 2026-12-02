total = 0
count = 0

while True:
    n = int(input("number: "))
    
    if n == 0:
        break
        
    total += n
    count += 1

if count > 0:
    average = total / count
    print(f"average = {average}")
else:
    print("average = 0")