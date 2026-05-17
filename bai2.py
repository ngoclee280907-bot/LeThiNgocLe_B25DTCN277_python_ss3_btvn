arr = list(map(int, input().split()))

if len(arr) == 0:
    print("Không có số lớn nhất")
else:
    max_num = arr[0]
    position = 0

    for i in range(len(arr)):
        if arr[i] > max_num:
            max_num = arr[i]
            position = i

    print("Số lớn nhất:", max_num)
    print("Vị trí:", position)