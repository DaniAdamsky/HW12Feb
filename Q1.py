import statistics
numbers = [10, 20, 30, 20, 40, 50]

#SubQ1
print(numbers.count(20))

#SubQ2
print(numbers.index(30))

#SubQ3
numbers.append(99)

#SubQ4
numbers.insert(2, 15)

#SubQ5
numbers.remove(20)

#SubQ6
print(numbers.pop(3))

#SubQ7
print(max(numbers))

#SubQ8
print(min(numbers))

#SubQ9
print(sum(numbers))

#SubQ10
print(statistics.mean(numbers))

#SubQ11
print(len(numbers))
