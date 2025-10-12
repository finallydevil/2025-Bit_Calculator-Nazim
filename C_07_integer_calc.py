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

# calculates how many bits are needed to represent an integer
def integer_calc():
    # image dimensions
    integer = int_check("Integer: ", 0)

    # convert integer to binary
    raw_binary = bin(integer)

    # remove leading 0b
    binary = raw_binary[2:]
    num_bits = len(binary)

    # set up an answer and return it
    answer = f"{integer} in binary is {binary}. We need {num_bits} in bits to represent it."

    return answer


# main routine
image_ans = integer_calc()
print(image_ans)