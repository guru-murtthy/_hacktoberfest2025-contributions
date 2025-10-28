def reverse_string(text: str) -> str:
    """Reverse a string"""
    return text[::-1]

def is_palindrome(text: str) -> bool:
    """Check if string is a palindrome"""
    cleaned = ''.join(text.lower().split())
    return cleaned == cleaned[::-1]

def count_vowels(text: str) -> int:
    """Count vowels in a string"""
    vowels = 'aeiouAEIOU'
    return sum(1 for char in text if char in vowels)

def title_case(text: str) -> str:
    """Convert string to title case"""
    return ' '.join(word.capitalize() for word in text.split())

# Usage
print(reverse_string("Hello World"))  # dlroW olleH
print(is_palindrome("A man a plan a canal Panama"))  # True
print(count_vowels("Hello World"))  # 3
print(title_case("hello world from python"))  # Hello World From Python
