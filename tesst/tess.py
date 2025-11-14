N = int(input("Nhập N: "))
for i in range(1, N + 1):
    print(i)

    tong = 0
for i in range(10):
    x = int(input(f"Nhập số thứ {i+1}: "))
    tong += x
print("Tổng 10 số là:", tong)



N = int(input("Nhập N: "))
tong = 0
i = 1
while i <= N:
    tong += i
    i += 1
print("Tổng từ 1 đến", N, "là:", tong)