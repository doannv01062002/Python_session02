so = int(input("Nhap mot so nguyen: "))

chia_het_3 = (so % 3 == 0)
chia_het_5 = (so % 5 == 0)

if chia_het_3 and chia_het_5:
    print("So vua nhap chia het cho ca 3 va 5")
elif chia_het_3:
    print("So vua nhap chia het cho 3")
elif chia_het_5:
    print("So vua nhap chia het cho 5")
else:
    print("So vua nhap khong chia het cho 3 va khong chia het cho 5")

