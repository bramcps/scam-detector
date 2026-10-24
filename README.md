# scam-detector

Pendeteksi pesan penipuan dari screenshot, versi Python. Upload gambar chat,
teksnya dibaca pakai OCR, lalu dicek apakah polanya mirip modus penipuan yang
sering beredar. Ini versi awal yang berbasis machine learning (Naive Bayes);
versi web yang lebih baru dan jalan full di browser ada di
[ai-scam-detector](https://github.com/bramcps/ai-scam-detector).

## Kenapa dibuat

Awalnya ini tugas belajar saya soal klasifikasi teks dan OCR. Idenya sederhana:
banyak orang kena tipu lewat WA/SMS, dan kebanyakan tool deteksi scam cuma
ngerti bahasa Inggris. Jadi saya coba latih model kecil pakai dataset modus
penipuan, terus dibungkus biar bisa dipakai dari gambar, bukan cuma teks mentah.

Anggap ini eksperimen, bukan produk jadi. Hasilnya buat belajar dan coba-coba,
jangan dijadiin satu-satunya patokan apakah sebuah pesan aman atau nggak.

## Isinya apa aja

- **Baca teks dari screenshot** pakai Tesseract OCR.
- **Model klasifikasi** (Multinomial Naive Bayes, scikit-learn) buat nebak
  apakah teksnya mirip pola penipuan.
- **Dua tampilan**: app Streamlit yang gampang (`backend/app.py`) dan versi web
  statis di folder `frontend/`.
- **Script training** kalau mau latih ulang modelnya pakai dataset sendiri.

## Butuh apa

- Python 3.8+
- Tesseract OCR ke-install di sistem

```bash
git clone https://github.com/bramcps/scam-detector.git
cd scam-detector
pip install -r requirements.txt
```

Install Tesseract:
- Windows: unduh dari [sini](https://github.com/UB-Mannheim/tesseract/wiki)
- macOS: `brew install tesseract`
- Linux: `sudo apt-get install tesseract-ocr`

## Cara jalanin

Pakai Streamlit (paling gampang):

```bash
cd backend
streamlit run app.py
# buka http://localhost:8501
```

Atau versi web statis:

```bash
cd frontend
python -m http.server 8000
# buka http://localhost:8000
```

Kalau di Windows Tesseract-nya nggak kedeteksi, set path-nya di `backend/app.py`:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

## Latih ulang modelnya

```bash
cd backend
python train_model.py
```

Ini bakal baca dataset di `data/`, latih model Naive Bayes, lalu simpan hasilnya
(`scam_model.pkl`, `vectorizer.pkl`, `label_encoders.pkl`) ke folder `models/`.

## Struktur

```
frontend/   tampilan web (HTML, CSS, JS)
backend/    app.py (Streamlit) + train_model.py
data/       dataset modus penipuan (CSV)
models/     model hasil training + vectorizer
```

## Cara kerjanya

1. User upload screenshot.
2. Teks diambil dari gambar pakai OCR.
3. Teksnya diubah jadi vektor, lalu dilempar ke model.
4. Model nebak kemungkinan itu penipuan, ditampilkan sama skornya.

## Batasan (jujur aja)

Ini model berbasis pola dari dataset, bukan AI yang beneran "paham" isi pesan.
Modus baru yang kata-katanya beda bisa lolos, dan pesan normal yang kebetulan
mirip bisa ketandai. Jadi pakai hasilnya sebagai peringatan awal. Kalau ragu,
hubungi orangnya lewat nomor lama atau call center resmi, dan cek rekening
tujuan di [cekrekening.id](https://cekrekening.id).

## Terima kasih

Dibuat sebagai proyek belajar — dukungan akademik dari Telkom University dan
kolaborasi sama HUB Team.

## Lisensi

MIT © Mas Bram
