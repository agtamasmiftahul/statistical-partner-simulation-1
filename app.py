import streamlit as st

# Konfigurasi Halaman
st.set_page_config(page_title="Tes Kompetensi Mitra BPS", page_icon="📊", layout="centered")

st.title("📊 Simulasi Tes Kompetensi Mitra Statistik BPS")
st.write("Disusun berdasarkan kisi-kisi: Analogi Kata, Matematika Dasar, Logika Penalaran, dan Pengetahuan Umum BPS (KSA, Survei, Sensus, Peran Enumerator).")

# Data 100 Soal Mitra BPS (Format: Pertanyaan|OpsiA|OpsiB|OpsiC|OpsiD|OpsiE|IndexJawabanBenar)
raw_data = """1. Kepala : Topi = Tangan : ...|Kaki|Sepatu|Sarung Tangan|Baju|Lengan|2
2. Suhu : Termometer = Gempa Bumi : ...|Barometer|Higrometer|Anemometer|Seismograf|Speedometer|3
3. Ikan : Sirip = Burung : ...|Sayap|Bulu|Cakar|Paruh|Ekor|0
4. Koki : Restoran = Guru : ...|Buku|Murid|Sekolah|Kelas|Papan Tulis|2
5. Petani : Cangkul = Fotografer : ...|Kamera|Studio|Model|Lensa|Foto|0
6. Lapar : Makan = Haus : ...|Air|Minum|Gelas|Dingin|Tenggorokan|1
7. Padi : Lumbung = Uang : ...|Dompet|Bank|Brankas|Kasir|Pasar|1
8. Mobil : Garasi = Pesawat : ...|Bandara|Landasan|Hanggar|Terminal|Stasiun|2
9. Siang : Terang = Malam : ...|Bulan|Bintang|Tidur|Gelap|Dingin|3
10. Buku : Kertas = Pakaian : ...|Benang|Jarum|Kain|Mesin Jahit|Lemari|2
11. Hutan : Pohon = Gurun : ...|Batu|Pasir|Air|Unta|Oase|1
12. Cabai : Pedas = Gula : ...|Garam|Kopi|Manis|Pahit|Putih|2
13. Sapi : Rumput = Harimau : ...|Hutan|Daging|Karnivora|Buas|Kandang|1
14. Kayu : Gergaji = Kain : ...|Jarum|Mesin Jahit|Benang|Gunting|Penjahit|3
15. Dokter : Resep = Hakim : ...|Pengadilan|Terdakwa|Vonis|Palu|Hukum|2
16. Mengantuk : Tidur = Lelah : ...|Kerja|Istirahat|Minum|Duduk|Kasur|1
17. Mata : Melihat = Telinga : ...|Suara|Mendengar|Bunyi|Musik|Bising|1
18. Jam : Waktu = Kompas : ...|Arah|Jalan|Hutan|Utara|Peta|0
19. Jarum : Benang = Kuas : ...|Kanvas|Lukisan|Cat|Pelukis|Dinding|2
20. Sepeda : Dikayuh = Perahu : ...|Didorong|Ditarik|Didayung|Dikemudikan|Layar|2
21. Hasil dari 0,35 + 0,45 - 0,20 adalah...|0,50|0,60|0,70|0,80|0,90|1
22. Nilai dari 2,5 x 4 adalah...|8|9|10|11|12|2
23. Jika 3x + 5 = 20, maka nilai x adalah...|3|4|5|6|7|2
24. Hasil dari operasi hitung 15 + 5 x 3 - 10 : 2 adalah...|20|25|30|35|40|1
25. Seorang pedagang membeli barang Rp 50.000 dan menjualnya Rp 60.000. Persentase keuntungannya adalah...|10%|15%|20%|25%|30%|2
26. Jarak pada peta 5 cm, jarak sebenarnya 5 km. Skala peta tersebut adalah...|1 : 1.000|1 : 10.000|1 : 100.000|1 : 1.000.000|1 : 5.000|2
27. Rata-rata dari angka 4, 6, 8, 10, dan 12 adalah...|6|7|8|9|10|2
28. Perbandingan kelereng Andi dan Budi adalah 2 : 3. Jika total kelereng mereka 50, kelereng Budi berjumlah...|20|25|30|35|40|2
29. 40% dari 150 adalah...|40|50|60|70|80|2
30. Hasil dari 3/4 + 1/2 dalam bentuk desimal adalah...|1,00|1,15|1,25|1,50|1,75|2
31. Nilai dari 12,5 : 2,5 adalah...|3|4|5|6|7|2
32. Harga baju Rp 120.000 dengan diskon 15%. Harga yang harus dibayar adalah...|Rp 98.000|Rp 100.000|Rp 102.000|Rp 105.000|Rp 110.000|2
33. Jika 5a - 3 = 12, maka nilai a adalah...|2|3|4|5|6|1
34. Hasil dari 10 + 20 : 5 x 2 adalah...|12|14|16|18|20|3
35. Jarak dua kota 120 km. Jika kecepatan rata-rata 40 km/jam, waktu tempuhnya adalah...|2 jam|2,5 jam|3 jam|3,5 jam|4 jam|2
36. Skala peta 1 : 500.000. Jarak sebenarnya 20 km. Jarak pada peta adalah...|2 cm|3 cm|4 cm|5 cm|6 cm|2
37. Rata-rata berat badan 5 orang adalah 50 kg. Setelah 1 orang bergabung, rata-ratanya menjadi 52 kg. Berat orang baru tersebut adalah...|58 kg|60 kg|62 kg|64 kg|66 kg|2
38. 30% dari X adalah 45. Nilai X adalah...|100|120|150|180|200|2
39. Hasil kali dari 2,4 dan 0,5 adalah...|1,0|1,1|1,2|1,3|1,4|2
40. Andi membeli sepatu Rp 80.000 dan dijual rugi 10%. Harga jual sepatu tersebut adalah...|Rp 70.000|Rp 72.000|Rp 74.000|Rp 76.000|Rp 78.000|1
41. Nilai dari 2/5 dari 200 adalah...|60|70|80|90|100|2
42. Hasil dari 8 + 4 x 2 - 6 adalah...|10|12|14|16|18|0
43. Pada peta berskala 1 : 1.000.000, jarak A dan B adalah 2,5 cm. Jarak sebenarnya adalah...|2,5 km|25 km|250 km|2500 km|25000 km|1
44. Perbandingan usia A : B : C = 1 : 2 : 3. Jika usia C adalah 30 tahun, total usia mereka bertiga adalah...|40|50|60|70|80|2
45. Hasil dari 0,15 + 0,35 + 0,50 adalah...|0,80|0,90|1,00|1,10|1,20|2
46. Jika 7x - 4 = 3x + 12, maka nilai x adalah...|2|3|4|5|6|2
47. Angka 45 adalah berapa persen dari 300?|10%|12%|15%|18%|20%|2
48. Hasil dari 100 - (25 + 15) x 2 adalah...|10|15|20|25|30|2
49. Diskon 25% dari Rp 200.000 adalah sebesar...|Rp 25.000|Rp 40.000|Rp 50.000|Rp 60.000|Rp 75.000|2
50. Jarak di peta 8 cm mewakili 160 km sesungguhnya. Skala peta tersebut adalah...|1 : 20.000|1 : 200.000|1 : 2.000.000|1 : 20.000.000|1 : 2.500.000|2
51. Rina lebih tinggi dari Sita. Tini lebih tinggi dari Rina. Siapa yang paling tinggi?|Rina|Sita|Tini|Sita dan Tini|Tidak dapat ditentukan|2
52. Bus berangkat pukul 08:00 dan menempuh perjalanan selama 2 jam 30 menit. Pukul berapa bus tiba?|10:00|10:15|10:30|10:45|11:00|2
53. Semua kucing mengeong. Mimi adalah seekor kucing. Kesimpulan yang tepat adalah...|Mimi kucing yang diam|Mimi mungkin mengeong|Mimi mengeong|Mimi bukan kucing|Kucing Mimi mengeong|2
54. Jika hujan turun, Andi membawa payung. Hari ini hujan turun. Kesimpulan...|Andi diam di rumah|Andi membawa jas hujan|Andi membawa payung|Andi lupa payung|Hari ini tidak hujan|2
55. Budi berlari lebih cepat dari Andi. Candra berlari lebih lambat dari Andi. Siapa yang berlari paling cepat?|Andi|Budi|Candra|Andi dan Budi|Semua sama cepat|1
56. Rapat tim diadakan setiap 3 hari sekali. Rapat pertama pada hari Senin. Hari apa rapat kedua diadakan?|Selasa|Rabu|Kamis|Jumat|Sabtu|2
57. Jika nilai P lebih besar dari Q, dan R lebih kecil dari Q. Maka pernyataan yang benar adalah...|P lebih kecil dari R|P sama dengan R|P lebih besar dari R|Q paling besar|R lebih besar dari P|2
58. Ada 5 orang antre. A berdiri di belakang B. C berdiri tepat di depan B. Urutan mereka dari depan adalah...|A, B, C|B, C, A|C, B, A|A, C, B|C, A, B|2
59. Semua pekerja proyek memakai helm. Budi tidak memakai helm. Kesimpulan...|Budi lupa helm|Budi adalah bos|Budi mungkin pekerja|Budi bukan pekerja proyek|Budi pekerja proyek yang nakal|3
60. Kereta A berangkat jam 09:00, tiba jam 11:00. Kereta B berangkat jam 09:30, tiba jam 11:00. Kesimpulan...|Kereta A lebih cepat|Kereta B lebih cepat|Kecepatan keduanya sama|Kereta A lebih lambat|Kereta B terlambat|1
61. Jika bilangan X adalah bilangan genap, maka X + 1 pasti merupakan bilangan...|Genap|Ganjil|Prima|Pecahan|Negatif|1
62. Tidak ada burung yang memiliki sisik. Ular memiliki sisik. Kesimpulan...|Ular adalah burung|Burung sama dengan ular|Ular bukan burung|Sebagian burung bersisik|Semua ular adalah burung|2
63. Ani belajar Matematika. Dina belajar Bahasa Inggris. Budi belajar Matematika. Siapa yang belajar mata pelajaran yang sama?|Ani dan Dina|Dina dan Budi|Ani dan Budi|Semuanya sama|Tidak ada|2
64. Tas T lebih berat dari S. Tas U lebih ringan dari S. Tas manakah yang paling berat?|Tas T|Tas S|Tas U|Tas S dan U|Semua sama berat|0
65. Amir menyelesaikan survei dalam 2 jam. Bela menyelesaikannya dalam 3 jam. Siapa yang bekerja lebih cepat?|Bela|Amir|Keduanya sama cepat|Keduanya lambat|Tidak bisa ditentukan|1
66. Setiap hari Kamis adalah hari pasar. Hari ini adalah hari pasar. Kesimpulan...|Besok hari Jumat|Kemarin hari pasar|Hari ini adalah hari Kamis|Hari pasar dibatalkan|Hari pasar setiap hari|2
67. Semua dokter adalah orang pintar. Sebagian pria adalah dokter. Kesimpulan...|Semua pria pintar|Semua dokter adalah pria|Sebagian pria adalah orang pintar|Semua yang pintar adalah pria|Tidak ada pria yang pintar|2
68. X lebih tua dari Y. Z lebih tua dari X. Siapakah yang paling muda?|X|Y|Z|X dan Y|Y dan Z|1
69. Perjalanan udara memakan waktu 1 jam 45 menit. Pesawat mendarat pukul 14:00. Pukul berapa pesawat lepas landas?|12:00|12:15|12:30|12:45|13:15|1
70. Jika A sama dengan B, dan B sama dengan C. Maka kesimpulan yang tepat adalah...|A lebih besar dari C|A lebih kecil dari C|A sama dengan C|A dan C berbeda|B paling besar|2
71. Harga M lebih murah dari N. Harga O lebih mahal dari N. Barang manakah yang paling murah?|N|O|M|M dan N|N dan O|2
72. Jika saya belajar, saya lulus ujian. Saya tidak lulus ujian. Kesimpulan...|Saya mungkin belajar|Saya pasti belajar|Saya sakit|Saya tidak belajar|Ujian dibatalkan|3
73. Pola warna: Merah, Biru, Merah. Pola berikutnya adalah...|Kuning|Hijau|Hitam|Putih|Biru|4
74. S lebih tinggi dari T namun lebih pendek dari R. R lebih pendek dari Q. Siapa yang paling tinggi?|S|T|R|Q|Semua sama tinggi|3
75. Sosialisasi dimulai pukul 07:30 dan selesai pukul 09:00. Berapa menit durasi sosialisasi tersebut?|60 menit|75 menit|90 menit|105 menit|120 menit|2
76. Semua buah memiliki biji. Pisang adalah buah. Kesimpulan...|Pisang tidak berbiji|Pisang adalah sayur|Pisang memiliki biji|Pisang berbiji sedikit|Semua biji adalah buah|2
77. P datang sebelum Q. R datang setelah Q. Siapa yang datang paling pertama?|P|Q|R|P dan Q|Q dan R|0
78. Jika demam, minumlah obat. Budi tidak demam. Kesimpulan dalam logika formal...|Budi pasti minum obat|Budi mungkin minum obat atau tidak (tidak bisa disimpulkan pasti)|Budi dilarang minum obat|Budi sakit perut|Budi pergi ke dokter|1
79. Ada 3 tugas. A dikerjakan sebelum B. C dikerjakan setelah B. Urutan pengerjaannya adalah...|A, C, B|B, A, C|C, B, A|A, B, C|C, A, B|3
80. Sebagian apel berwarna merah. Semua yang berwarna merah rasanya manis. Kesimpulan...|Semua apel rasanya manis|Tidak ada apel yang manis|Sebagian apel rasanya manis|Semua yang manis adalah apel|Apel tidak berwarna merah|2
81. Apa kepanjangan dari metode KSA yang sering digunakan oleh BPS?|Kerangka Survei Area|Kerangka Sampel Acak|Kalkulasi Sensus Agrikultur|Kerangka Sampel Area|Kerangka Sensus Akurat|3
82. Siapakah sebutan untuk petugas lapangan mitra BPS yang bertugas mengumpulkan data atau melakukan wawancara langsung kepada responden?|Supervisor|Kortim (Koordinator Tim)|Enumerator (Pencacah)|Administrator|Analis Data|2
83. Survei BPS yang dilakukan terhadap sampel responden yang sama secara berulang dari waktu ke waktu untuk melihat perubahan dinamika disebut...|Survei Potensi Desa|Survei Panel|Sensus Ekonomi|Survei Cepat|Survei Lintas Sektoral|1
84. Lembaga pemerintah non-kementerian di Indonesia yang memiliki mandat tunggal untuk menyediakan data statistik dasar adalah...|Bappenas|BMKG|BPS (Badan Pusat Statistik)|BKKBN|Kominfo|2
85. Sensus Penduduk yang dilaksanakan oleh BPS bertujuan untuk menghitung jumlah penduduk secara menyeluruh dan dilaksanakan setiap...|1 tahun sekali|3 tahun sekali|5 tahun sekali|10 tahun sekali|15 tahun sekali|3
86. Survei rutin yang dilaksanakan BPS untuk mengumpulkan data mengenai kondisi sosial ekonomi masyarakat, daya beli, dan kemiskinan adalah...|Susenas (Survei Sosial Ekonomi Nasional)|Sakernas|Sensus Pertanian|Podes|Survei Biaya Hidup|0
87. Sensus yang mengumpulkan data mengenai usaha pertanian, peternakan, perikanan, dan kehutanan secara menyeluruh dinamakan...|Sensus Penduduk|Sensus Ekonomi|Sensus Pertanian|Susenas|Sakernas|2
88. Untuk memotret indikator ketenagakerjaan dan angka pengangguran, BPS menyelenggarakan survei yang dikenal dengan singkatan...|Susenas|Sakernas (Survei Angkatan Kerja Nasional)|Podes|IHK|PDB|1
89. Berbeda dengan Sensus Penduduk yang mencacah rumah tangga, unit pencacahan utama pada Sensus Ekonomi yang dilakukan BPS adalah...|Hanya BUMN|Usaha/Perusahaan/Tempat Usaha|Sekolah|Kantor Pemerintahan|Lembaga Swadaya Masyarakat|1
90. Metode pengumpulan data dengan cara mendata atau mewawancarai seluruh populasi (keseluruhan subjek target) tanpa terkecuali disebut metode...|Sampling Acak|Estimasi|Sensus|Survei Sampel|Observasi Parsial|2
91. Dalam statistik, nilai tengah dari sekumpulan data yang telah diurutkan dari yang terkecil hingga terbesar disebut...|Mean (Rata-rata)|Modus|Median|Desil|Kuartil|2
92. Di akhir wawancara survei, formulir/kuesioner yang telah diisi oleh enumerator biasanya akan diperiksa kembali kelengkapannya oleh atasan di lapangan yang disebut...|Responden|Kepala Desa|PML (Pengawas Menengok Lapangan/Supervisor)|Camat|Direktur BPS|2
93. Pihak (bisa berupa individu, rumah tangga, atau pengelola usaha) yang menjadi target sumber informasi/data dalam pelaksanaan sensus atau survei disebut...|Enumerator|Responden|Pewawancara|Auditor|Kalkulator|1
94. Indikator utama yang dipublikasikan oleh BPS setiap bulan untuk mengukur tingkat inflasi/deflasi berdasarkan perubahan harga keranjang barang dan jasa adalah...|Produk Domestik Bruto (PDB)|Indeks Pembangunan Manusia (IPM)|Indeks Harga Konsumen (IHK)|Nilai Tukar Petani (NTP)|Gini Ratio|2
95. Batas nilai pengeluaran minimum yang ditetapkan oleh BPS untuk menentukan apakah seseorang tergolong penduduk miskin atau tidak dinamakan...|Batas Minimum Upah|Garis Kemiskinan|Indeks Gini|Kesenjangan Sosial|Rasio Ketergantungan|1
96. Singkatan dari PDB, yang merupakan salah satu indikator terpenting untuk mengukur ukuran perekonomian dan pertumbuhan ekonomi suatu wilayah, adalah...|Pendapatan Daerah Bersih|Produk Domestik Bruto|Pajak Daerah Berjalan|Penghasilan Devisa Bruto|Pengeluaran Domestik Bersih|1
97. Untuk memudahkan pembagian tugas di lapangan, wilayah pencacahan seorang enumerator dalam suatu sensus dipetakan secara spasial menjadi area kecil yang disebut...|Kecamatan|Desa|Blok Sensus|Provinsi|Kabupaten|2
98. Ukuran yang dipublikasikan oleh BPS untuk melihat ketimpangan atau kesenjangan pengeluaran (distribusi pendapatan) di masyarakat adalah...|Rasio Gini (Gini Ratio)|Tingkat Partisipasi Angkatan Kerja|Indeks Tendensi Konsumen|Indeks Pembangunan Manusia|Nilai Tukar Nelayan|0
99. Publikasi rutin tahunan BPS yang menjadi rujukan utama data statistik bagi pemerintah daerah, akademisi, dan masyarakat luas di suatu wilayah umumnya diberi judul...|Buku Merah|Laporan Akhir Tahun|Provinsi/Kabupaten Dalam Angka (PDA/KDA)|Jurnal Statistik|Statistik Indonesia Terkini|2
100. Metode KSA (Kerangka Sampel Area) secara revolusioner diimplementasikan oleh BPS bekerja sama dengan BPPT (sekarang BRIN) dengan memanfaatkan citra satelit dan observasi lapangan titik amatan khusus untuk mengukur estimasi luas panen komoditas...|Kopi dan Teh|Karet dan Sawit|Padi/Beras dan Jagung|Ikan Laut|Ayam Pedaging|2"""

# Parsing logika soal
questions = []
for line in raw_data.strip().split("\n"):
    parts = line.split("|")
    if len(parts) == 7:
        questions.append({
            "q": parts[0],
            "opts": parts[1:6],
            "ans_idx": int(parts[6])
        })

# Membuat Form Kuis
with st.form("quiz_mitra_bps"):
    user_answers = []
    
    for i, item in enumerate(questions):
        # Pembagian Kategori Soal
        if i == 0:
            st.subheader("Bagian 1: Analogi & Hubungan Kata (Soal 1-20)")
            st.caption("Mengukur kemampuan logika bahasa melalui hubungan antar kata.")
        elif i == 20:
            st.markdown("---")
            st.subheader("Bagian 2: Matematika Dasar (Soal 21-50)")
            st.caption("Operasi hitung, desimal, persentase, skala peta, dan rata-rata.")
        elif i == 50:
            st.markdown("---")
            st.subheader("Bagian 3: Logika & Penalaran (Soal 51-80)")
            st.caption("Penalaran deduktif, silogisme, skenario jadwal, dan urutan/ranking.")
        elif i == 80:
            st.markdown("---")
            st.subheader("Bagian 4: Pengetahuan Umum BPS & Survei (Soal 81-100)")
            st.caption("Kerangka Sampel Area (KSA), Peran Enumerator, jenis Sensus, dan konsep survei BPS.")
            
        options_with_labels = [f"{chr(65+j)}. {opt}" for j, opt in enumerate(item["opts"])]
        
        ans = st.radio(item["q"], options_with_labels, index=None, key=f"bps_{i}")
        user_answers.append(ans)
        st.write("") 

    st.markdown("---")
    submitted = st.form_submit_button("Kumpulkan Jawaban & Cek Skor")

# Logika Penilaian
if submitted:
    score = 0
    salah = []
    
    for i, item in enumerate(questions):
        correct_option_label = f"{chr(65+item['ans_idx'])}. {item['opts'][item['ans_idx']]}"
        
        if user_answers[i] == correct_option_label:
            score += 1
        else:
            salah.append({
                "no": i + 1,
                "kategori": "Analogi" if i < 20 else ("Matematika Dasar" if i < 50 else ("Logika Penalaran" if i < 80 else "Pengetahuan BPS")),
                "jawaban_user": user_answers[i] if user_answers[i] else "Tidak diisi",
                "jawaban_benar": correct_option_label
            })
            
    # Tampilkan Hasil
    st.success(f"📊 Skor Tes Mitra Statistik BPS Kamu: {score} / 100")
    
    if score < 100:
        with st.expander("Lihat Soal yang Dijawab Salah & Kunci Jawabannya"):
            for err in salah:
                st.write(f"**Soal {err['no']}** ({err['kategori']})")
                st.write(f"❌ Jawabanmu: {err['jawaban_user']}")
                st.write(f"✅ Seharusnya: {err['jawaban_benar']}")
                st.write("---")
