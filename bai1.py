arr = list(map(int, input().split()))
count = 0

for num in arr:
    if num >= 10:
        print(num, end=" ")
        count += 1

if count == 0:
    print("Không có số nào lớn hơn 10")