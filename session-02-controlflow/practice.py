# is_tall = True
# is_male = False

# if is_male and is_tall:
#     print("You are a tall male")
# elif not(is_male) and is_tall:
#     print("You are not a male but are tall.")
# elif is_male and not(is_tall):
#     print("You are a short male")
# else:
#     print("You are neither male nor tall")


# def max_num(num1,num2,num3):
#     if num1>=num2 and num1>=num3:
#         return num1
#     elif num2>=num1 and num2>=num3:
#         return num2
#     else:
#         return num3

# print(max_num(2,3,4))

# days_conversion = {
#     "Mon":"Monday",
#     "Tue":"Tuesday",
#     "Wed":"Wednesday",
#     "Thu":"Thursday",
#     "Fri":"Friday",
#     "Sat":"Saturday",
#     "Sun":"Sunday"
# }

# print(days_conversion.get("Thu"))


# i=1
# while i<=10:
#     print(i)
#     i+=1
# print("Loop ends!")

# for index in range(3,10):
#     print(index)

# friends = ["Pawan", "Aditi", "Sheru", "Dolly"]
# for friend in friends:
#     print(friend)

# for i in range(len(friends)):
#     print(friends[i])


def raise_to_power(base_num, pow_num):
    result = 1
    for index in range(pow_num):
        result = result * base_num
    return result

print(raise_to_power(2,3))