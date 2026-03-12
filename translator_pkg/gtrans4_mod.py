from googletrans import Translator, LANGUAGES

translator = Translator()


async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        result = await translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Error: {e}"


async def LangDetect(text: str, set: str = "all") -> str:

    try:
        res = await translator.detect(text)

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

    return "Error: language not found"