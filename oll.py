# time = float(input ("Чуркаган убактынызды киргизиниз (секунд): "))
# if age > 18 and time < 12:
#     print ("Профессионал")
# elif age > 18 and time <= 15:
#     print ("Орто денгээ")
# elif age < 18 and time < 15:
#     print ("Жаштар тобу")
# else:
#     print ("Дагы машыгуу керек")


prices = [500, 1200, 300, 2500, 800, 400]

total = sum(prices)
print("Жалпы сумма:", total)

print("1000 сомдон кымбат товарлар:")
for price in prices:
    if price > 1000:
        print(price)

count = 0
for price in prices:
    if price < 500:
        count += 1

print("500 сомдон арзан товарлардын саны:", count)

if total > 5000:
    total = total - total * 0.10
    print("10% арзандатуу менен:", total)




a = "islam"
b = "pingivin"