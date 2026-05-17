n = int(input("n = "))

if n < 0:
    print("Số lượng phần tử không hợp lệ")

elif n == 0:
    print("Mảng không có phần tử")

else:
    arr = list(map(float, input().split()))

    count = 0

    for num in arr:
        if num < 0 and num == int(num):
            count += 1

    print(count)