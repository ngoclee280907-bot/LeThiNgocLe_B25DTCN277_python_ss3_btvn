n = int(input("n = "))

if n == 0:
    print("Không có ký tự số")
else:
    arr = input().split()

    found = False

    for ch in arr:
        if ch.isdigit():
            print(ch, end=" ")
            found = True

    if not found:
        print("Không có ký tự số")