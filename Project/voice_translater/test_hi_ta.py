from deep_translator import GoogleTranslator

text = "नमस्ते, मेरा नाम राहुल है। मुझे तमिल भाषा सीखनी है।"

translated = GoogleTranslator(
    source="hi",
    target="ta"
).translate(text)

print("Hindi:", text)
print("Tamil:", translated)