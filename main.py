
search = 'daler'
name1 = "daler,damir,diyor"
print(search in name1)

num = input("tel:")
num1 = num[0:2]
num2 = num[2:5]
num3 = num[5:7]
num4 = num[7:]
print("+998 {} {} {} {}".format(num1,num2,num3,num4))
print(f"+998 {num1} {num2} {num3} {num4}")


info = "Mening ismim {}, yoshim {} va shahrim {}."

name = "Daler"
age = 20
city = "Toshkent"

user1 = info.format(name, age, city)
user2 = info.format(name, age, city)
user3 = info.format(name, age, city)
user4 = info.format(name, age, city)

print(user1)
print(user2)
print(user3)
print(user4)
