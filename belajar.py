# # print untuk cetak
# # sytax -- print
# print("hai🙌, fadhilah husna")

# # tipe data : teks/string
# # variable : penyimpanan -- fungsinya:
# # "" : string
# siswa = "husna dan arsya"
# print(siswa)
# # buatlah variable yang isinya umur kalian menggunakan angka
# # contoh : saya berumur 18 tahun hanya 1 variable
# umur = 16
# print(umur)
# print("umur saya", umur, "tahun")

# nama = "husna"
# umur = 16
# print(nama, umur,)

# # kalau bilangan bulat tipe datanya :integer, kalau petik dua tipe datanya string
# nama = "husna"
# umur = 16
# print("umur", nama, umur, "tahun")

# #operator
# print(8+9)#penjumlahan
# print(9-8)#perngurangan
# print(10*10)#perkalian
# print(9/5)#pembagian
# print(15%6)#modulo (sisa bagi)
# print(15/3)#pembagian (pembulat)

# # tipe data desimal : float 


# # Pertemuan Ke-2
# les = "Husna & Arsya"
# print(les)
# # Peraturan penulisan variabel :
# # 1. tidak boleh ada simbol, kecuali (_)
# # 2. Tidak boleh ada spasi
# # 3. boleh menggunakan angka
# # 4. tidak boleh menggunakan nama fungsi

# a = 7
# b = 5
# print(a*b)
# print(a%b) #2
# print(a+b*a) #42

# # Tipe data
# a = "Husna" # String ("..") / ('..')
# b = 54 # Integer => Bilangan Bulat
# c = 1.3 # Float => Bilangan Desimal
# d = True # Boolean (True/False)

# # Cek tipe data
# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))

# # Variabel biasa
# box = "Apel"

# # List => Bisa menyimpan lebih dari 1 data
# box = ["Apel", "Jeruk", "Mangga"]
# print(box)

# # Jika ingin menampilkan hanya data tertentu didalam list ? index
# # Index itu dimulai dari 0
# # [1, 2, 3, 4] > [#0, #1, #2, #3] or [#-4, #-3, #-2, #-1]
# box = ["Apel", "Jeruk", "Mangga", "Nanas"]
# # Jika ingin mengambil data "Jeruk", maka memanggil index? #1
# print(box[1])
# print(box[-1])
# print(box[0]) #Data pertama
# print(box[-1]) #data  terakhir

# # Tugas
# # ada sebuah grup yang terdiri dari Bagas, Arsya, dan Husna. Grup tersebut melakukan kegiatan belajar dari senin sd jumat. sekarang buatkan saya 2 daftar untuk mengindetifikasi informasi diatas. kemudian tampilkan bahwa jadwal les husna pada hari rabu.
# #  output : jadwal les Husna hari Rabu

# name = ["Bagas", "Arsya", "Husna"]
# hari = ["senin", "selasa", "rabu", "kamis", "jumat"]
# print("Jadwal les", name[2], "hari", hari[2])

# name = ["Bagas", "Husna", "Arsya"]
# print(name)

# # Mengubah/Menimpa Isi dari Sebuah Variabel/List
# list1 = ["Apel", 23, True, 7.2]
# print(list1)

# # Mengubah data tertentu dalam sebuah list
# list1[0] = "Mangga"
# print(list1)

# list1[1] = "Banana"
# list1[-1] = False
# print(list1)

# # Tuple => Tempat penyimpanan lebih dari 1 data, yang isinya tidak bisa diubah/ditimpa. (...,...)
# tuple1 = ("Bagas", "Husna", "Arsya")
# print(tuple1)

# # Coba mengubah data index ke 1
# # tuple1[1] = 20 #Tidak support perubahan

# # Set => Tempat penyimpanan lebih dari 1 data, tetapi data tidak boleh dobel. (Data Unique)
# list2 = [1, 2, 2]
# tuple2 = (1, 2, 2)
# set1 = {1, 2, 2}
# print(list2)
# print(tuple2)
# print(set1)


print("==========Pertemuan 3===========")

# Condition (Perkondisian) => if, elif, else => !kondisi akan dijalankan ketika bernilai benar/true
# if => kondisi yang akan di uji pertama kali (wajib ada statment)
# elif => kondisi opsional yang akan di uji setelah if (wajib ada statment)
# else => kondisi terakhir yang akan diuji jika semua kondisi sebelumnya bernilai false (tidak ada statment)

box1 = "bunga"
box2 = 15
box3 = False

if box1 == "Bunga": # False
    print("Aku suka Bunga!")
else:
    print("Aku tidak suka Bunga!")

nilai = 40
if nilai > 80 :
    print("nilai A")
elif nilai > 60 :
    print("nilai B")
elif nilai > 50 :
    print("Nilai C")
elif nilai > 30 :
    print("Nilai E")
else :
    print("Nilai anda terlalu jeblok")

# > 70 => 71++
# >= 70 => 70,71++


utang = 25.000
cash = 50.000
 
if (cash - utang) == 0:
    print("uang anda pas")
elif (cash - utang) > 0:
    print("uang anda kelebihan")
elif (cash -utang) < 0:
    print("uang anda kurang!!!")


# soal 2
# bantu saya untuk mengukur luas tanah milih bokap saya yang bentuknya persegi panjang. panjang = 15 meter & Lebar = 2000 Cm, cek:
# 1. Jika keliling lebih dari sama dengan 70 meter persegi, Cetak = "waktunya Dijual!"
# 2. Jika keliling kurang dari 70 meter persegi, Cetak = "Jangan Dijual"
# 3. Jika selain itu ,maka Cetak = "saya tidak tau!"
# pastikan anda mencetak keliling tanah bokap saya dengan satuan meter dan hasil cek nya.

# Jawab :

# data tanah
panjang = 15 # meter
lebar = 2000 / 100 # ubah cm ke meter (1 m = 100 cm)

# Hitung keliling persegi panjang
keliling = 2 * (panjang + lebar)
print(f"keliling tanah bokap saya = {keliling} meter")

# cek kondisi sesuai ketentuan
if keliling >= 70:
    print("Waktunya Dijual")
elif keliling < 70:
    print("Jangan Dijual")
else :
    print("Saya tidak tau!")