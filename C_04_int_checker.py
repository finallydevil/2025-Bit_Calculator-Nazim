# Ask user for width and loop until they enter a number that's more than 0

def int_check(question, low):

    error = f"Please enter a number that's more or equal to {low}\n"
    while True:

        try:
            # ask user for a number
            response = int(input(question))

            # check if number is greater than 0
            if response >= low:
                return response
            else:
                print(error)

        except ValueError:
            print(error)

# main thing goes here
for item in range(0, 2):
    integer = int_check("Integer: ", 0)
    print(integer)

print()

for item in range(0, 2):
    width = int_check("Width: ", 1)
    print(width)

print()

for item in range(0, 2):
    height = int_check("Height: ", 1)
    print(height)