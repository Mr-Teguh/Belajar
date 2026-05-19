hijau = "\033[92m"
print(hijau)




daftar_nilai = [] #array kosong untuk menampung nilai

def tambah_nilai(nama, nilai):
    """Tambah data mahasiswa baru ke array"""
    daftar_nilai.append({"nama": nama, "nilai": nilai})
    print(f"{nama} berhasil ditambahkan dengan nilai {nilai}")

def tampilkan_semua():
    """tampilkan semua mahasiswa beserta nilainya"""
    if len(daftar_nilai) == 0:
        print("belum ada data.")
        return
    print("\n===DAFTAR NILAI===")
    for i, mhs in enumerate(daftar_nilai):
        print(f"(i+1). {mhs['nama']} - Nilai: {mhs['nilai']}")
    
def cari_mahasiswa(nama):
    """cari mahasiswa berdasarkan nama"""
    for mhs in daftar_nilai:
        if mhs["nama"].lower() == nama.lower():
            return mhs
        return None

def hitung_rata_rata():
    """hitung rata-rata nilai semua mahasiswa"""
    if len(daftar_nilai) == 0:
        return 0
    total = sum(mhs["nilai"] for mhs in daftar_nilai)
    return total / len(daftar_nilai)

def hapus_mahasiswa(nama):
    """hapus data mahasiswa berdasarkan nama"""
    global daftar_nilai
    daftar_nilai = [mhs for mhs in daftar_nilai if mhs["nama"].lower() != nama.lower()]
    print(f"{nama} berhasil dihapus dari daftar nilai.")

def nilai_tertinggi():
    """cari mahasiswa dengan nilai tertinggi"""
    if len(daftar_nilai) == 0:
        return None
    return max(daftar_nilai, key=lambda mhs: mhs["nilai"])

def tampilkan_lulus():
    """tampilkan mahasiswa yang lulus (nilai >= 70)"""
    lulus = [mhs for mhs in daftar_nilai if mhs['nilai'] >= 70]
    if len(lulus) == 0:
        print("Tidak ada mahasiswa yang lulus.")
        return
    print("\n===MAHASISWA LULUS===")
    for mhs in lulus:
        print(f"{mhs['nama']} - Nilai: {mhs['nilai']} - lulus")
        return lulus


tambah_nilai("Andi", 85)
tambah_nilai("Budi", 72)
tambah_nilai("Citra", 91)
tambah_nilai("Dina", 68)

tampilkan_semua()

print(f"Rata-rata kelas: {hitung_rata_rata():.2f}")

hasil = cari_mahasiswa("Citra")
if hasil:
    print(f"\nDitemukan: {hasil['nama']} dengan nilai {hasil['nilai']}")

hapus_mahasiswa("Budi")
tampilkan_semua()

tertinggi = nilai_tertinggi()
if tertinggi:
    print(f"\nNilai tertinggi: {tertinggi['nama']} dengan nilai {tertinggi['nilai']}")
    tampilkan_lulus()

