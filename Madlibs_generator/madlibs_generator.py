import json
import re

def open_stories():
    stories = []
    with open("story.json", 'r', encoding='utf-8') as f:
        data = json.load(f)
        for key, value in zip(data.keys(), data.values()):
            stories.append(value)

    return stories


stories = open_stories()
playing = input("Do you want to play the madlibs game? (y or n) ").strip()

if playing.lower() not in ('yes', 'y'):
    quit()

print("Okay here we go with the story!!!")
idx = 0;


def replace_words(user_answers, story):
    new_story = story

    for answer in user_answers:
        new_story = re.sub(
            r"<[^<>]+>",
            lambda match: answer,
            new_story,
            count=1,
        )

    return new_story



while True:
    if idx >= len(stories):
        print("All stories completed :) ")
        break

    answer = input("Are you ready to answer the words : (y or n or q -> quit)? ").strip()

    if answer.lower() in ('no', 'n'):
        print("Ok we are exiting the game")
        break
    elif answer.lower() in ('yes', 'y'):
        print("Read the story carefully and input me the respective words that needs to be placed in <> brackets\n")
        print(stories[idx], "\n")
        need_to_fill_places = 0

        stories_in_lst = stories[idx].split(" ")
        replaced_indexes = []

        for index, word in enumerate(stories_in_lst):
            word = word.strip(",.\"!")
            if word.startswith('<') and word.endswith('>'):
                need_to_fill_places += 1
                # print("counting word is :", word)
                # print("Counting word is at idx : ", index)
                replaced_indexes.append(index)

        user_answers = []
        for i in range(need_to_fill_places):
            user_input = input("Enter the word for " + stories_in_lst[replaced_indexes[i]] + ": ")
            user_answers.append(user_input)

        ans_string = replace_words(user_answers, stories[idx])
        print(ans_string, "\n")

        re_game = input("Want to continue with other game? (y -> for next story, q -> for quiting): ").strip()
        if re_game.lower() == 'y':
            idx += 1
            continue
        elif re_game.lower() in ("n", "q"):
            break
        else:
            print("Invalid input. Exiting game.")
            break

    elif answer.lower() == 'q':
        quit()
    else:
        print("Invalid input")
        break

