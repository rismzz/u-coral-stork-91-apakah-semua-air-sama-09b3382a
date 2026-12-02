# STATUS — u-coral-stork-91-apakah-semua-air-sama-09b3382a

## Entri
- Kompetisi: Apakah semua air sama? — jawab dalam SATU baris, paling jenaka dan tajam menang.
- Hadiah: $2 WTA. Entries close: 2026-12-03T14:05:00Z (21:05 WIB 3 Des). Result due 25 Des.
- max_per_day: 5.
- Baris entri (106 karakter, 18 kata, satu baris, tanpa trailing newline):
  `Tidak — air mineral diminum, air mata jatuh, air hujan turun, air PDAM ditagih; sama-sama H2O, beda nasib.`

## Uji lokal
- `MAKEFUN_OUTPUT_DIR=/tmp/u-coral-stork-91-apakah-semua-air-sama-09b3382a-out python3 main.py` → `wrote 106 characters`
- entry.txt: 108 byte, 106 karakter, 18 kata, trailing newline: False — GATE PASS (gate kit: UTF-8, 1–140 karakter, bukan hanya whitespace).
- main.py ditulis dalam 2 tool call (write lalu edit/revisi) sesuai aturan thinking_revised.

## Repo
- URL: https://github.com/rismzz/u-coral-stork-91-apakah-semua-air-sama-09b3382a
- Commit final: 9da7826af5abd987f723ea926510267808a13e84 (branch main)
- Remote HEAD == local HEAD: terverifikasi via `git ls-remote origin HEAD`.
- About terverifikasi: homepage https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a, topic `makefun`, visibility PUBLIC.
- `git ls-files`: .gitignore, .makefun/owner.json, LICENSE, README.md, main.py — kit/ TIDAK ter-commit.
- .makefun/owner.json: {"wallet":"GpjYmQrta6MUx3Xbg3WiBRnXzfUpcPWJV4SnXWGQuzux"}
- README: 3 badge live make.fun + footer referral ?ref=aa4mcy45.

## Bundle — BLOKIR (belum ada bundle)
- Lokasi bundle: (belum ada — bundle-v1.tar.gz TIDAK tertulis)
- Perintah bundle (kit fresh, dari dalam kit/):
  `node cli/makefun.mjs bundle --repo <entry dir> --out <entry dir>/bundle-v1.tar.gz --parent-session ~/agents/agent-87f320fc-109d-41c5-8048-8f6d8ca0df7e/sessions/87f320fc-109d-41c5-8048-8f6d8ca0df7e.jsonl --system-prompt ~/workspace/system/system_prompt.md --prompt-file ~/workspace/makefun/prompt-bounty-watch.txt --prompt-origin scheduled --prompt-via "scheduled bounty-watch cron (makefun-bounty-watch)"`
  (catatan: `--prompt-via` wajib ditambahkan — CLI menolak `--prompt-origin scheduled` tanpanya.)
- Hasil: GAGAL — run record tidak utuh, tidak ada bundle yang ditulis. Error persis dari CLI:
  `makefun bundle: the run record is not whole, so no bundle was written (bundle --dry-run prints the record as it stands):`
  - `the MCP servers: the muse-app sessions do not show which MCP servers they used, and bundle reads no MCP config of that harness: name each server the run had with --mcp, or say it had none with --mcp none`
  - `the agent facts: 2 are neither declared nor recorded by every root session, so the site would reject the entry: the provider (--provider), the effort (--effort <level>, or --effort default for the harness's own)`
  - `to fix: ... Say which agent built it: --harness <name> --harness-version <version> --provider <name> --model <id> --effort <level> --notes "<text>".`
- Bundle menemukan 2 session file (sesi build ini + rantai parent), tapi sesi muse-app tidak mencatat provider/effort/MCP server. Perlu keputusan agen utama soal flag `--mcp`, `--provider`, `--effort`, `--harness`, `--model` yang benar — TIDAK ditebak oleh worker.
- Kit check: belum bisa dijalankan (tidak ada bundle).

## SIAP SUBMIT — menunggu agen utama
Entri dibangun, teruji lokal, repo publik + About lengkap. Yang tersisa untuk agen utama: selesaikan blocker bundle di atas (flag agent facts), jalankan kit check, lalu submit.
