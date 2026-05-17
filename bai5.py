n = int(input("n = "))

if n < 0:
    print("Số lượng phần tử không được âm")

elif n == 0:
    print("Mảng không có phần tử")

else:
    arr = input().split()

    total = 0
    found = False

    for ch in arr:
        if ch.lstrip('-').isdigit():
            total += int(ch)
            found = True

    if found:
        print(total)
    else:
        print("Không có phần tử nào là số")