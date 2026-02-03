catatan = []
favorit = set()

def tambah_catatan():
    print("\n-- Tambah Catatan Belajar --")
    if favorit:
        print("Mapel favorit:")
        fav_list = sorted(favorit)
        for i, m in enumerate(fav_list, 1):
            print(f"{i}. {m}")
        s = input("Pilih nomor favorit atau ketik nama mapel baru: ").strip()
        if s.isdigit() and 1 <= int(s) <= len(fav_list):
            mapel = fav_list[int(s) - 1]
        else:
            mapel = s if s else input("Nama mapel tidak boleh kosong. Masukkan mapel: ").strip()
    else:
        mapel = input("Mapel: ").strip()
        while not mapel:
            mapel = input("Mapel tidak boleh kosong. Masukkan mapel: ").strip()

    topik = input("Topik: ").strip()
    while not topik:
        topik = input("Topik tidak boleh kosong. Masukkan topik: ").strip()

    while True:
        durasi_str = input("Durasi belajar (menit): ").strip()
        try:
            durasi = int(durasi_str)
            if durasi <= 0:
                print("Durasi harus lebih dari 0.")
                continue
            break
        except ValueError:
            print("Masukkan angka durasi dalam menit.")

    catatan.append({"mapel": mapel, "topik": topik, "durasi": durasi})

    tambah = input(f"Tambahkan '{mapel}' ke mapel favorit? (y/n): ").strip().lower()
    if tambah == 'y':
        favorit.add(mapel)
        print(f"'{mapel}' ditambahkan ke favorit.")

    print("Catatan berhasil ditambahkan.")

def lihat_catatan():
    print("\n-- Daftar Catatan Belajar --")
    if not catatan:
        print("Belum ada catatan belajar.")
        return

    for idx, c in enumerate(catatan, 1):
        fav_mark = " *" if c['mapel'] in favorit else ""
        print(f"{idx}. Mapel: {c['mapel']}{fav_mark}")
        print(f"   Topik: {c['topik']}")
        print(f"   Durasi: {c['durasi']} menit")

    print(f"\nTotal catatan: {len(catatan)}")

def total_waktu():
    total = sum(c['durasi'] for c in catatan)
    jam = total // 60
    menit = total % 60
    print("\n-- Total Waktu Belajar --")
    if total == 0:
        print("Belum ada waktu belajar tercatat.")
    else:
        if jam:
            print(f"Total waktu belajar: {total} menit (~{jam} jam {menit} menit)")
        else:
            print(f"Total waktu belajar: {total} menit")

def menu():
    print("\n=== Study Log App ===")
    print("1. Tambah catatan belajar")
    print("2. Lihat catatan belajar")
    print("3. Total waktu belajar")
    print("4. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        print("Terima kasih, terus semangat belajar!")
        break
    else:
        print("Pilihan tidak valid")