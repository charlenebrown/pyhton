translations = {
  "hello":"hola",
  "thank you":"gracias",
  "sorry":"lo siento",
  "thought":"pensamiento",
  "rainbow":"arcoíris",
  "goodbye":"adiós",
  "vacation":"vacaciones",
  "coding":"codificación",
  "book":"libro",
  "travel":"viajar",
  "adventure":"aventuras"
}

done = False

print('Type "done" at any time to exit.')

while not done:
  word = input("Type an English word to translate: ")
  word = word.lower()

  if word == "done":
    done = True
  elif word in translations:
    print(translations[word])
  else:
    print("Translation is not known")
