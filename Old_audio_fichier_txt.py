from googletrans import Translator
from gtts import gTTS
import os
import platform

# Lire le fichier texte
with open('transcription.txt', 'r', encoding='utf-8') as file:
    text = file.read()

# Traduire le texte
translator = Translator()
translated_text = translator.translate(text, dest='fr').text  # Changez 'fr' pour la langue désirée

# Convertir le texte traduit en parole
tts = gTTS(translated_text, lang='en')  # Changez 'fr' pour la langue désirée
tts.save('output.mp3')

# Lire le fichier audio
os.system('xdg-open output.mp3')



# pip install googletrans==4.0.0-rc1
# pip install gtts

