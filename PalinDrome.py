# check if the palindrome is true
def check_palindrome(text):
    if text == text[::-1]:
        return "is PalinDrome."
    else:
        return "isn't PalinDrome."


# run the application
text = input("enter your text: ")

result = check_palindrome(text)
print(result)
