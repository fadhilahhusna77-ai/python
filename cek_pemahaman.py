# 1
# Variable itu apa?
# Berapa macam jenis/type data yang bisa dimasukkan ke dalam variable? (yang kamu tau)
# 1. string => "abcd"
# 2. float =>














# Soal 1 :
# suatu hari si kancil mencuri mentimun, tomat, dan gubis, tetapi dikarenakan kancil sangat cerdik,
# Dia tidak sembarangan mencuri. Si kancil mempunyai jadwal, sebagai berikut :
# Senin = Mentimun
# Selasa = Mentimun
# Rabu = tomat
# Kamis = Libur
# Jumat = Gubis
# Sabtu = tomat
# Minggu = Gubis
# Tugas :
# 1. Bantu rapikan jadwal si kancil ke dalam bentuk array
# 2. dari array tersebut,tampilkan ada berapa jenis yang dicuri si kancil selama seminggu
# 3. Tampilkan "pada hari selasa, si kancil mencuri mentimun" , ambil "Mentimun"dari array yang sudah kamu buat
# 4. ubah jadwal kancil yang hari sabtu = tomat

# Clue :
# No 1
curian = {"Mentimun", "Tomat", "Libur", "Gubis", "Libur", "Gubis"}
# No 2
print(curian[1], curian[2], curian[-1])
# No 3
print("pada hari selasa, si kancil mencuri", curian[1])
# No 4
curian[-2] = "Tomat"
print(curian)
 