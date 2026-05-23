def is_palindrome(s):
    clean_s = s.casefold()
    return clean_s == clean_s[::-1]

print(is_palindrome("Radar"))