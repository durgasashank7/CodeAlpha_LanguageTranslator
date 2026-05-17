from deep_translator import GoogleTranslator

text = input("Enter text: ")
target = input("Enter language code (hi/fr/es): ")

translated = GoogleTranslator(source='auto', target=target).translate(text)

print("Translated Text:")
print(translated)