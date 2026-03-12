import sys

if sys.version_info >= (3, 13):
    raise Exception("googletrans 3.1.0a0 does not support Python >=3.13")

from googletrans import Translator, LANGUAGES

translator = Translator()

def TransLate(text: str, scr: str, dest: str) -> str:

    try:
        result = translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Error: {e}"


def LangDetect(text: str, set: str = "all") -> str:

    try:
        res = translator.detect(text)

        if set == "lang":
            return res.lang
        elif set == "confidence":
            return str(res.confidence)
        else:
            return f"{res.lang} ({res.confidence})"

    except Exception as e:
        return f"Error: {e}"


def CodeLang(lang: str):

    lang = lang.lower()

    if lang in LANGUAGES:
        return LANGUAGES[lang]

    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code

    return "Error"


def LanguageList(out="screen", text=None):

    header = f"{'N':<3}{'Language':<20}{'ISO-639':<10}"

    if text:
        header += "Text"

    print(header)
    print("-"*60)

    n = 1

    for code, lang in LANGUAGES.items():

        row = f"{n:<3}{lang:<20}{code:<10}"

        if text:
            tr = translator.translate(text, dest=code).text
            row += tr

        print(row)
        n += 1

    return "Ok"