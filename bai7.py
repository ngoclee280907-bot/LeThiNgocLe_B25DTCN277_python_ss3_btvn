n = int(input("n = "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")

elif n == 0:
    print("Không phải dãy số fibonacci")

else:
    arr = list(map(int, input().split()))

    is_fibo = True

    for i in range(2, n):
        if arr[i] != arr[i - 1] + arr[i - 2]:
            is_fibo = False
            break

    if is_fibo:
        print("Là dãy số fibonacci")
    else:
        print("Không phải dãy số fibonacci")