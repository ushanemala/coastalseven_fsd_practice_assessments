
print("Palindrome and Word Count Checker")

text = input("Enter a word or sentence: ")

cleaned_text = text.replace(" ", "").lower()

if cleaned_text == cleaned_text[::-1]:
    print("The given text is a Palindrome.")
else:
    print("The given text is not a Palindrome.")

words = text.split()
print("Total number of words:", len(words))

vowels = "aeiouAEIOU"
vowel_count = 0

for ch in text:
    if ch in vowels:
        vowel_count += 1

print("Total number of vowels:", vowel_count)

