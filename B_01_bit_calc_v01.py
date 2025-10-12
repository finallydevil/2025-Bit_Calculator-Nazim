# Generates Headings (eg. ----- Heading -----)
def statement_generator(statement, decoration):
    print(f"{decoration * 5} {statement} {decoration * 5}")


# Displays instructions
def instructions():
    statement_generator("Instructions", "-")

    print('''
Instructions go here.
- instruction 1
- instruction 2
- etc
    ''')



# asks users for file type (integer / image / text / xxx)
def get_filetype():

    while True:
        response = input("File type: ").lower()

        # check for 'i' or the exit code
        if response == "xxx" or response == "i":
            return response

        # check if it's an integer
        elif response in ['integer', 'int']:
            return "integer"

        # check for an image ...
        elif response in ['image', 'picture', 'img', 'p']:
            return "image"

        # check for text ...
        elif response in ["text", 'txt', 't']:
            return "text"

        # if the response is invalid output an error
        else:
            print("Please enter a valid file type")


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
def image_calc():
    # image dimensions
    width = int_check("Width: ", 1)
    height = int_check("Height: ", 1)

    # calculate number of pixels and bits
    num_pixels = width * height
    num_bits = num_pixels * 24

    # set up an answer and return it
    answer = (f"Number of pixels: {width} x {height} = {num_pixels} "
              f"\nNumber of bits: {num_pixels} x 24 = {num_bits}")

    return answer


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


# calculates number of bits needed to represent
def calc_text_bits():
    # Get text from user
    response = input("Enter some text: ")

    # Calculate bits needed
    num_chars = len(response)
    num_bits = num_chars * 8

    # Set up answer and return it
    answer = (f"{response} has {num_chars} characters."
              f"\nWe need {num_chars} x 8 bits to represent it"
              f"\nwhich is {num_bits} bits")

    return answer



# Main routine goes here

# Display instructions if requested
want_instructions = input("Press <enter> to receive instructions "
                          " or any other key to continue ")

if want_instructions == "":
    instructions()


while True:
    file_type = get_filetype()

    if file_type == "xxx":
        break

    # if user chose 'i', ask if they want an image / integer
    if file_type == 'i':

        want_image = input("Press <enter> for an integer or any key for an image. ")
        if want_image == "":
            file_type = "integer"
        else:
            file_type = "image"

    if file_type == "image":
        image_ans = image_calc()
        print(image_ans)
    elif file_type == "integer":
        image_ans = integer_calc()
        print(image_ans)
    else:
        text_ans = calc_text_bits()
        print(text_ans)
