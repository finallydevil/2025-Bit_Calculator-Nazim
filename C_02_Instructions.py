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

# Main routine goes here
want_instructions = input("Press <enter> to receive instructions "
                          " or any other key to continue ")

if want_instructions == "":
    instructions()

print("program continues")