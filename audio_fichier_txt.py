from googletrans import Translator
import pyttsx3
import os

# Lire le fichier texte
with open('transcription.txt', 'r', encoding='utf-8') as file:
    text = file.read()

# Demander à l'utilisateur s'il veut traduire le texte
choix = input("Voulez-vous traduire le texte ? (oui/non) : ").strip().lower()

# Initialiser le texte à lire
if choix == 'oui':
    # Traduire le texte
    translator = Translator()
    translated_text = translator.translate(text, dest='fr').text  # Changez 'fr' pour la langue désirée
    print("Texte traduit :")
    print(translated_text)
    texte_a_lire = translated_text
else:
    print("Texte original :")
    print(text)
    texte_a_lire = text

# Initialiser le moteur de synthèse vocale
engine = pyttsx3.init()

# Ajuster les paramètres de la voix
engine.setProperty('rate', 150)  # Vitesse de la voix
engine.setProperty('volume', 1)   # Volume (0.0 à 1.0)

# Lire le texte choisi
engine.save_to_file(texte_a_lire, 'output.mp3')
engine.runAndWait()

# Lire le fichier audio
os.system('xdg-open output.mp3')
