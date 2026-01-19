from googletrans import Translator, LANGUAGES

def get_language_code(input_lang):
    """
    Helper function to find the language code from the language name.
    Example: 'english' -> 'en', 'french' -> 'fr'
    """
    input_lang = input_lang.lower()
    
    # Check if the input is already a valid code
    if input_lang in LANGUAGES:
        return input_lang
        
    # Search by name
    for code, name in LANGUAGES.items():
        if name.lower() == input_lang:
            return code
    return None

def main():
    print("--- Language Translator ---")
    
    # 1. Get user input text
    text_to_translate = input("Enter the text you want to translate: ")
    
    # 2. Ask for current language (Source)
    source_input = input("Enter the current language (e.g., English, Hindi, auto): ")
    if source_input.lower() == 'auto':
        src_code = 'auto'
    else:
        src_code = get_language_code(source_input)
        if not src_code:
            print(f"Error: Could not find language '{source_input}'. Using 'auto'.")
            src_code = 'auto'

    # 3. Ask for target language (Destination)
    target_input = input("Enter the language you want to translate to (e.g., French, Spanish): ")
    dest_code = get_language_code(target_input)
    
    if not dest_code:
        print(f"Error: Could not find language '{target_input}'. Exiting.")
        return

    # Perform Translation
    try:
        translator = Translator()
        translation = translator.translate(text_to_translate, src=src_code, dest=dest_code)
        
        print("\n--- Translation Result ---")
        print(f"Original ({src_code}): {text_to_translate}")
        print(f"Translated ({dest_code}): {translation.text}")
        print(f"Pronunciation: {translation.pronunciation}")
        
    except Exception as e:
        print(f"An error occurred: {e}")
        print("Note: Ensure you have internet connection and 'googletrans' library installed.")

if __name__ == "__main__":
    main()
