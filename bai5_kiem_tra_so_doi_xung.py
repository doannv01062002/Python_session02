n = int(input("Nhap mot so nguyen duong: "))

so_str = str(n)

if so_str == so_str[::-1]:
    print(f"So {n} la so doi xung")
else:
    print(f"So {n} khong phai la so doi xung")

