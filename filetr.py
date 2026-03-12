import json
import os
import re

from translator_pkg.gtrans4_mod import LangDetect
from translator_pkg.gtrans4_mod import TransLate as g4
from translator_pkg.deep_mod import TransLate as deep

def read_config():
    with open("config.json", "r", encoding="utf-8") as f:
        return json.load(f)


def file_info(filename):

    if not os.path.exists(filename):
        print("File not found")
        return None

    size = os.path.getsize(filename)

    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()

    chars = len(text)

    sentences = re.split(r'[.!?]', text)
    sentence_count = len([s for s in sentences if s.strip() != ""])

    lang = LangDetect(text, "lang")

    print("File:", filename)
    print("Size:", size)
    print("Characters:", chars)
    print("Sentences:", sentence_count)
    print("Language:", lang)

    return text


def read_sentences(text, limit):

    sentences = re.split(r'(?<=[.!?]) +', text)

    result = sentences[:limit]

    return " ".join(result)


def translate_text(text, lang, module):

    if module == "gtrans4":
        return g4(text, "auto", lang)

    elif module == "gtrans3":

        try:
            from translator_pkg.gtrans3_mod import TransLate as g3
            return g3(text, "auto", lang)
        except Exception as e:
            return f"Error: {e}"

    elif module == "deep":
        return deep(text, "auto", lang)

    else:
        return "Module error"

def main():

    config = read_config()

    filename = config["file_name"]
    lang = config["language"]
    module = config["module"]
    output = config["output"]
    limit = config["sentences"]

    text = file_info(filename)

    if not text:
        return


    part = read_sentences(text, limit)

    translated = translate_text(part, lang, module)

    if output == "screen":

        print("\nLanguage:", lang)
        print("Module:", module)
        print("\nTranslated text:\n")
        print(translated)

    else:

        new_file = filename.replace(".txt", f"_{lang}.txt")

        with open(new_file, "w", encoding="utf-8") as f:
            f.write(translated)

        print("Ok")


if __name__ == "__main__":
    main()