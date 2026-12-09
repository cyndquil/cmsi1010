def show_help():
    print("Type 'help' to see the commands.")
    print("Type 'see' to see all the animals.")
    print("Type 'pet' followed by an animal's name to pet them.")
    print("Type 'feed' followed by an animal's name to feed them.")
    print("Type 'bye' or 'exit' to leave the zoo.")


def show_all_animals():
    print("The animals in Amelia's zoo are:")
    print("- Clover the Bunny 🐇")
    print("- Coco the Baby Goat 🐐")
    print("- Arno the Alligator 🐊")
    print("- Nibbles the Hamster 🐹")
    print("- Luna the Alpaca 🦙")


def pet_animal(animal):
    if animal == "clover":
        print("Clover is so happy! ❤️")
    elif animal == "coco":
        print("Coco the Baby Goat thanks you! 🥰")
    elif animal == "arno":
        print("We cannot let you pet Arno. Please wave from a safe distance! 🐊")
    elif animal == "nibbles":
        print("Nibbles wiggles his tiny nose and enjoys a gentle pet! 🐹")
    elif animal == "luna":
        print("Luna leans in for a soft, fluffy pet! 🦙")
    else:
        print("Sorry, I don't know that animal. Type 'see' for their names.")


def feed_animal(animal):
    if animal == "clover":
        print("Clover happily munches on some hay! 🐇")
    elif animal == "coco":
        print("Coco nibbles the hay you offer! 🐐")
    elif animal == "arno":
        print("A zookeeper feeds Arno while you watch safely! 🐊")
    elif animal == "nibbles":
        print("Nibbles tucks a hamster pellet into his cheek! 🐹")
    elif animal == "luna":
        print("Luna munches on a fresh bundle of hay! 🦙")
    else:
        print("Sorry, I don't know that animal. Type 'see' for their names.")


def main():
    print("Welcome to Amelia's Petting Zoo! 🐹 🦙")
    print("Type 'help' to see what you can do.")
    print()

    while True:
        response = input("What would you like to do? ").strip().lower()
        if response == "help":
            show_help()
        elif response == "see":
            show_all_animals()
        elif response.startswith("pet "):
            animal = response[len("pet "):].strip()
            pet_animal(animal)
        elif response.startswith("feed "):
            animal = response[len("feed "):].strip()
            feed_animal(animal)
        elif response in {"pet", "feed"}:
            print("Please include the animal's name, such as 'pet nibbles'.")
        elif response in {"bye", "exit"}:
            print("Thanks for visiting Amelia's Petting Zoo! Goodbye! 💗")
            break
        else:
            print("Sorry, I don't understand that command. Type 'help'.")


if __name__ == "__main__":
    main()
