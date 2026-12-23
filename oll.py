time = float(input ("Чуркаган убактынызды киргизиниз (секунд): "))
if age > 18 and time < 12:
print («Профессионал»)
elif age > 18 and time <= 15:
print («Орто денгээл»)
elif age < 18 and time < 15:
print ("Жаштар тобу")
else:
print ("Дагы машыгуу керек")