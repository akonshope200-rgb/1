from googletrans import Translator

def translate(text, src_lang='auto', dest_lang='zh-cn'):
    translator = Translator()
    
    # Detect the source language if 'auto' is used
    if src_lang == 'auto':
        detected_lang = translator.detect(text).lang
        print(f"Detected language: {detected_lang}")
    else:
        detected_lang = src_lang
        
    translated = translator.translate(text, src=detected_lang, dest=dest_lang)
    return translated.text

def main():
    indonesian_text = "Halo, apa kabar?"
    chinese_text = "你好，你好吗？"

    # Translate Indonesian to Chinese
    print("Indonesian to Chinese:")
    print(translate(indonesian_text, 'id', 'zh-cn'))

    # Translate Chinese to Indonesian
    print("Chinese to Indonesian:")
    print(translate(chinese_text, 'zh-cn', 'id'))

if __name__ == "__main__":
    main()