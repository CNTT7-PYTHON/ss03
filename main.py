# Start mặc định là 0, step mặc định là 1, stop mặc định la stop - 1
#Yêu cầu 1: Cho người dùng nhập vào 1 số, kiểm tra số đó có phải là số chẳn dương k?
# number = int(input("Nhập 1 số nguyên: "))
# if (number > 0 and number % 2 == 0):
#     print("Đây là số chẳn dương")
# else: 
#     print("Đây không phải số chẳn dương")
# Yêu cầu 2: Cho 2 số a, b cho trước. Tìm UCLN của 2 số

# UCLN luôn luôn nhỏ hơn hoặc bằng số nhỏ hơn trong 2 số
# B1: Tìm ra min (Số nhỏ hơn trong 2 số cho trước)
# B2: Dùng vòng lặp để lặp tới số min đó
# B3: Trong quá trình lặp ( nếu như tìm được số mà bị a, b chia hết thì là ucln)

# if(a < b):
#     min = a
# else:
#     min = b
# result = ''
# for i in range(1, min + 1, 1):
#     if (a % i == 0 and b % i == 0):
#         result = i
#         break
# print(result)
# i=1
# while i <= min:
#     if((a % i == 0)and (b % i == 0)):
#         ucln = i 
#     i = i + 1
# print("ucln là: ", ucln)

# Yêu cầu 3: Tìm bội chung nhỏ nhất
a = 24
b = 12

if (a > b) :
    max_number = a
else:
    max_number = b

while True:
    if (max_number % a == 0 and max_number % b == 0):
        print (f'Bội chung nhỏ nhất là: {max_number}')
        break
    max_number += 1
    