def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


arr = []

while True:
    print("\n------------------- MENU ====-------------------===============")
    print("1. Nhập số phần tử và giá trị các phần tử")
    print("2. In ra giá trị các phần tử đang quản lý")
    print("3. In ra các phần tử chẵn và tính tổng")
    print("4. In ra giá trị lớn nhất và nhỏ nhất")
    print("5. In ra các số nguyên tố và tính tổng")
    print("6. Thống kê số lần xuất hiện của một phần tử")
    print("7. Thêm một phần tử vào vị trí chỉ định")
    print("8. Thoát")
    print("--------------------------------------")

    choice = int(input("Lựa chọn của bạn: "))

    # 1 Nhập mảng
    if choice == 1:
        n = int(input("Nhập số phần tử: "))

        arr = []

        for i in range(n):
            x = int(input(f"Nhập phần tử thứ {i}: "))
            arr.append(x)

    # 2 In mảng
    elif choice == 2:
        if len(arr) == 0:
            print("Mảng rỗng")
        else:
            print("Các phần tử trong mảng:", arr)

    # 3 In số chẵn và tính tổng
    elif choice == 3:
        total = 0

        print("Các số chẵn:", end=" ")

        for num in arr:
            if num % 2 == 0:
                print(num, end=" ")
                total += num

        print("\nTổng các số chẵn:", total)

    # 4 Max và Min
    elif choice == 4:
        if len(arr) == 0:
            print("Mảng rỗng")
        else:
            print("Giá trị lớn nhất:", max(arr))
            print("Giá trị nhỏ nhất:", min(arr))

    # 5 Số nguyên tố và tổng
    elif choice == 5:
        total = 0

        print("Các số nguyên tố:", end=" ")

        for num in arr:
            if is_prime(num):
                print(num, end=" ")
                total += num

        print("\nTổng các số nguyên tố:", total)

    # 6 Đếm số lần xuất hiện
    elif choice == 6:
        x = int(input("Nhập số cần thống kê: "))

        count = arr.count(x)

        print(f"Số {x} xuất hiện {count} lần")

    # 7 Thêm phần tử vào vị trí chỉ định
    elif choice == 7:
        value = int(input("Nhập giá trị cần thêm: "))
        pos = int(input("Nhập vị trí cần thêm: "))

        if pos < 0 or pos > len(arr):
            print("Vị trí không hợp lệ")
        else:
            arr.insert(pos, value)
            print("Mảng sau khi thêm:", arr)

    # 8 Thoát
    elif choice == 8:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")