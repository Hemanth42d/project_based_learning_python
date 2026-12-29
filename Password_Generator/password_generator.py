import random
import string
import re


user_questions = {
    "length_of_password" : ["Do you have any desire length of password (press 'd' for default length 10)? ", ['d']],
    "include_lower_case" : ["Do you want to include lowercase letters? (press 1 for yes or 0 for no)? ", [1,0]],
    "include_upper_case" : ["Do you want to include uppercase letters? (press 1 for yes or 0 for no)? ", [1,0]],
    "include_numbers" : ["Do you want to include numbers? (press 1 for yes or 0 for no)? ", [1,0]],
    "special_characters" : ["Do you want to include special character? (press 1 for yes or 0 for no)? ", [1,0]]
}

def take_input(user_questions):
    user_inputs = dict()

    for key, value in user_questions.items():
        while True:
            user_answer = input(value[0])

            if user_answer.isdigit():
                user_answer = int(user_answer)
                
                if key == 'length_of_password' and (user_answer > 9 and user_answer < 25):
                    user_inputs[key] = user_answer
                    break

            if user_answer not in value[1] and key != 'length_of_password':
                print("Enter valid inputs and see in the question for valid inputs, Try again! ")
                continue
            else:
                if key == 'length_of_password':
                    if user_answer == 'd':
                        user_inputs[key] = user_answer
                        break
                    else:
                        print("Invalid input, enter d or a number or enter number greater than 9 and less then 25")
                        continue
                else:
                    if user_answer not in value[1]:
                        print("Input should be 1 or 0, Try again")
                        continue
                    else:
                        user_inputs[key] = user_answer
                    break

    return user_inputs


def generate_password(user_inputs):
    regex_string = ''
    pwd_len = 10

    for key, value in user_inputs.items():
        if key == 'length_of_password':
            if value != 'd':
                pwd_len = value
        elif key == 'include_lower_case':
            if value == 1:
                string_to_add = 'a-z'
                regex_string = regex_string + string_to_add
        elif key == 'include_upper_case':
            if value == 1:
                string_to_add = 'A-Z'
                regex_string = regex_string + string_to_add
        elif key == 'include_numbers':
            if value == 1:
                string_to_add = '0-9'
                regex_string = regex_string + string_to_add
        elif key == 'special_characters':
            if value == 1:
                string_to_add = '' + string.punctuation
                regex_string = regex_string + string_to_add

    if len(regex_string) < 3:
        print("Your choice of password is not recommended\nas it doesn't contain required number of characters to be password so we generate a standard password")
        regex_string = 'a-zA-Z'

    return re.compile(f"[{regex_string}]"), pwd_len




while True:
    user_inputs = take_input(user_questions)
    regex_string, pwd_len = generate_password(user_inputs)
    char_pool = [ch for ch in string.printable if regex_string.match(ch)]
    password = "".join(random.choices(char_pool, k=pwd_len))

    print("\nYour Password is :",password, '\n')
    re_renerate = input("Are you happy with the password or want to generate (press y for yes or n for no)? ").strip()

    if re_renerate.lower() in ('n', 'no'):
        break
    elif re_renerate.lower() in ('y', 'yes'):
        continue
    else:
        user_response = input("\nInvalid response, so we are aksing one more time (press y for regenerate or n for not to regenerate) ")

        if user_response.lower() in ('y', 'yes'):
            continue
        elif user_response.lower() in ('n', 'no'):
            break
        else:
            print("\nAgain invalid we are proceeding for regeneration of password!!\n")


