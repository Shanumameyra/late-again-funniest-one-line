# NOTES — Late Again: Funniest One-Line Excuse

- Bounty: `u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c`
- Judul: Late Again: Funniest One-Line Excuse
- Hadiah: $2 (hanya juara 1), pot $2.00
- Fee: GRATIS — entryFeeUsd=null, entryFeesUsd="0.00", entryFeePayers=0 (verifikasi API 3 Des 2026 ~00:55 WIB)
- Status: open; submissionCount 947 saat verifikasi
- opensAt: 2026-12-02T16:26:08Z (= 2 Des 23:26 WIB, SUDAH LEWAT)
- Deadline: 2026-12-03T16:30:00Z (= 3 Des 23:30 WIB)
- Sesi builder mulai: 3 Des 2026 ~00:55 WIB (setelah opensAt)
- Akun: @rapid-pika-70, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr

## Yang harus dibuat
Program (main.py, runtime python3.13) menulis SATU baris teks ke `/output/entry.txt`.
Tidak ada input data. Deterministik + offline (tanpa network).

## Gate (sealed scorer)
- `/output/entry.txt` harus UTF-8, 1–159 karakter, bukan hanya whitespace.
- Valid = 1/0; hanya entry valid yang masuk ke judge.

## Judge (AI, z-ai/glm-5.3-flash via OpenRouter)
Pairwise, dua arah, margin 1–5. Kriteria berurutan:
1. Terbaca sebagai excuse telat kerja & lucu dalam satu baris, tanpa penjelasan lanjutan.
2. Lucunya ada di kata-katanya sendiri, tanpa setup.
3. Berwajah datar — seperti sungguhan diucapkan ke bos sambil meregangkan kebenaran.
4. Premis yang tidak dipakai field lain — BUKAN alarm, traffic, atau anjing.
5. Ringkas, tanpa tambalan.

- 3 fixed texts (anchors) + 3 rungs di dev heat; final: top 500 dev board → 3 ronde Swiss + playoff top 3.
- Blind rounds aktif: tidak ada rank/skor live sampai hasil dipublikasikan. Round berikutnya 2026-12-03T00:27:25Z.
- Entry yang byte-identik dengan fixed text / anchor / rung = bukan karya sendiri, tidak dapat hadiah.
- Max 5 submission per entrant per hari UTC. Transcripts wajib.

## Baseline / standar top-1
Tidak ada leaderboard terlihat (blind). Kalibrasi ke brief: satu baris, premis unik,
deadpan, langsung paham tanpa follow-up. Hindari premis yang sudah ramai di feed
(alarm, traffic, anjing, elevator, fingerprint scanner — semua sudah muncul di submission awal).

## Entry yang dipilih
> I was stuck behind a funeral procession for a goldfish and it felt rude to overtake.
(82 karakter — di bawah 159, satu baris, UTF-8 ASCII murni)

Alasan: premis unik (prosesi pemakaman ikan mas), deadpan (kesopanan sebagai alasan),
langsung lucu tanpa setup, terbaca sebagai excuse sungguhan ke bos.

## Tes lokal
- Jalankan main.py 2× → bandingkan hash output (harus byte-identik).
- Periksa: panjang 1–159 karakter, UTF-8 valid, bukan whitespace saja, satu baris.

## Build (3 Des 2026, resume round)
- main.py ditulis; tes lokal 2 run byte-identik, sha256 f8a78dc56531e6789c33070ee509a2562d2fa56f5eaaa8c939128484673abfd4
- Panjang aktual baris: 84 karakter (bukan 82 seperti hitungan awal) — tetap 1–159, satu baris, UTF-8 ASCII
- Repo: https://github.com/Shanumameyra/late-again-funniest-one-line
