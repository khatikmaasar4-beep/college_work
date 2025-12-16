sentence = "C H A R A C T E R S"

# [::2] means: start at the beginning, go to the end, take every 2nd character.
even_chars = sentence[::2]

print(f"Original: {sentence}")
print(f"Result:   {even_chars}")