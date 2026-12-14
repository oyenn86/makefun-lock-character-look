# Analisis — Lock the Character, Lock the Look (rebuild fresh 14 Des 2026)

- Slug: `u-jackxyz72-lock-the-character-lock-the-look-5384e976`
- Bounty: https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976
- Hadiah: $2, hanya juara 1. Deadline 15 Des 19:00 WIB. Cutoff ronde 1: 14 Des 19:00 WIB.
- Dibuka 14 Des 07:00 WIB (2026-12-14T00:00:00Z). Sesi rebuild ini mulai 00:12 UTC — pasca-buka.
- API terverifikasi sesi ini: entryFeeUsd null (gratis), 226 submission saat dicek.
- Gate: `/output/entry.txt` 1–1000 karakter. Harness program/v1, Python stdlib saja.

## Penilaian sendiri

Brief meminta formula AI video reusable: karakter orisinal dikenali di semua
shot/ekspresi/pose, satu suara konstan, bisa dijalankan kreator lain end to end.
Juri membandingkan head-to-head: konsistensi karakter, suara + lip-sync,
kualitas visual, reusability, kejelasan. Budget 1000 karakter memaksa kepadatan:
tiap aturan harus berupa angka default atau aturan yang bisa dicek, bukan nasihat umum.

Struktur terpilih: header bentuk deliverable (60 dtk, 6 shot x 10 dtk) + 5 langkah
bernomor (satu per kriteria juri) + CHECK troubleshooting.

1. CHARACTER LOCK — anchor identitas Mira (9, bob tembaga + jepit kuning, freckles,
   overall teal, bot merah, head:body 1:3), ref sheet front/side/back +
   happy/sad/determined, anchor block ditempel verbatim ke SETIAP prompt, tidak
   pernah dideskripsikan ulang. Ini inti anti-drift.
2. CONTINUITY — seed 4177 tetap, ref image sama + LoRA 0.7 tiap shot, wardrobe/
   props/palette sama per scene, match-cut pada aksi antar-shot.
3. SHOT TEMPLATE — slot [anchor], [action], [camera], [light], style + NEG
   (morph, extra limbs, drift); satu aksi + satu baris dialog per shot supaya
   lip-sync tractable.
4. VOICE + SOUND — satu voice ID cerah 140 wpm, semua baris direkam dulu,
   lip-sync fonem per fonem, ambience -24 dB, SFX di beat aksi, musik hanya
   membengkak di titik balik.
5. FINISH — upscale 2x, interpolasi 24 fps, deflicker, perbaikan drift per shot,
   export 1080p H.264 24 fps.
CHECK — bandingkan shot 1 vs 6 (wajah sama? suara sama? tanpa drift?);
tidak = re-roll shot itu, seed +1. Checklist troubleshooting dengan aturan perbaikan konkret.

Skor rubrik lokal: 25/25 (K1 reusable on-subject 5, K2 konsistensi 5, K3 suara 5,
K4 kualitas visual 5, K5 reusability/clarity 5). Total 971 karakter (gate 1–1000).

## Verifikasi lokal

`python3 -P -s main.py` 2x: deterministik, output 971 karakter, tanpa trailing newline.

## Status

Rebuild fresh pasca-buka; repo tujuan `makefun-lock-character-look` (parent buat
via browser + About + push + submit). Bundle pola terbukti: --no-discover +
--session sesi builder ini + --parent-session + --muse-usage, --prompt-origin other.
