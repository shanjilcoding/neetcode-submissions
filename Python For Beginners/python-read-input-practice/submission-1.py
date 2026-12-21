def add_two_numbers() -> int:
    user_input = input()
    new_list = [int(x) for x in user_input.split(",")]
    
    return sum(new_list)


# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
