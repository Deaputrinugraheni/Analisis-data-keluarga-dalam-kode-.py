import sys        # Mengimpor modul 'sys' untuk mengakses konfigurasi sistem Python
import csv        # Mengimpor modul 'csv' untuk membaca dan memproses file format CSV
import os         # Mengimpor modul 'os' untuk interaksi dengan sistem operasi (cek file)

# Mengatur batas kedalaman rekursi menjadi 2000 untuk mencegah error pada Tree yang dalam
sys.setrecursionlimit(2000)

# Membuat variabel konstanta berisi nama file target yang akan dibaca
NAMA_FILE_CSV = 'Data-keluarga.csv'

# =================================================================
#       BAGIAN 1: FUNGSI PEMBACAAN DATA EKSTERNAL
# =================================================================

def baca_data_csv_eksternal():
    """Fungsi untuk membaca data dari file CSV eksternal."""
    data_list = []                                      # Menyiapkan list kosong untuk menyimpan hasil pembacaan
    
    if not os.path.exists(NAMA_FILE_CSV):               # Mengecek apakah file 'Data .csv' ada di folder komputer
        print(f"ERROR: File '{NAMA_FILE_CSV}' hilang!") # Mencetak pesan error jika file tidak ditemukan
        return []                                       # Mengembalikan list kosong dan keluar dari fungsi

    try:                                                # Memulai blok 'try' untuk menangani potensi error saat membuka file
        with open(NAMA_FILE_CSV, mode='r', encoding='utf-8') as file:  # Membuka file mode baca ('r') dengan encoding utf-8
            csv_reader = csv.reader(file, delimiter=';') # Membuat objek pembaca CSV dengan pemisah titik koma (;)
            
            header = next(csv_reader, None)             # Membaca baris pertama (judul kolom) agar tidak masuk ke data
            
            for row in csv_reader:                      # Melakukan perulangan (looping) untuk setiap baris data di file
                if row and len(row) >= 6:               # Validasi: Pastikan baris tidak kosong & punya minimal 6 kolom
                    try:                                # Coba proses data (antisipasi jika ada format angka yang salah)
                        nama = row[0]                   # Mengambil data kolom ke-0 (Nama)
                        usia = int(row[1])              # Mengambil kolom ke-1 (Usia) dan ubah jadi angka (integer)
                        berat = int(row[2])             # Mengambil kolom ke-2 (Berat) dan ubah jadi integer
                        tinggi = int(row[3])            # Mengambil kolom ke-3 (Tinggi) dan ubah jadi integer
                        pendidikan = row[4]             # Mengambil kolom ke-4 (Pendidikan)
                        alamat = row[5]                 # Mengambil kolom ke-5 (Alamat)
                        
                        # Memasukkan data yang sudah bersih ke dalam list 'data_list'
                        data_list.append((nama, usia, berat, tinggi, pendidikan, alamat))
                    except ValueError:                  # Jika ada error konversi angka (misal: usia berisi huruf)
                        continue                        # Lewati baris yang rusak ini, lanjut ke baris berikutnya
                        
    except Exception as e:                              # Menangkap error lain (misal file corrupt/hak akses ditolak)
        print(f"Terjadi kesalahan: {e}")                # Tampilkan pesan kesalahan
        
    return data_list                                    # Mengembalikan list berisi data lengkap ke pemanggil fungsi

# =================================================================
#       BAGIAN 2: FUNGSI LOGIKA & MATEMATIKA
# =================================================================

def cek_ganjil_genap(angka):
    # Jika sisa bagi angka dengan 2 adalah 0, maka Genap. Jika tidak, Ganjil.
    return "Genap" if angka % 2 == 0 else "Ganjil"

def cek_prima(angka):
    if angka <= 1: return "Bukan Prima"                 # Angka 1 atau kurang bukan bilangan prima
    for i in range(2, int(angka**0.5) + 1):             # Loop dari 2 sampai akar kuadrat dari angka tersebut
        if angka % i == 0: return "Bukan Prima"         # Jika bisa dibagi bilangan lain, berarti bukan prima
    return "Prima"                                      # Jika loop selesai tanpa pembagi, berarti prima

def hitung_vokal(teks):
    vokal = "aiueo"                                     # Daftar huruf vokal
    # Menghitung jumlah huruf di teks yang ada di daftar vokal (case insensitive)
    return sum(1 for huruf in teks if huruf.lower() in vokal)

def hitung_konsonan(teks):
    vokal = "aiueo"                                     # Daftar huruf vokal sebagai acuan
    konsonan_count = 0                                  # Inisialisasi penghitung konsonan mulai dari 0
    for huruf in teks:                                  # Cek setiap huruf dalam teks
        # Jika karakter adalah huruf (bukan angka/spasi) DAN bukan vokal
        if huruf.isalpha() and huruf.lower() not in vokal:
            konsonan_count += 1                         # Tambahkan 1 ke penghitung
    return konsonan_count                               # Kembalikan total jumlah konsonan

# =================================================================
#       BAGIAN 3: ALGORITMA SORTING (BUBBLE SORT)
# =================================================================

def bubble_sort_usia(data_list):
    data_urut = data_list.copy()                        # Buat duplikat list agar data asli tidak teracak
    n = len(data_urut)                                  # Hitung jumlah total data
    
    for i in range(n):                                  # Loop Luar: Ulangi proses sebanyak jumlah data
        for j in range(0, n - i - 1):                   # Loop Dalam: Bandingkan elemen berpasangan sampai batas i
            # Bandingkan usia (index 1) elemen sekarang (j) dengan elemen depannya (j+1)
            if data_urut[j][1] > data_urut[j+1][1]:     
                # Jika usia depan lebih kecil, tukar posisi (Swap)
                data_urut[j], data_urut[j+1] = data_urut[j+1], data_urut[j]
    return data_urut                                    # Kembalikan list yang sudah terurut

# =================================================================
#       BAGIAN 4: ALGORITMA SEARCHING (SEQUENTIAL SEARCH)
# =================================================================

def pencarian_sequential(alist, item_dicari):
    pos = 0                                             # Posisi awal pencarian (index 0)
    found = False                                       # Status awal: belum ketemu
    data_hasil = None                                   # Variabel penampung hasil
    
    # Loop selama index masih valid DAN data belum ditemukan
    while pos < len(alist) and not found:
        nama_di_data = alist[pos][0].lower()            # Ambil nama dari data, ubah ke huruf kecil
        nama_dicari = item_dicari.lower()               # Ambil input user, ubah ke huruf kecil
        
        if nama_dicari in nama_di_data:                 # Cek apakah input user ada di dalam nama data (substring)
            found = True                                # Tandai status ketemu
            data_hasil = alist[pos]                     # Simpan data yang ditemukan
        else:
            pos = pos + 1                               # Pindah ke index berikutnya
            
    return found, data_hasil                            # Kembalikan status ketemu dan datanya

# =================================================================
#       BAGIAN 5: STRUKTUR DATA TREE (BINARY TREE)
# =================================================================

class Anggota:
    def __init__(self, nama, usia, berat, tinggi, pend, almt): # Constructor untuk membuat objek Node baru
        self.nama = nama                                # Simpan data nama ke atribut node
        self.usia = usia                                # Simpan data usia ke atribut node
        self.berat = berat                              # Simpan data berat ke atribut node
        self.tinggi = tinggi                            # Simpan data tinggi ke atribut node
        self.pendidikan = pend                          # Simpan data pendidikan ke atribut node
        self.alamat = almt                              # Simpan data alamat ke atribut node
        self.kiri = None                                # Pointer ke anak kiri (awalnya kosong)
        self.kanan = None                               # Pointer ke anak kanan (awalnya kosong)

def sisip_anggota(root, nama, usia, berat, tinggi, pend, almt):
    if root is None:                                    # Base case: Jika posisi kosong, buat node baru di sini
        return Anggota(nama, usia, berat, tinggi, pend, almt)
    
    if usia < root.usia:                                # Jika usia baru LEBIH KECIL dari root saat ini
        # Rekursif: Cari tempat kosong di sebelah KIRI
        root.kiri = sisip_anggota(root.kiri, nama, usia, berat, tinggi, pend, almt)
    elif usia > root.usia:                              # Jika usia baru LEBIH BESAR dari root saat ini
        # Rekursif: Cari tempat kosong di sebelah KANAN
        root.kanan = sisip_anggota(root.kanan, nama, usia, berat, tinggi, pend, almt)
    
    return root                                         # Kembalikan node root yang sudah diperbarui strukturnya

def penelusuran_inorder(root, hasil=None):
    if hasil is None: hasil = []                        # Inisialisasi list penampung jika belum ada
    
    if root:                                            # Jika node saat ini ada isinya (tidak None)
        penelusuran_inorder(root.kiri, hasil)           # 1. Kunjungi anak KIRI dulu (sampai mentok)
        
        # 2. Proses/Simpan data node saat ini (tengah)
        hasil.append(f"Nama: {root.nama:<25} | Usia: {root.usia} th | Pend: {root.pendidikan}") 
        
        penelusuran_inorder(root.kanan, hasil)          # 3. Kunjungi anak KANAN
        
    return hasil                                        # Kembalikan list hasil urutan

# =================================================================
#                       PROGRAM UTAMA
# =================================================================

if __name__ == "__main__":                              # Memastikan kode ini hanya jalan jika file dijalankan langsung
    print("=========================================")  # Cetak garis pembatas
    print(f"   PROGRAM ANALISIS DATA: {NAMA_FILE_CSV}") # Cetak judul program dengan nama file
    print("=========================================\n")# Cetak garis pembatas penutup header

    data_keluarga_list = baca_data_csv_eksternal()      # Panggil fungsi baca CSV dan simpan hasilnya
    
    if not data_keluarga_list:                          # Cek jika data kosong (gagal baca)
        print("Data kosong atau file tidak terbaca.")   # Beri info ke user
        sys.exit()                                      # Matikan program secara paksa

    print(f"SUKSES: Memuat {len(data_keluarga_list)} data.\n") # Info sukses load data

    # FITUR 1 
    print(">>> FITUR 1: ANALISIS USIA & NAMA")          # Judul fitur 1
    print("-" * 105)                                    # Garis pemisah panjang
    # Cetak header tabel dengan formatting rata kiri (<) dan lebar kolom tertentu
    print(f"{'Nama':<25} | {'Usia':<5} | {'Ganjil/Genap':<12} | {'Prima?':<12} | {'Vokal':<6} | {'Konsonan':<6}")
    print("-" * 105)                                    # Garis pemisah
    
    for data in data_keluarga_list:                     # Loop setiap baris data
        vokal_count = hitung_vokal(data[0])             # Hitung vokal nama (index 0)
        konsonan_count = hitung_konsonan(data[0])       # Hitung konsonan nama (index 0)
        
        # Cetak baris data dengan format kolom yang rapi
        print(f"{data[0]:<25} | {data[1]:<5} | {cek_ganjil_genap(data[1]):<12} | {cek_prima(data[1]):<12} | {vokal_count:<6} | {konsonan_count:<6}")
    print("-" * 105 + "\n")                             # Penutup tabel

    # FITUR 2 
    print(">>> FITUR 2: SORTING USIA (BUBBLE SORT)")    # Judul fitur 2
    data_terurut = bubble_sort_usia(data_keluarga_list) # Panggil fungsi sorting
    for i, data in enumerate(data_terurut):             # Loop hasil sorting dengan index (i)
        print(f"{i+1}. {data[0]} ({data[1]} th) - {data[4]}") # Cetak data terurut
    print("\n")                                         # Baris baru

    # FITUR 3 
    print(">>> FITUR 3: SEARCHING (Nama)")              # Judul fitur 3
    target = input("Cari nama (misal 'astuti'): ")      # Minta input user
    
    ketemu, hasil = pencarian_sequential(data_keluarga_list, target) # Panggil fungsi cari
    
    if ketemu:                                          # Jika ketemu (True)
        print(f">> DITEMUKAN! Nama: '{hasil[0]}'")      # Tampilkan nama
        print(f"   Usia       : {hasil[1]} th")         # Tampilkan usia
        print(f"   Pendidikan : {hasil[4]}")            # Tampilkan pendidikan
    else:                                               # Jika tidak ketemu (False)
        print(f">> Data '{target}' TIDAK ditemukan.")   # Info data hilang
    print("\n")

    # FITUR 4 
    print(">>> FITUR 4: SILSILAH (BINARY TREE)")        # Judul fitur 4
    root = None                                         # Siapkan tree kosong
    for data in data_keluarga_list:                     # Loop semua data
        # Masukkan data satu per satu ke dalam Tree
        root = sisip_anggota(root, data[0], data[1], data[2], data[3], data[4], data[5])
    
    print("Urutan Usia (Inorder Traversal):")           # Judul output tree
    hasil_tree = penelusuran_inorder(root)              # Ambil data terurut dari tree
    for item in hasil_tree:                             # Loop hasil tree
        print(f"- {item}")                              # Cetak item

    print("\n=========================================") # Footer
    print("SELESAI")                                    # Penanda program berakhir