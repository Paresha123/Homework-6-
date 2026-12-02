# შექმენით მთელი რიცხვების მინიმუმ 5 ელემენტიანი სია, გამოთვალეთ ყველა რიცხვის ჯამი და საშუალო, არ გამოიყენოთ ჩაშენებული ფუნქციები!



lst = [1, 2, 3, 4, 5, 6, 7, 8 ]

total = 0
digit = 0
for i in lst:
    total += i
    digit += 1
    average = total  / digit

print(total)
print(average)