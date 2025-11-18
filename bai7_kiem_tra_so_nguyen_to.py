def la_so_nguyen_to(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))

if a > b:
    a, b = b, a

print(f"Cac so nguyen to trong khoang [{a}, {b}] la:")
co_so_nguyen_to = False
for num in range(a, b + 1):
    if la_so_nguyen_to(num):
        print(num, end=" ")
        co_so_nguyen_to = True

if not co_so_nguyen_to:
    print("Khong co so nguyen to nao trong khoang nay")
else:
    print()  
