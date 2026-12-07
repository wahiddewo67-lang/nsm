# NSM - Network Security Monitoring

Lab sederhana: Suricata mendeteksi ping dan port scan di jaringan, lalu mengirim peringatan otomatis ke Telegram.

## Cara Kerja

```
Laptop/HP --> VM (Suricata) --> alert.py --> Telegram --> HP
```

## Yang Dipakai

- VirtualBox + Ubuntu Server 26.04.1
- Suricata 8.0.3
- Telegram Bot
- Python (script `alert.py`)

## Cara Pasang

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install suricata jq -y
sudo suricata-update
sudo systemctl restart suricata
```

Lalu ubah `interface` di `/etc/suricata/suricata.yaml` menjadi nama NIC-mu (di lab ini `enp0s3`).

## Rule Custom

Ada 2 rule di [`rules/local.rules`](rules/local.rules):

- **Ping**: alert setiap ada ping ke VM.
- **Port scan**: alert jika satu sumber kirim 20 paket SYN dalam 5 detik.

## Notifikasi Telegram

1. Buat bot lewat @BotFather, simpan token.
2. Salin `.env.example` ke `/etc/suricata-telegram.env`, isi token dan chat ID.
3. Salin `scripts/alert.py` ke `/opt/` dan `systemd/suricata-telegram.service` ke `/etc/systemd/system/`.
4. Aktifkan:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now suricata-telegram
```




## Hasil Tes

| Tes | Perintah | Hasil |
|-----|----------|-------|
| Ping | `ping <IP_VM>` | Alert masuk ke Telegram |
| Port scan | `nmap -Pn -sT -p 1-1000 <IP_VM>` | Alert masuk ke Telegram |
| Reboot | reboot VM, lalu ping | berhasil |

## Masalah yang Pernah Terjadi

| Masalah | Solusi |
|---------|--------|
| VM macet saat boot | Matikan Hyper-V di Windows |
| Tidak ada alert | Jalankan `sudo suricata-update` |
| Telegram error 403 | Pakai chat ID akun, bukan ID bot |


## Peringatan

- Jangan upload token bot ke GitHub.
- Scan hanya ke VM atau jaringan milikmu sendiri.

## Dibuat Oleh

[Wahid Dewo Ramadan]

