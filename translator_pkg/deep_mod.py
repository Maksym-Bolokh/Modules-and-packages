from deep_translator import GoogleTranslator
from langdetect import detect


LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)


def TransLate(text: str, scr: str, dest: str):

    try:
        return GoogleTranslator(source=scr, target=dest).translate(text)
    except Exception as e:
        return f"Error: {e}"


def LangDetect(text: str, set: str = "all"):

    try:

        lang = detect(text)

        if set == "lang":
            return lang

        elif set == "confidence":
            return "1.0"

        else:
            return f"{lang} (1.0)"

    except Exception as e:
        return f"Error: {e}"


def CodeLang(lang: str):

    lang = lang.lower()

    if lang in LANGUAGES:
        return LANGUAGES[lang]

    for name, code in LANGUAGES.items():
        if name == lang:
            return code

    return "Error"


def LanguageList(out="screen", text=None):

    print(f"{'N':<3}{'Language':<20}{'ISO':<10}")

    n = 1

    for lang, code in LANGUAGES.items():

        print(f"{n:<3}{lang:<20}{code:<10}")

        n += 1

    return "Ok"