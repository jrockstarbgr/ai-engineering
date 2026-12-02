lower = int(input("Enter lower: "))

if lower < 0:
    print("range not valid")
else:
    upper = int(input("Enter upper: "))
    
    if lower > upper:
        print("range not valid")
    else:
        sum = 0
        
        for n in range(lower, upper + 1):
            if n > 1:
                is_prime = True
                for i in range(2, int(n ** 0.5) + 1):
                    if n % i == 0:
                        is_prime = False
                        break
                if is_prime:
                    sum += n
                    
        print(sum)