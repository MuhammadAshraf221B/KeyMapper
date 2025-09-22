import keyboard
import pyperclip
import pyautogui
import time

# Mapping between Arabic and English keyboard layouts
arabic_to_english = {
    # الصف العلوي
    'ض': 'q', 'ص': 'w', 'ث': 'e', 'ق': 'r', 'ف': 't', 'غ': 'y', 'ع': 'u', 'ه': 'i',
    'خ': 'o', 'ح': 'p', 'ج': '[', 'د': ']', 'ذ': '`',

    # الصف الأوسط
    'ش': 'a', 'س': 's', 'ي': 'd', 'ب': 'f', 'ل': 'g', 'ا': 'h', 'ت': 'j', 'ن': 'k',
    'م': 'l', 'ك': ';', 'ط': "'",

    # الصف السفلي
    'ئ': 'z', 'ء': 'x', 'ؤ': 'c', 'ر': 'v', 'لا': 'b', 'ى': 'n', 'ة': 'm',
    'و': ',', 'ز': '.', '/': '/',  

    # حروف خاصة
    'أ': 'H',  # Shift+h
    'إ': 'Y',  # Shift+y
    'آ': 'N',  # Shift+n

    # special cases (Shift pressed → produce Uppercase English)
    # Top Row (Shifted)
    'َ': 'Q',  # Fatha
    'ً': 'W',  # Fathatan
    'ُ': 'E',  # Damma
    'ٌ': 'R',  # Dammatan
    'لإ': 'T',
    'إ': 'Y',
    '‘': 'U',  # Left single quote
    '÷': 'I',
    '×': 'O',
    '؛': 'P',   # Arabic Semicolon (موجودة أيضاً في Shift + ,)
#    '}': '[',
#    '{': ']',
    '~': '\\', # Tilde (موجودة أيضاً في Shift + X)


# Middle Row (Shifted)
    'ِ': 'A',  # Kasra
    'ٍ': 'S',  # Kasratan
    #']': 'D',  # Unusual mapping from image
    #'[': 'F',  # Unusual mapping from image
    'لأ': 'G',
    'أ': 'H',
    'ـ': 'J',  # Tatweel
    '،': 'K',  # Arabic Comma
    '/': 'L',
    ':': ';',
    '"': "'",

    # Bottom Row (Shifted)
    '|': 'Z',
    # '~' is also on Shift+X, mapped to '\' instead
    '.': 'C',  # Period (موجودة أيضاً في Shift + .)
    '’': 'V',  # Right single quote
    'آ': 'B',   # Alef Madda (موجودة أيضاً في Shift + N)
    ',': 'M',  # English Comma
    '؟': '/',  # Question Mark
}


english_to_arabic = {v: k for k, v in arabic_to_english.items()}

# Function to convert text between Arabic <-> English
def convert_text(text):
    result = ""
    for ch in text:
        if ch in arabic_to_english:   # Arabic to English
            result += arabic_to_english[ch]
        elif ch in english_to_arabic: # English to Arabic
            result += english_to_arabic[ch]
        else:
            result += ch
    return result

# Function to reverse text (fix reversed/garbled words)
def reverse_text(text):
    # Just reverse, keep spaces
    return text[::-1]

# General function to process selected text
def process_text(func):
    # Copy selected text
    pyautogui.hotkey("ctrl", "c")
    time.sleep(0.2)
    text = pyperclip.paste()

    if not text.strip():
        return

    # Apply transformation function
    converted = func(text)

    # Replace with converted text
    pyperclip.copy(converted)
    pyautogui.hotkey("ctrl", "v")

# Hotkeys
keyboard.add_hotkey("ctrl+shift+c", lambda: process_text(convert_text))  # Arabic <-> English
keyboard.add_hotkey("ctrl+shift+r", lambda: process_text(reverse_text))  # Reverse text

print("✅ App is running...")
print("Hotkey for Arabic <-> English: Ctrl+Shift+C")
print("Hotkey for Reverse text: Ctrl+Shift+R")

keyboard.wait()
