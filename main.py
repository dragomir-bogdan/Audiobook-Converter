from pypdf import PdfReader
import os
from google.cloud import texttospeech
from dotenv import load_dotenv
import pyttsx3

# Load environment variables (for Google credentials)
load_dotenv()


# check if file ends with .pdf
PDF = input("Please enter your file name: ")
if not PDF.endswith('.pdf'):
    print("INVALID FILE")
    exit(1)



reader = PdfReader(PDF)
text = ""

for i in range(len(reader.pages)):
    page_text = reader.pages[i].extract_text()
    if page_text:
        text += page_text

if not text.strip():
    print("The file is blank.")
    exit(1)

# Get path to Google Cloud credentials from .env
json_path = os.getenv("YOUR_JSON_FILE")



if not json_path or not os.path.isfile(json_path):
    # Fallback to local text-to-speech if no credentials found
    print("Google credentials not found, using local TTS (pyttsx3)")
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
else:
    # Use Google Cloud Text-to-Speech
    print("Using Google Cloud Text-to-Speech")
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = json_path
    client = texttospeech.TextToSpeechClient()

    synthesis_input = texttospeech.SynthesisInput(text=text)

    voice = texttospeech.VoiceSelectionParams(
        language_code="en-GB",
        name="en-GB-Chirp3-HD-Charon"
    )

    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )

    response = client.synthesize_speech(
        input=synthesis_input,
        voice=voice,
        audio_config=audio_config
    )

    with open("output.mp3", "wb") as out:
        out.write(response.audio_content)








