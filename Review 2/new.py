class EmojiTranslator:

    def __init__(self):
        self.word_to_emoji = {
            "happy": "😊",
            "sad": "😢",
            "heart": "❤️",
            "dog": "🐶",
            "cat": "🐱"
        }

    def translate(self, word):
        if word in self.word_to_emoji:
            print(f"Found '{word}': {self.word_to_emoji[word]}")
            return self.word_to_emoji[word]
        else:
            print(f"'{word}' not found in dictionary.")
            return "❓"

translator = EmojiTranslator()

word = input("Enter a word to translate to emoji: ")
emoji = translator.translate(word)
print("Emoji:", emoji)