def show_help():
    print("Escribe 'ayuda' para ver los comandos.")
    print("Escribe 'ver' para ver todos los animales.")
    print("Escribe 'acariciar' seguido del nombre de un animal.")
    print("Escribe 'alimentar' seguido del nombre de un animal.")
    print("Escribe 'salir', 'adios', 'adiós' o 'exit' para salir.")


def show_all_animals():
    print("Los animales del zoológico de Amelia son:")
    print("- Clover, el conejo 🐇")
    print("- Coco, la cabrita 🐐")
    print("- Arno, el caimán 🐊")
    print("- Nibbles, el hámster 🐹")
    print("- Luna, la alpaca 🦙")


def pet_animal(animal):
    if animal == "clover":
        print("¡Clover está muy feliz! ❤️")
    elif animal == "coco":
        print("¡Coco te da las gracias! 🥰")
    elif animal == "arno":
        print("No puedes acariciar a Arno. ¡Salúdalo desde lejos! 🐊")
    elif animal == "nibbles":
        print("¡Nibbles mueve su naricita y disfruta de una caricia suave! 🐹")
    elif animal == "luna":
        print("¡Luna se acerca para recibir una caricia! 🦙")
    else:
        print("No conozco a ese animal. Escribe 'ver' para ver los nombres.")


def feed_animal(animal):
    if animal == "clover":
        print("¡Clover come heno con alegría! 🐇")
    elif animal == "coco":
        print("¡Coco mordisquea el heno que le ofreces! 🐐")
    elif animal == "arno":
        print("¡El cuidador alimenta a Arno mientras miras desde lejos! 🐊")
    elif animal == "nibbles":
        print("¡Nibbles guarda una bolita de comida en su mejilla! 🐹")
    elif animal == "luna":
        print("¡Luna come un manojo de heno fresco! 🦙")
    else:
        print("No conozco a ese animal. Escribe 'ver' para ver los nombres.")


def main():
    print("¡Bienvenidos al zoológico de mascotas de Amelia! 🐹 🦙")
    print("Escribe 'ayuda' para ver qué puedes hacer.")
    print()

    while True:
        response = input("¿Qué te gustaría hacer? ").strip().lower()
        if response == "ayuda":
            show_help()
        elif response == "ver":
            show_all_animals()
        elif response.startswith("acariciar "):
            animal = response[len("acariciar "):].strip()
            pet_animal(animal)
        elif response.startswith("alimentar "):
            animal = response[len("alimentar "):].strip()
            feed_animal(animal)
        elif response in {"acariciar", "alimentar"}:
            print("Incluye el nombre del animal, por ejemplo: acariciar nibbles.")
        elif response in {"adios", "adiós", "salir", "exit"}:
            print("¡Gracias por visitar el zoológico de Amelia! ¡Adiós! 💗")
            break
        else:
            print("No entiendo ese comando. Escribe 'ayuda'.")


if __name__ == "__main__":
    main()
