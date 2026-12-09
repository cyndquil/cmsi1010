import random


templates = [
    {
        "text": "The :adjective ghost is behind you!",
        "author": "Professor Toal",
    },
    {
        "text": "Some :adjective :creature with a :weapon is eating :dessert.",
        "author": "Professor Toal",
    },
    {
        "text": "Look! A :adjective :noun will :verb :adverb in the :place.",
        "author": "whole class",
    },
    {
        "text": "The :adjective :animal :verb over the :adjective :object.",
        "author": "Professor Toal",
    },
    {
        "text": "The :adjective ghost opened the door and shouted :exclamation!",
        "author": "Professor Toal",
    },
    {
        "text": "The :color pumpkin :action through the :adjective house.",
        "author": "Cynthia Chavez",
    },
    {
        "text": "The :color :animal :action down the :adjective street.",
        "author": "Cynthia Chavez",
    },
    {
        "text": "Five :adjective children :action on Halloween night.",
        "author": "Cynthia Chavez",
    },
    {
        "text": "The :color haunted house was actually a :adjective :object.",
        "author": "Cynthia Chavez",
    },
    {
        "text": ":color bats flew into the :adjective :object.",
        "author": "Cynthia Chavez",
    },
    {
        "text": "Learning Python can be quite :adjective.",
        "author": "Cynthia Chavez",
    },
]

yes_answers = {"yes", "y", "yeah", "yep", "sí", "si", "oui", "yuh"}


def complete_story(story):
    """Fill each placeholder while keeping the punctuation after it."""
    completed_words = []
    for word in story.split():
        if word.startswith(":"):
            placeholder = word.rstrip(".,!?;:")
            description = placeholder[1:]
            while True:
                answer = input(f"Enter a word for {description}: ").strip()
                if 1 <= len(answer) <= 30:
                    break
                print("Please enter between 1 and 30 characters.")
            word = word.replace(placeholder, answer, 1)
        completed_words.append(word)
    return " ".join(completed_words)


def main():
    while True:
        template = random.choice(templates)
        completed_story = complete_story(template["text"])
        print()
        print(completed_story)
        print(f"Story by: {template['author']}")
        print()

        response = input(
            "Would you like to play again? Enter yes, no, or exit: "
        ).strip().lower()
        if response not in yes_answers:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
