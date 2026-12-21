def add_two_numbers() -> int:
    user_input = input()
    add = user_input.split(",")

    num1 = int(add[0])
    num2 = int(add[1])

    return num1 + num2

# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
