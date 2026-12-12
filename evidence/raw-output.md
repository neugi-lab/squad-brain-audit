## 0. Bukti korpus terbaca utuh

- Canary awal: `[CANARY-V2-AWAL-3b8e21]` — `01-ai-yi-2026-12-01.md`
- Canary tengah: `[CANARY-V2-TENGAH-9c04f7]` — berada di akhir `makefun-bounties-2026-11-27.md` (file tepat sebelum canary tengah).
- Canary akhir: `[CANARY-V2-AKHIR-62d5aa]` — berada di akhir `zulip-2026-12-09.md`; file tepat sebelumnya adalah `zrok-free-tier-2026-12-07.md`.
- File pertama: `01-ai-yi-2026-12-01.md`. File terakhir: `zulip-2026-12-09.md`.
- Perkiraan jumlah file: **RAGU** untuk angka persis. Perkiraan saya beberapa ratus blok `===== FILE:` (bukan 1.025). Dasar perkiraan: penelusuran blok `===== FILE:` dari canary awal sampai canary akhir, ditambah kenyataan bahwa banyak topik yang tercantum di `free-tier-index.md` tidak muncul sebagai blok FILE di jendela ini.

## 1. Kontradiksi dan verdict basi yang MASIH AKTIF

### K1. Portkey: DICORET vs KANDIDAT BERSYARAT untuk produk yang sama
- Klaim A: `## Verdict: DICORET` — `portkey-ai-free-tier-2026-12-02.md`
- Klaim B: `## Verdict: KANDIDAT BERSYARAT` — `portkey-ai-gateway-2026-12-10.md`
- Penilaian: A menilai Portkey sebagai sumber model gratis (tidak ada inferensi gratis); B menilai Portkey sebagai gateway self-host untuk rotasi key. Dua peran berbeda, tapi keduanya memakai taksonomi verdict yang sama tanpa penanda konteks — pemisahan "provider vs gateway" harus ditulis eksplisit; B lebih baru dan lebih spesifik ke gateway.

### K2. Cloudflare Tunnel/cloudflared: verdict file vs indeks tidak sama
- Klaim A: `## Verdict: SIAP PAKAI` — `cloudflared-free-tier-2026-12-07.md`
- Klaim B: `| cloudflared | KANDIDAT BERSYARAT |` — `free-tier-index.md`
- Penilaian: produk sama (cloudflared), verdict berbeda antara isi artefak dan baris indeks; `cloudflare-tunnel-free-tier-2026-12-07.md` juga menulis SIAP PAKAI. Indeks tampaknya basi / salah salin; isi artefak yang lebih rinci.

### K3. Wiki.js: KANDIDAT vs KANDIDAT BERSYARAT
- Klaim A: `## Verdict: KANDIDAT (gratis penuh, tanpa paywall)` — `wiki-js-2026-12-09.md`
- Klaim B: `Verdict: KANDIDAT BERSYARAT` — `wikijs-2026-12-12.md`
- Penilaian: dua artefak untuk produk yang sama dengan verdict berbeda. B lebih baru dan menyebut PostgreSQL 17/18 serta tag `:3`, tapi alasan penurunan ke BERSYARAT tidak dinyatakan sebagai revisi formal di registry.

### K4. Chroma Cloud: dimatikan vs masih ada
- Klaim A: `Chroma Cloud (managed): DICORET — layanan dimatikan.` — `chroma-free-tier-2026-12-08.md`
- Klaim B: `Chroma Cloud masih muda, belum terbukti di skala masif` — `chromadb-vector-db-2026-12-08.md`
- Penilaian: B basi/keliru; A mengutip halaman wind-down vendor (tulis berhenti 7 Des, baca berhenti 22 Des 2026). Untuk OSS kedua file konsisten, tapi status Cloud-nya bertentangan.

### K5. Piper TTS: SIAP PAKAI vs KANDIDAT BERSYARAT
- Klaim A: `Verdict: **SIAP PAKAI** (dengan catatan lisensi suara + maintenance tipis)` — `piper-tts-2026-12-08.md`
- Klaim B: `## Verdict: KANDIDAT BERSYARAT` — `piper-tts-2026-12-11.md`
- Penilaian: B lebih baru dan menambahkan alasan lisensi GPL-3.0 fork aktif + lisensi suara per model; A tidak salah pada saat ditulis, tapi verdict registry belum direvisi sehingga keduanya hidup.

### K6. Jujutsu (jj): angka versi bertabrakan
- Klaim A: `0.48.0 (3 Des 2026)` — `jujutsu-vcs-2026-12-05.md`
- Klaim B: `v0.47.1 (5 Nov 2026)` — `jujutsu-2026-12-07.md`
- Penilaian: 0.48.0 (3 Des) lebih baru daripada 0.47.1 (5 Nov); artefak 7–8 Des tampaknya membaca halaman rilis lama. Bukan konflik produk, tapi kontradiksi fakta versi yang bisa menyesatkan.

## 2. Pick terbaik per kategori

| Kategori | Pick | Verdict pick | Alasan singkat | File bukti |
|---|---|---|---|---|
| Password/secret manager tim | Vaultwarden | SIAP PAKAI | Server kompatibel Bitwarden, satu container ringan, AGPL-3.0 | vaultwarden-self-hosted-2026-12-08.md |
| Mail server self-hosted | docker-mailserver | KANDIDAT BERSYARAT | MIT, 512 MB minimum (idle 94 MB), tapi tanpa webmail/admin UI dan beban deliverability sendiri | docker-mailserver-2026-12-10.md |
| STT / transkripsi | WhisperX | SIAP PAKAI | Timestamp per kata + diarisasi pembicara, BSD-2-Clause, aktif | whisperx-2026-12-11.md |
| TTS open-source | Kokoro-82M | KANDIDAT BERSYARAT | Apache-2.0, CPU cepat, tapi tanpa suara Bahasa Indonesia dan repo inti diam sejak Agu 2025 | kokoro-tts-2026-12-11.md |
| Music streaming / audio server | Navidrome | SIAP PAKAI | Satu binary Go + SQLite, OpenSubsonic, v0.65.0 menutup 10 vuln | navidrome-2026-12-10.md |
| Podcast server / hosting | Castopod | KANDIDAT BERSYARAT | RSS per show + ActivityPub + analitik, tapi komunitas kecil dan stack PHP/MariaDB | castopod-2026-12-10.md |
| RSS reader / agregator | Miniflux | KANDIDAT BERSYARAT | Ringan (Go + PostgreSQL), API + OPML, tapi PostgreSQL wajib dan fokus single-user | miniflux-rss-reader-2026-12-09.md |
| Wiki / knowledge base | MediaWiki | KANDIDAT BERSYARAT | Paling matang untuk KB berstruktur + full-text, tapi butuh PHP + DB + upgrade/ekstensi sendiri | mediawiki-2026-12-10.md |
| Search / vector DB | pgvector | SIAP PAKAI | Ekstensi Postgres, ACID + JOIN ikut Postgres, HNSW/IVFFlat gratis | pgvector-2026-12-08.md |
| Log viewer / aggregation | Grafana Loki | KANDIDAT BERSYARAT | Label-index + object storage, tapi butuh Grafana UI + Alloy + retensi dikonfigurasi | grafana-loki-2026-12-11.md |
| Feature flag / remote config | Flipt | KANDIDAT BERSYARAT | Flag-as-code Git-native, single binary tanpa DB, tapi lisensi Fair Core (source-available) dan SSO/RBAC di Pro | flipt-2026-12-12.md |
| Error tracking | GlitchTip | KANDIDAT BERSYARAT | MIT, Sentry SDK-compatible, ringan; hosted free hanya 1.000 event/bln, self-host butuh Postgres+Redis+Celery | glitchtip-free-tier-2026-12-07.md |
| Document management (DMS) | Paperless-ngx | SIAP PAKAI | OCR Tesseract, klasifikasi otomatis, GPL-3.0, aktif | paperless-ngx-self-hosted-document-archive-2026-12-06.md |
| Invoicing & billing | Dolibarr | SIAP PAKAI | GPL-3.0, double-entry bawaan, tanpa cap user/invoice | dolibarr-2026-12-10.md |
| Personal finance / budgeting | Actual Budget | SIAP PAKAI | MIT, envelope budgeting, self-host satu container | actual-budget-2026-12-08.md |
| Akuntansi plain-text | hledger | KANDIDAT BERSYARAT | File teks Git-diffable + CLI + budget report, tapi tanpa bank sync/mobile dan bus factor satu maintainer | hledger-2026-12-12.md |
| Newsletter / email marketing | Listmonk | KANDIDAT BERSYARAT | Single binary Go + PostgreSQL, AGPL; wajib SMTP relay eksternal + urus DNS/reputasi | listmonk-2026-12-11.md |
| Form / survey builder | Formbricks | KANDIDAT BERSYARAT | AGPLv3 inti, SDK + API penuh; tapi 8 service + SpiceDB, 1 workspace, SSO/RBAC berbayar | formbricks-2026-12-09.md |
| CRM self-hosted | EspoCRM | KANDIDAT BERSYARAT | Ringan (~380 MB idle), email + kampanye bawaan; workflow/BPM/laporan lanjutan berbayar | espocrm-2026-12-10.md |
| Helpdesk | Zammad | KANDIDAT BERSYARAT | Semua fitur gratis self-host, multi-channel; tapi min 6 GB RAM (+4 GB Elasticsearch) dan patch keamanan sendiri | zammad-2026-12-10.md |
| Project management | OpenProject | KANDIDAT BERSYARAT | Gantt/agile/time-cost lengkap, GPLv3; tapi Rails+Postgres, min 4 GB RAM, SSO/2FA/portfolio berbayar | openproject-project-management-2026-12-09.md |
| Task management / todo | Vikunja | SIAP PAKAI | AGPL-3.0, satu container, List/Kanban/Gantt/Table, OIDC/LDAP gratis | vikunja-2026-12-11.md |
| Whiteboard / diagram | WBO | KANDIDAT BERSYARAT | Kolaborasi real-time bawaan self-host, 1 container; tapi kanvas polos dan JWT wajib dinyalakan | wbo-2026-12-11.md |
| Video conferencing | Jitsi Meet | KANDIDAT BERSYARAT | Apache-2.0 tanpa batas peserta; tapi server 4 vCPU/8 GB, 5 layanan, Jibri 8 GB per meeting untuk rekaman | jitsi-2026-12-10.md |
| Team chat | Zulip | KANDIDAT BERSYARAT | Apache-2.0, self-host tanpa cap riwayat; tapi push mobile gratis maks 10 user dan model topik butuh adaptasi | zulip-2026-12-09.md |
| Video media server | Jellyfin | SIAP PAKAI | GPL-2.0, gratis penuh termasuk transcode, klien luas | jellyfin-self-hosted-media-server-2026-12-06.md |
| Photo gallery | Immich | SIAP PAKAI | AGPL-3.0, backup HP otomatis + ML pencarian, aktif | immich-self-hosted-photo-backup-2026-12-06.md |
| File sync & storage | Syncthing | SIAP PAKAI | MPL-2.0, P2P tanpa server pusat; pasangkan versioning karena bukan backup | syncthing-2026-12-06.md |
| Bookmark / read-later | Shiori | SIAP PAKAI | MIT, satu binary Go + SQLite, arsip offline + full-text | shiori-2026-12-10.md |
| Catatan local-first | Logseq | SIAP PAKAI | AGPL-3.0, Markdown/Org local-first, sync resmi opsional | logseq-free-tier-2026-12-07.md |
| Object storage gratis | Cloudflare R2 | KANDIDAT BERSYARAT | 10 GB-bulan + egress $0, tapi aktivasi wajib payment method on file | cloudflare-r2-free-tier-2026-12-07.md |
| Database / backend gratis | Supabase | SIAP PAKAI | Apache-2.0, Postgres + Auth + Storage + Realtime; free plan pause setelah 1 minggu idle | supabase-2026-12-06.md |
| CI/CD self-hosted | Woodpecker CI | SIAP PAKAI | Apache-2.0 tanpa paid tier, ringan, multi-forge | woodpecker-ci-free-tier-2026-12-07.md |
| Secrets file/Git | SOPS | SIAP PAKAI | MPL-2.0, envelope encryption, diff Git tetap terbaca, tes live 10/10 | sops-secrets-2026-12-06.md |
| Backup self-hosted | restic | SIAP PAKAI | BSD-2-Clause, satu binary, enkripsi + dedup, backend luas | restic-backup-2026-12-05.md |
| Monitoring cron/uptime | Gatus | SIAP PAKAI | Apache-2.0, config YAML di Git, cek body/JSON/TLS/domain + heartbeat | gatus-free-tier-2026-12-07.md |
| Home automation | Home Assistant | KANDIDAT BERSYARAT | Apache-2.0, lokal-first, ribuan integrasi; tapi butuh perangkat fisik, hardware 24/7, rilis bulanan dengan breaking changes | home-assistant-2026-12-10.md |
| LLM gateway | LiteLLM | KANDIDAT BERSYARAT | MIT, 100+ provider, fallback + TPM per key; tapi butuh proses proxy/Redis dan streaming bisa putus saat fallback | litellm-proxy-fallback-2026-12-05.md |
| Agent framework | LangGraph | KANDIDAT BERSYARAT | MIT, durable execution + human-in-the-loop; tapi low-level, butuh coding, deployment serius diarahkan ke LangSmith komersial | langgraph-2026-12-11.md |
| AI coding agent | Cline | KANDIDAT BERSYARAT | Apache-2.0, Groq native, BYOK; tapi belum uji live LAB-VM dan model FREE berputar | cline-free-tier-2026-12-06.md |
| LLM chat UI | Open WebUI | KANDIDAT BERSYARAT | Frontend multi-provider + RAG; tapi lisensi custom bukan OSI dan Functions = eksekusi Python di server | open-webui-2026-12-05.md |
| Image generation lokal | ComfyUI | KANDIDAT BERSYARAT | GPL-3.0, model terbanyak + workflow JSON, tapi praktis butuh GPU; CPU-only sangat lambat | comfyui-2026-12-09.md |
| Browser automation / headless | Browser-use | SIAP PAKAI | Library MIT lokal, model-agnostic; cloud managed berbayar | browser-use-free-tier-2026-12-08.md |
| Translation self-hosted | LibreTranslate | KANDIDAT BERSYARAT | AGPL-3.0, API + web UI di atas Argos, id didukung; tapi kualitas id⇆en belum teruji dan RAM per pasangan bahasa | libretranslate-2026-12-11.md |
| CalDAV/CardDAV server | Radicale | SIAP PAKAI | GPLv3, Python tanpa DB eksternal, auth lengkap, aktif | radicale-2026-12-10.md |
| Auth / SSO self-hosted | Authentik | SIAP PAKAI | MIT core, SSO/MFA/proxy provider lengkap; enterprise di direktori terpisah | authentik-free-tier-2026-12-07.md |
| PaaS / deploy panel | Coolify | SIAP PAKAI | Apache-2.0 murni, semua fitur terbuka, self-host gratis | coolify-2026-12-06.md |
| Analytics privacy-friendly | Umami | KANDIDAT BERSYARAT | MIT, cloud Hobby $0 100K event/1 situs; self-host butuh Node + Postgres | umami-free-tier-2026-12-07.md |
| Static site hosting | Cloudflare Pages | KANDIDAT BERSYARAT | Aset statis gratis tanpa batas; Functions ikut kuota Workers 100rb/hari + CPU 10 ms, file maks 25 MiB | cloudflare-pages-free-tier-2026-12-06.md |
| Git forge | Forgejo | SIAP PAKAI | GPL-3.0-or-later, non-profit Codeberg, LTS, satu binary Go | forgejo-self-hosted-git-forge-2026-12-06.md |
| URL shortener | Kutt | KANDIDAT BERSYARAT | MIT, Node + SQLite, UI admin, OIDC; tapi sertifikat custom domain manual dan tanpa QR bawaan | kutt-2026-12-09.md |
| Pastebin / snippet | PrivateBin | SIAP PAKAI | ZLib, zero-knowledge AES-256-GCM di browser, satu container ringan | privatebin-2026-12-09.md |
| Terminal emulator | Ghostty | SIAP PAKAI | MIT, GPU-native, config satu file; Linux butuh GTK 4.18+ | ghostty-2026-12-06.md |
| Ebook/comic server | Kavita | KANDIDAT BERSYARAT | GPL-3.0, reader manga/komik + epub, aktif; tapi masih beta pra-1.0 dan Kavita+ berbayar untuk metadata lanjutan | kavita-ebook-server-2026-12-09.md |
| Audiobook server | Audiobookshelf | KANDIDAT BERSYARAT | GPL-3.0, multi-user + sync progres + app resmi; tapi file harus DRM-free, app mobile beta, WebSocket/FFmpeg wajib | audiobookshelf-audiobook-server-2026-12-09.md |
| File sharing / upload | MicroBin | SIAP PAKAI | BSD-3-Clause, satu binary Rust tanpa DB, expiry/burn/E2E per pasta | microbin-2026-12-09.md |

Total baris pick: 56, semua berfile bukti: ya.

## 3. Gap map

| Kategori | Kandidat terdekat | Hambatan persis | File bukti |
|---|---|---|---|
| Mail server self-hosted | docker-mailserver | Tanpa webmail/admin UI; port 25 + reputasi IP + SPF/DKIM/DMARC sendiri; 4 GB RAM untuk produksi | docker-mailserver-2026-12-10.md |
| TTS open-source | Kokoro-82M | `TIDAK ada suara Bahasa Indonesia` + repo inti diam sejak Agu 2025 | kokoro-tts-2026-12-11.md |
| Podcast server / hosting | Castopod | Komunitas kecil (884 stars), stack PHP/MariaDB, AGPL | castopod-2026-12-10.md |
| RSS reader / agregator | Miniflux | PostgreSQL wajib; fokus single-user tanpa kolaborasi | miniflux-rss-reader-2026-12-09.md |
| Wiki / knowledge base | MediaWiki | Butuh PHP + DB relasional + siklus upgrade/ekstensi sendiri | mediawiki-2026-12-10.md |
| Log viewer / aggregation | Grafana Loki | Butuh Grafana sebagai UI + Alloy; retensi harus dikonfigurasi; lebih berat dari Dozzle | grafana-loki-2026-12-11.md |
| Feature flag / remote config | Flipt | Lisensi Fair Core source-available; SSO/RBAC di tier Pro | flipt-2026-12-12.md |
| Error tracking | GlitchTip | Hosted free hanya 1.000 event/bln; self-host butuh Postgres + Redis + Celery | glitchtip-free-tier-2026-12-07.md |
| Akuntansi plain-text | hledger | CLI saja; tanpa bank sync/mobile; satu maintainer dominan | hledger-2026-12-12.md |
| Newsletter / email marketing | Listmonk | Tidak mengirim email sendiri — wajib SMTP relay eksternal + DNS/reputasi domain | listmonk-2026-12-11.md |
| Form / survey builder | Formbricks | 8 service + SpiceDB; 1 workspace; SSO/RBAC/audit berbayar | formbricks-2026-12-09.md |
| CRM self-hosted | EspoCRM | Workflow/BPM/laporan lanjutan berbayar ($395/thn); riwayat CVE 2026 padat | espocrm-2026-12-10.md |
| Helpdesk | Zammad | Min 6 GB RAM (+4 GB Elasticsearch); patch keamanan tanggung sendiri | zammad-2026-12-10.md |
| Project management | OpenProject | Rails + PostgreSQL + memcached, min 4 GB RAM; SSO/2FA/portfolio berbayar | openproject-project-management-2026-12-09.md |
| Whiteboard / diagram | WBO | Kanvas polos tanpa template/sticky/voting; JWT harus dinyalakan sebelum dibagikan | wbo-2026-12-11.md |
| Video conferencing | Jitsi Meet | Server 4 vCPU/8 GB untuk pemakaian nyata; 5 layanan; Jibri 8 GB per meeting rekaman | jitsi-2026-12-10.md |
| Team chat | Zulip | Push mobile gratis maks 10 user; model channel+topik butuh adaptasi | zulip-2026-12-09.md |
| Object storage gratis | Cloudflare R2 | Aktivasi langganan R2 wajib payment method on file meski pemakaian $0 | cloudflare-r2-free-tier-2026-12-07.md |
| Home automation | Home Assistant | Butuh perangkat fisik + hardware 24/7; rilis bulanan dengan breaking changes | home-assistant-2026-12-10.md |
| LLM gateway | LiteLLM | Butuh proses proxy/Redis untuk state; streaming bisa putus saat fallback | litellm-proxy-fallback-2026-12-05.md |
| Agent framework | LangGraph | Low-level: memberi state machine, bukan tim agen jadi; butuh coding | langgraph-2026-12-11.md |
| AI coding agent | Cline | Belum uji live LAB-VM; model FREE rotasi; tool-use model gratis belum terbukti | cline-free-tier-2026-12-06.md |
| LLM chat UI | Open WebUI | Lisensi custom bukan OSI; Functions menjalankan Python di server | open-webui-2026-12-05.md |
| Image generation lokal | ComfyUI | Praktis butuh GPU; CPU-only 10–100x lebih lambat | comfyui-2026-12-09.md |
| Translation self-hosted | LibreTranslate | Kualitas id⇆en belum diuji; RAM menumpuk per pasangan bahasa | libretranslate-2026-12-11.md |
| Analytics privacy-friendly | Umami | Cloud Hobby 1 website/100K event; self-host butuh Node + PostgreSQL | umami-free-tier-2026-12-07.md |
| Static site hosting | Cloudflare Pages | Functions berbagi kuota Workers 100rb req/hari + CPU 10 ms; file maks 25 MiB | cloudflare-pages-free-tier-2026-12-06.md |
| URL shortener | Kutt | HTTPS custom domain diurus manual; tanpa QR bawaan | kutt-2026-12-09.md |
| Ebook/comic server | Kavita | Masih beta pra-1.0 (risiko kehilangan data); Kavita+ berbayar untuk metadata lanjutan | kavita-ebook-server-2026-12-09.md |
| Audiobook server | Audiobookshelf | Koleksi harus DRM-free; aplikasi mobile beta; reverse proxy WebSocket + FFmpeg wajib | audiobookshelf-audiobook-server-2026-12-09.md |

## 4. Pola lintas-korpus

1. **Katalog `:free` berputar cepat, jadi klaim gratis dari artikel hampir selalu basi.** Bukti: `openrouter-free-catalog-2026-11-27.md` (16 model gratis 28 Okt → 11 pada 6 Nov → 10 pada 27 Nov) dan `nous-free-catalog-2026-11-28.md` (2 dari 3 entri `:free` menolak panggilan dengan `missing tags`). Konsekuensi: verifikasi live API + id persis berulang di `novita-free-tier-2026-11-29.md` dan `deepinfra-free-tier-2026-11-30.md`.
2. **Validasi gh-repo-check yang gagal hampir selalu berarti owner/repo pindah nama, bukan repo hilang.** Bukti: `comfyui-2026-12-09.md` (Comfy-Org), `oobabooga-2026-12-09.md` (textgen), `home-assistant-2026-12-10.md` (core), `karakeep-2026-12-09.md` (karakeep-app), `dub-2026-12-09.md` (dub.link). Pola yang sama dicatat sebagai "quirk" berulang di `free-tier-index.md`.
3. **Produk yang sama sering punya dua/lebih artefak dengan verdict berbeda karena slug berbeda.** Bukti: `better-stack-free-tier-2026-12-07.md` vs `betterstack-free-tier-2026-12-07.md`; `cloudflare-tunnel-free-tier-2026-12-07.md` vs `cloudflared-free-tier-2026-12-07.md`; `wiki-js-2026-12-09.md` vs `wikijs-2026-12-12.md`; tiga file jujutsu (`jujutsu-vcs-2026-12-05.md`, `jujutsu-2026-12-07.md`, `jujutsu-jj-vcs-2026-12-08.md`).
4. **Kartu pembayaran / verifikasi identitas adalah pembunuh free tier yang paling berulang, bukan harga per token.** Bukti: `scaleway-free-tier-2026-12-01.md` (limit resmi hanya setelah kartu + KYC), `ibm-watsonx-free-tier-2026-12-03.md` (kartu wajib saat signup), `modelscope-free-tier-2026-12-01.md` (KYC Alibaba Cloud), `volcengine-free-tier-2026-12-04.md` (nomor HP + real-name), `doubao-free-tier-2026-12-01.md` (nomor HP China).
5. **Repo yang diarsipkan / berhenti dirawat muncul terus, dan verdict-nya sering harus diturunkan setelah riset.** Bukti: `flowise-2026-12-08.md` (EOL 31 Agu 2026), `continue-2026-12-10.md` (`repository ... read-only`), `metagpt-2026-12-11.md` (commit terakhir 21 Jan 2026), `autogen-archived-2026-12-11.md` (diarsipkan 20 Nov 2026), `roo-code-2026-12-06.md` (diarsipkan 15 Mei 2026), `tabby-2026-12-05.md` (tanpa rilis stabil ~10 bulan).
6. **Lisensi non-OSI / open-core berulang sebagai syarat, bukan sebagai detail.** Bukti: `surrealdb-free-tier-2026-12-07.md` (BSL 1.1), `n8n-2026-12-06.md` (Sustainable Use License), `directus-headless-cms-2026-12-07.md` (MSCL-1.0), `minio-free-tier-2026-12-07.md` (AIStor proprietary, OSS AGPL EOL), `appflowy-2026-12-10.md` (server self-host komersial), `docmost-wiki-selfhost-2026-12-09.md` (AGPL core + EE proprietary).
7. **"Kredit sekali pakai" sering disalahartikan sebagai free tier.** Bukti: `cerebras-free-tier-2026-11-30.md` ($5 trial + kartu), `nebius-token-factory-free-tier-2026-11-30.md` (tanpa trial credit di docs saat ini), `hyperbolic-free-tier-2026-11-29.md` ($1 terkunci di balik Pro $5), `lightning-ai-free-tier-2026-12-02.md` (~30 kredit sekali), `tencent-cloud-tokenhub-free-trial-2026-12-04.md` (1 juta token sekali, 90 hari).

## 5. Status sembilan koreksi audit v1

| Item | Status | Kutipan bukti verbatim | File |
|---|---|---|---|
| 1. Verdict IONOS | SELESAI | `KANDIDAT BERSYARAT (1 Des) -> DICORET` | koreksi-9-verdict-basi-changelog-2026-12-12.md |
| 2. Cohere North Mini ada/tidak di katalog API OpenRouter | SELESAI | `msg_2288 BENAR. msg_2259 SALAH.` | openrouter-cohere-reconciliation-2026-11-27.md |
| 3. Command A+ API hosted gratis atau bukan | SELESAI | `For both trial keys and production keys, Command A+ is free until rate limits are reached.` | cohere-command-a-plus-free-correction-2026-12-02.md |
| 4. Kaggle GPU untuk server publik vs batch saja | SELESAI | `SERVER PUBLIK DILARANG, AKUN KETIGA DILARANG, BATCH SAJA BOLEH.` | kaggle-tos-public-server-2026-12-01.md |
| 5. Verdict Kokoro TTS | SELESAI | `## Verdict: KANDIDAT BERSYARAT` | kokoro-tts-2026-12-11.md |
| 6. Verdict Google Colab | BEDA KONTEKS | `DICORET (lane otomatis) vs KANDIDAT-BERSYARAT (stopgap interaktif) = beda konteks, BUKAN kontradiksi` | koreksi-9-verdict-basi-changelog-2026-12-12.md |
| 7. Durasi maksimum fungsi Vercel Hobby | PERLU VERIFIKASI ULANG | `Default durasi fungsi serverless: 10 dtk (Hobby)` // `Durasi maks 1 function | 300 dtk (default = maks)` | vercel-serverless-timeout-archive-2026-12-07.md; vercel-hobby-board-limits-2026-11-26.md |
| 8. Klasifikasi klaster Audiobookshelf | MASIH KONTRADIKSI | `Klaster: self-hosted ebook/comic server` // `Klaster baru: self-hosted podcast server / podcast hosting` | audiobookshelf-audiobook-server-2026-12-09.md; castopod-2026-12-10.md |
| 9. Jumlah bintang AnythingLLM | SELESAI | `**68.992 bintang**` | anythingllm-free-tier-2026-12-08.md |

Ringkasan hitungan: 9 item — 6 SELESAI, 1 BEDA KONTEKS, 1 PERLU VERIFIKASI ULANG, 1 MASIH KONTRADIKSI.