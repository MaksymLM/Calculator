print("Hello User! I am your calculator")

class StopInput(Exception):
    pass

def get_number(prompt):
    value = input(prompt)
    if value.lower() == "back":
        raise StopInput
    return float(value)



nums1 = []
nums2 = []
result = []
function = []



def plus():
    while True:
        nums1 = get_number("Enter 1 Number: ")
        nums2 = get_number("Enter 2 Number: ")
        result = nums1 + nums2
        round(result)
        print("Your result is: ", result)

def minus():
    while True:
        nums1 = get_number("Enter 1 Number: ")
        nums2 = get_number("Enter 2 Number: ")
        result = nums1 - nums2
        round(result)
        print("Your result is: ", result)


def multiplication():
    while True:
        nums1 = get_number("Enter 1 Number: ")
        nums2 = get_number("Enter 2 Number: ")
        result = nums1 * nums2
        round(result)
        print("Your result is: ", result)

def division():
    while True:
        nums1 = get_number("Enter 1 Number: ")
        nums2 = get_number("Enter 2 Number: ")
        result = nums1 / nums2
        round(result)
        print("Your result is: ", result)

def square():
    while True:
        nums1 = get_number("Enter 1 Number: ")
        nums2 = get_number("Enter 2 Number: ")
        result = nums1 ** nums2
        round(result)
        print("Your result is: ", result)

while True:
    try:
        print("My functions are: +, -, *, /, **")
        function = input("Enter your function: ")

        if function == "+":
            plus()

        elif function == "-":
            minus()

        elif function == "*":
            multiplication()

        elif function == "/":
            division()

        elif function == "**":
            square()

        elif function == "break":
            print("Goodbye!")
            break

    except StopInput:
        continue

    except ZeroDivisionError:
        print("You can't divide by zero")

    except ValueError:
        print("You should enter a number")






