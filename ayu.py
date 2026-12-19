# TOKO AYU OLSHOP - Kasir & Pemecah Kembalian Cerdas
# Oleh : Ayunda LESTARI - PI 1A

print("=====================================")
print("         AYU OLSHOP")
print("=====================================")
print("Barang 1  : Lipstik Matte - Rp 38000")
print("Barang 2  : Hijab Pashmina - Rp 45000")
print("Barang 3  : Bedak Compact - Rp 52000")
print("Barang 4  : Serum Wajah - Rp 65000")
print("Barang 5  : Masker Wajah - Rp 18000")
print("Barang 6  : Tas Selempang - Rp 88000")
print("Barang 7  : Dress Korea - Rp 125000")
print("Barang 8  : Kemeja Oversize - Rp 98000")
print("Barang 9  : Celana Jeans - Rp 115000")
print("Barang 10 : Hijab Segi Empat - Rp 32000")
print("Barang 11 : Parfum Mini - Rp 55000")
print("Barang 12 : Skincare Paket - Rp 155000")
print("=====================================")

# DEKLARASI HARGA (Unik milik sendiri)
harga1 = 38000
harga2 = 45000
harga3 = 52000
harga4 = 65000
harga5 = 18000
harga6 = 88000
harga7 = 125000
harga8 = 98000
harga9 = 115000
harga10 = 32000
harga11 = 55000
harga12 = 155000

nama_barang1 = "Lipstik Matte"
nama_barang2 = "Hijab Pashmina"
nama_barang3 = "Bedak Compact"
nama_barang4 = "Serum Wajah"
nama_barang5 = "Masker Wajah"
nama_barang6 = "Tas Selempang"
nama_barang7 = "Dress Korea"
nama_barang8 = "Kemeja Oversize"
nama_barang9 = "Celana Jeans"
nama_barang10 = "Hijab Segi Empat"
nama_barang11 = "Parfum Mini"
nama_barang12 = "Skincare Paket"

# INPUT
qty1 = int(input("Jumlah Lipstik Matte : "))
qty2 = int(input("Jumlah Hijab Pashmina : "))
qty3 = int(input("Jumlah Bedak Compact : "))
qty4 = int(input("Jumlah Serum Wajah : "))
qty5 = int(input("Jumlah Masker Wajah : "))
qty6 = int(input("Jumlah Tas Selempang : "))
qty7 = int(input("Jumlah Dress Korea : "))
qty8 = int(input("Jumlah Kemeja Oversize : "))
qty9 = int(input("Jumlah Celana Jeans : "))
qty10 = int(input("Jumlah Hijab Segi Empat : "))
qty11 = int(input("Jumlah Parfum Mini : "))
qty12 = int(input("Jumlah Skincare Paket : "))
uang_bayar = int(input("Uang yang dibayarkan : Rp "))

# PROSES
total1 = qty1 * harga1
total2 = qty2 * harga2
total3 = qty3 * harga3
total4 = qty4 * harga4
total5 = qty5 * harga5
total6 = qty6 * harga6
total7 = qty7 * harga7
total8 = qty8 * harga8
total9 = qty9 * harga9
total10 = qty10 * harga10
total11 = qty11 * harga11
total12 = qty12 * harga12

total_belanja = total1 + total2 + total3 + total4 + total5 + total6 + total7 + total8 + total9 + total10 + total11 + total12
kembalian = uang_bayar - total_belanja
uang_cukup = uang_bayar >= total_belanja

# PEMECAH KEMBALIAN pakai // dan %
lembar_10000 = kembalian // 10000
sisa = kembalian % 10000
lembar_5000 = sisa // 5000
sisa = sisa % 5000
lembar_2000 = sisa // 2000
sisa = sisa % 2000
lembar_1000 = sisa // 1000
sisa = sisa % 1000
koin_500 = sisa // 500
sisa = sisa % 500
koin_200 = sisa // 200
sisa = sisa % 200
koin_100 = sisa // 100

# OUTPUT
print("\n=========== STRUK BELANJA ===========")
print(f"{nama_barang1} x {qty1} = Rp {total1}")
print(f"{nama_barang2} x {qty2} = Rp {total2}")
print(f"{nama_barang3} x {qty3} = Rp {total3}")
print(f"{nama_barang4} x {qty4} = Rp {total4}")
print(f"{nama_barang5} x {qty5} = Rp {total5}")
print(f"{nama_barang6} x {qty6} = Rp {total6}")
print(f"{nama_barang7} x {qty7} = Rp {total7}")
print(f"{nama_barang8} x {qty8} = Rp {total8}")
print(f"{nama_barang9} x {qty9} = Rp {total9}")
print(f"{nama_barang10} x {qty10} = Rp {total10}")
print(f"{nama_barang11} x {qty11} = Rp {total11}")
print(f"{nama_barang12} x {qty12} = Rp {total12}")
print(f"Total Belanja : Rp {total_belanja}")
print(f"Uang Bayar    : Rp {uang_bayar}")
print(f"Kembalian     : Rp {kembalian}")
print(f"Uang Cukup?   : {uang_cukup}")
print("----- Rincian Kembalian -----")
print(f"Rp 10000 : {lembar_10000} lembar")
print(f"Rp 5000  : {lembar_5000} lembar")
print(f"Rp 2000  : {lembar_2000} lembar")
print(f"Rp 1000  : {lembar_1000} lembar")
print(f"Rp 500   : {koin_500} koin")
print(f"Rp 200   : {koin_200} koin")
print(f"Rp 100   : {koin_100} koin")
print("Terima kasih sudah belanja di Ayu Olshop!")