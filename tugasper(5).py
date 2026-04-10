# Program Matriks Sederhana

while True:
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("0. Exit")

    pilih = input("Pilih: ")

    if pilih == "0":
        break

    # input ukuran
    baris = int(input("Jumlah baris: "))
    kolom = int(input("Jumlah kolom: "))

    # input matriks A
    print("Matriks A")
    A = []
    for i in range(baris):
        row = []
        for j in range(kolom):
            row.append(int(input(f"A[{i}][{j}]: ")))
        A.append(row)

    # input matriks B
    print("Matriks B")
    B = []
    for i in range(baris):
        row = []
        for j in range(kolom):
            row.append(int(input(f"B[{i}][{j}]: ")))
        B.append(row)

    # proses
    if pilih == "1":  # penjumlahan
        for i in range(baris):
            for j in range(kolom):
                print(A[i][j] + B[i][j], end=" ")
            print()

    elif pilih == "2":  # pengurangan
        for i in range(baris):
            for j in range(kolom):
                print(A[i][j] - B[i][j], end=" ")
            print()

    elif pilih == "3":  # perkalian sederhana
        hasil = [[0]*kolom for _ in range(baris)]
        for i in range(baris):
            for j in range(kolom):
                for k in range(kolom):
                    hasil[i][j] += A[i][k] * B[k][j]

        for row in hasil:
            print(row)

    else:
        print("Pilihan salah!")