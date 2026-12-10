import random

words = {
    "noun": ["dog", "carrot", "chair", "toy", "rice cake", "hamster", "alpaca"],
    "verb": ["ran", "barked", "squeaked", "flew", "fell", "whistled", "danced"],
    "adjective": ["small", "great", "fuzzy", "funny", "light", "fluffy", "sparkly"],
    "preposition": ["through", "over", "under", "beyond", "across", "beside"],
    "adverb": ["barely", "mostly", "easily", "already", "just", "happily"],
    "color": ["pink", "blue", "mauve", "red", "transparent", "yellow", "gold"],
    "place": ["garden", "playground", "meadow", "petting zoo"],
}

templates = [
    "Yesterday the color noun verb preposition the adjective noun",
    "The adjective color noun adverb verb in the place",
    "In the place a color noun verb preposition a noun",
    "A adjective noun adverb verb beside the color noun",
]


def random_sentence():
    sentence = []
    for token in random.choice(templates).split():
        sentence.append(random.choice(words[token]) if token in words else token)
    return " ".join(sentence).capitalize() + "."


def random_paragraph():
    return " ".join(random_sentence() for _ in range(random.randint(3, 8)))


if __name__ == "__main__":
    print(random_paragraph())
