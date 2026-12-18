from typing import List

def read_integers() -> List[int]:
    user_input = input()
    new_list = [int(x) for x in user_input.split(",")]
    return new_list

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
