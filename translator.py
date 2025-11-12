# translator.py
from googletrans import Translator, LANGUAGES

# Создаем объект Translator
translator = Translator()

# 2.1. Функция перевода текста
def TransLate(text, lang):
    """
    Переводит текст 'text' на язык 'lang'.
    lang может быть ISO кодом (en) или названием (English).
    """
    try:
        code = CodeLang(lang)  # преобразуем название языка в код, если нужно
        translated = translator.translate(text, dest=code)
        return translated.text
    except Exception as e:
        return f"Error: {str(e)}"

# 2.2. Функция определения языка текста
def LangDetect(txt):
    """
    Определяет язык текста txt и возвращает его с confidence
    """
    detection = translator.detect(txt)
    return f"Detected(lang={detection.lang}, confidence={detection.confidence})"

# 2.3. Функция преобразования названия языка ↔ код
def CodeLang(lang):
    """
    Если 'lang' - название языка, возвращает код (ISO 639-1)
    Если 'lang' - код, возвращает название языка
    """
    lang_lower = lang.lower()
    
    # Если это код языка
    if lang_lower in LANGUAGES.keys():
        return lang_lower
    
    # Если это название языка
    for code, name in LANGUAGES.items():
        if name.lower() == lang_lower:
            return code
    
    raise ValueError(f"Unknown language: {lang}")

# 2.4. Пример использования функций
if __name__ == "__main__":
    txt = "Доброго дня. Як справи?"
    lang = "en"

    print(txt)
    print(LangDetect(txt))
    print(TransLate(txt, lang))
    print(CodeLang("En"))
    print(CodeLang("English"))
