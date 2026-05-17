n = int(input("n = "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")

elif n == 0:
    print("Mảng không có phần tử nào")

else:
    arr = list(map(int, input().split()))

    max1 = max(arr)
    max2 = arr[0]

    for num in arr:
        if num != max1:
            max2 = num
            break

    for num in arr:
        if num > max2 and num != max1:
            max2 = num

    print(max2)