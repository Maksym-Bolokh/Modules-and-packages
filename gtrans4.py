import asyncio
from translator_pkg.gtrans4_mod import *


async def main():

    print(await TransLate("Добрий день", "uk", "en"))

    print(await LangDetect("Hello world"))

    print(CodeLang("english"))


asyncio.run(main())