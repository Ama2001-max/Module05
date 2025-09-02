numbers = []


while True:
    entry = input("Enter a number or press enter to quit: ")
    if entry == "":
        break
    try :
        number = int(entry)
        numbers.append(number)
    except ValueError :
        print("Please enter a valid number.")
numbers.sort(reverse=True)
top_five = numbers[:5]
print("\nThe Five Greatest Numbers are:")
for n in top_five:
    print(n)
