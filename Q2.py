grades = [85, 90, 78, 92, 88]

#SubQ1
grades_backup = grades.copy()

#SubQ2
grades.clear()

#SubQ3
print(grades)
print(grades_backup)

#SubQ4 (+)
list1 = [95 , 100]
grades_backup += list1
print(grades)
print(grades_backup)

#SubQ4 (.extend)
grades_backup.extend(list1)
print(grades_backup)

