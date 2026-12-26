from spellchecker import SpellChecker


class SpellCheckerApp:
    def __init__(self):
        self.spell = SpellChecker()

    def check_text(self,text):
        words = text.split()
        corrected_words = []
        
        for word in words:
            corrected_word = self.spell.correction(word)
            if corrected_word != word.lower():
                print(f"Corrected '{word}' to '{corrected_word}'")
                corrected_words.append(corrected_word)

        return ' '.join(corrected_word)

    def run(self):
        print("Welcome to the Spell Checker App!")
        while True:
            text = input("Enter text to check (or type 'exit' to quit): ")
            if text.lower() == 'exit':
                print("Exiting the Spell Checker App. Goodbye!")
                break
            corrected_text = self.check_text(text)
            print(f"Corrected Text: {corrected_text}")

if __name__ == "__main__":
    SpellCheckerApp().run()
