    
import sys
import re

def to_upper(text: str) -> str:
    return text.upper()

def to_lower(text: str) -> str:
    return text.lower()

def to_title(text: str) -> str:
    return text.title()

def to_sentence(text: str) -> str:
    """Capitalize first letter of each sentence."""
    sentences = re.split(r'(\.\s*)', text)
    result = []
    for s in sentences:
        if s and s[0].isalpha():
            result.append(s[0].upper() + s[1:])
        else:
            result.append(s)
    return ''.join(result)

def to_alternating(text: str) -> str:
    """Spongebob mocking case: alternating caps."""
    result = []
    upper = False
    for char in text:
        if char.isalpha():
            result.append(char.upper() if upper else char.lower())
            upper = not upper
        else:
            result.append(char)
    return ''.join(result)

def to_camel(text: str) -> str:
    """camelCase (first word lowercase, rest capitalized)."""
    words = text.split()
    if not words:
        return ""
    return words[0].lower() + ''.join(w.capitalize() for w in words[1:])

def to_pascal(text: str) -> str:
    """PascalCase (every word capitalized, no separators)."""
    words = text.split()
    return ''.join(w.capitalize() for w in words)

def to_snake(text: str) -> str:
    """snake_case (lowercase with underscores)."""
    # Replace non-alphanumeric with underscore, then clean
    text = re.sub(r'[^a-zA-Z0-9]', '_', text)
    text = re.sub(r'_+', '_', text)
    return text.lower().strip('_')

def to_kebab(text: str) -> str:
    """kebab-case (lowercase with hyphens)."""
    text = re.sub(r'[^a-zA-Z0-9]', '-', text)
    text = re.sub(r'-+', '-', text)
    return text.lower().strip('-')

def to_constant(text: str) -> str:
    """CONSTANT_CASE (uppercase with underscores)."""
    text = re.sub(r'[^a-zA-Z0-9]', '_', text)
    text = re.sub(r'_+', '_', text)
    return text.upper().strip('_')

def main():
    if len(sys.argv) > 1:
        text = ' '.join(sys.argv[1:])
    else:
        print("🔤 Text Case Converter")
        print("Enter text to convert (or 'exit' to quit):")
        text = input("> ").strip()
        if text.lower() == 'exit':
            return

    print(f"\n📥 Input: \"{text}\"\n")
    print(f"🔠 UPPERCASE:      {to_upper(text)}")
    print(f"🔡 lowercase:      {to_lower(text)}")
    print(f"📗 Title Case:     {to_title(text)}")
    print(f"📝 Sentence case:  {to_sentence(text)}")
    print(f"😜 aLtErNaTiNg:    {to_alternating(text)}")
    print(f"🐫 camelCase:      {to_camel(text)}")
    print(f"📐 PascalCase:     {to_pascal(text)}")
    print(f"🐍 snake_case:     {to_snake(text)}")
    print(f"🥟 kebab-case:     {to_kebab(text)}")
    print(f"🔠 CONSTANT_CASE:  {to_constant(text)}")

if __name__ == "__main__":
    main()