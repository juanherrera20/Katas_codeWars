"""
Count the number of Duplicates
Write a function that will return the count of distinct case-insensitive 
alphabetic characters and numeric digits that occur more than once in the input string. 
The input string can be assumed to contain only alphabets (both uppercase and lowercase) 
and numeric digits.
"""

def duplicate_count(text):
    count = 0
    text = text.lower()  # Convert the text to lowercase for case-insensitive comparison
    text_copy =  set(text)  # Create a copy of the text to avoid modifying the original
    
    print(f"text: {text}")
    print(f"text_copy: {text_copy}")
    

    for char in text_copy:
        duplicate_char = text.count(char)
        print(text)
        
        if duplicate_char >= 2:
            count += 1
    return count

print(duplicate_count("OVxuyz9ywzWEUrkuJSlTcEylP8DW8W8QIdTFKZcCgfwbsSy7A1MHNDf031ofDqf"))  # Output: 0


# text = "invisibilities"
# text = list(text.lower())
# text.append("a")

# print(text)