
import asyncio
import time
from pathlib import Path

import edge_tts
import requests
import sounddevice as sd
import soundfile as sf
from faster_whisper import WhisperModel
from playsound3 import playsound


# --------------------------------------------------
# 1. PROJECT SETTINGS
# --------------------------------------------------

project_folder = Path(__file__).parent

input_file = project_folder / "live_input.wav"
output_file = project_folder / "translated_voice.mp3"

sample_rate = 16000
record_seconds = 8
microphone_device = 5

translation_history = []


# --------------------------------------------------
# 2. LOAD WHISPER MODEL
# --------------------------------------------------

print("Loading speech recognition model...")

model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)

print("Speech recognition model loaded!")


# --------------------------------------------------
# 3. LANGUAGE OPTIONS
# --------------------------------------------------

languages = {
    "1": ("Hindi", "hi", "Tamil", "ta", "ta-IN-PallaviNeural"),
    "2": ("Tamil", "ta", "Hindi", "hi", "hi-IN-SwaraNeural"),
    "3": ("Hindi", "hi", "English", "en", "en-IN-NeerjaNeural"),
    "4": ("English", "en", "Hindi", "hi", "hi-IN-SwaraNeural"),
    "5": ("Tamil", "ta", "English", "en", "en-IN-NeerjaNeural"),
    "6": ("English", "en", "Tamil", "ta", "ta-IN-PallaviNeural"),
}


# --------------------------------------------------
# 4. RECORD AUDIO
# --------------------------------------------------

def record_audio():
    print(f"\nRecording for {record_seconds} seconds...")
    print("Please speak clearly.")

    try:
        audio = sd.rec(
            int(record_seconds * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="float32",
            device=1
        )

        sd.wait()

        sf.write(
            str(input_file),
            audio,
            sample_rate
        )

        print("Recording completed!")
        return True

    except Exception as error:
        print("Microphone recording failed:", error)
        return False


# --------------------------------------------------
# 5. TRANSCRIBE AUDIO
# --------------------------------------------------

def transcribe_audio(language_code):
    print("\nConverting speech to text...")

    try:
        segments, info = model.transcribe(
            str(input_file),
            language=language_code,
            beam_size=5,
            patience=2,
            vad_filter=True,
            condition_on_previous_text=False,
            initial_prompt="धन्यवाद, आप कैसे हैं? नमस्ते, आप कैसे हैं?"
        )

        text_parts = []

        for segment in segments:
            text_parts.append(segment.text.strip())

        recognized_text = " ".join(text_parts).strip()

        return recognized_text

    except Exception as error:
        print("Speech recognition failed:", error)
        return ""


# --------------------------------------------------
# 6. TRANSLATE TEXT USING MYMEMORY
# --------------------------------------------------

def translate_text(source_text, source_code, target_code):
    url = "https://api.mymemory.translated.net/get"

    parameters = {
        "q": source_text,
        "langpair": f"{source_code}|{target_code}"
    }

    try:
        response = requests.get(
            url,
            params=parameters,
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        if data.get("responseStatus") != 200:
            print(
                "Translation service error:",
                data.get("responseDetails", "Unknown error")
            )
            return ""

        translated_text = (
            data.get("responseData", {}).get("translatedText", "")
        )

        return translated_text.strip()

    except (requests.RequestException, ValueError) as error:
        print("Translation failed:", error)
        return ""


# --------------------------------------------------
# 7. GENERATE TRANSLATED VOICE
# --------------------------------------------------

async def generate_voice(text, voice):
    try:
        communicator = edge_tts.Communicate(
            text,
            voice
        )

        await communicator.save(str(output_file))
        return True

    except Exception as error:
        print("Voice generation failed:", error)
        return False


# --------------------------------------------------
# 8. DISPLAY TRANSLATION HISTORY
# --------------------------------------------------

def show_translation_history():
    if not translation_history:
        print("\nNo translations have been saved yet.")
        return

    print("\n========== TRANSLATION HISTORY ==========")

    for number, item in enumerate(translation_history, start=1):
        print(f"\nTranslation {number}")
        print("Original text:", item["original_text"])
        print("Translated text:", item["translated_text"])
        print(
            "Language pair:",
            item["source_language"],
            "->",
            item["target_language"]
        )

    print("\n=========================================")


# --------------------------------------------------
# 9. MAIN MENU
# --------------------------------------------------

while True:
    print("\n========== VOICE TRANSLATOR ==========")
    print("1. Hindi to Tamil")
    print("2. Tamil to Hindi")
    print("3. Hindi to English")
    print("4. English to Hindi")
    print("5. Tamil to English")
    print("6. English to Tamil")
    print("7. Show translation history")
    print("8. Exit")

    choice = input("Enter your choice (1-8): ").strip()

    if choice == "8":
        print("Thank you for using the voice translator!")
        break

    if choice == "7":
        show_translation_history()
        continue

    if choice not in languages:
        print("Invalid choice. Please select 1 to 8.")
        continue

    (
        source_name,
        source_code,
        target_name,
        target_code,
        voice
    ) = languages[choice]

    print(f"\nSelected: {source_name} to {target_name}")

    # Record audio
    if not record_audio():
        continue

    # Recognize speech
    start = time.time()

    source_text = transcribe_audio(source_code)

    print(f"Speech recognition took {time.time() - start:.2f} seconds.")

    if not source_text:
        print("Please speak clearly and try again.")
        continue

    print("\nRecognized text:")
    print(source_text)

    # Translate recognized speech
    start = time.time()

    print("Text sent for translation:", repr(source_text))
    print("Language pair:", source_code, "->", target_code)

    translated_text = translate_text(
        source_text,
        source_code,
        target_code
    )

    if not translated_text:
        print("Translation returned no text. Please try again.")
        continue

    print(f"\nTranslated {target_name}:")
    print(translated_text)

    # Save translation in history
    translation_history.append({
        "original_text": source_text,
        "translated_text": translated_text,
        "source_language": source_code,
        "target_language": target_code
    })

    print("Translation saved to history.")

    print(f"Translation took {time.time() - start:.2f} seconds.")

    # Generate translated voice
    start = time.time()

    voice_generated = asyncio.run(
        generate_voice(translated_text, voice)
    )

    voice_time = time.time() - start

    print(f"Voice generation took {voice_time:.2f} seconds.")

    # Play translated voice
    if voice_generated and output_file.exists():
        try:
            playsound(str(output_file), block=True)
            print("Translated voice played successfully!")

        except Exception as error:
            print("Audio playback failed:", error)
    else:
        print("Translated audio could not be generated.")
