words = ["HELLO", "WORLD", "PYTHON", "CODE", "DEVELOPER", "AI"]

#SubQ1
print(all(word.isupper() for word in words))

#SubQ2
print(any(len(word) > 5 for word in words))
