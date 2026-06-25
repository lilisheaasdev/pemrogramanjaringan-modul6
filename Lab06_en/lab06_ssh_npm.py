#!/usr/bin/env python3
# lab06_ssh_npm_modified.py
# Modifikasi Praktikum 6 oleh NIM 120 Anjeli Tajriani Raihanna - Remote MikroTik via SSH menggunakan Paramiko

import argparse
import paramiko
import sys

PORT_DEFAULT = 22
PERINTAH_DEFAULT = 'hostname' 

# ALUR 3: FUNGSI INTI UNTUK EKSEKUSI SSH KE ROUTER/SERVER TARGET
def eksekusi_ssh(host, port, user, password, perintah, timeout=10, gunakan_agent=False):
    ssh_client = paramiko.SSHClient()
    
    # Bypass verifikasi SSH key agar koneksi lab lancar tanpa konfirmasi manual
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    try:
        # Melakukan jabat tangan (handshake) dan otentikasi ke target
        ssh_client.connect(
            hostname=host, 
            port=port, 
            username=user, 
            password=password, 
            timeout=timeout, 
            allow_agent=gunakan_agent
        )
    except Exception as err_koneksi:
        raise RuntimeError(f"Gagal terhubung ke {host}: {err_koneksi}")

    try:
        # Mengirimkan perintah ke terminal remote dan menangkap data output-nya
        stdin, stdout, stderr = ssh_client.exec_command(perintah)
        hasil_sukses = stdout.read().decode('utf-8', errors='ignore')
        hasil_error = stderr.read().decode('utf-8', errors='ignore')
        return hasil_sukses, hasil_error
    finally:
        # Memastikan sesi SSH ditutup kembali setelah selesai digunakan
        ssh_client.close()

# ALUR 1: MENANGKAP PARAMETER INPUT DARI COMMAND LINE (CLI)
def ambil_argumen():
    parser = argparse.ArgumentParser(description='Modul 6 Pemrograman Jaringan - SSH Client')
    parser.add_argument('-H', '--host', default='192.168.56.2', help='IP Address Target')
    parser.add_argument('-P', '--port', type=int, default=PORT_DEFAULT, help='Port SSH (Default: 22)')
    parser.add_argument('-u', '--user', default='admin', help='Username Login')
    parser.add_argument('-p', '--password', default='admin', help='Password Login')
    parser.add_argument('-c', '--cmd', default=PERINTAH_DEFAULT, help='Perintah yang akan dieksekusi')
    parser.add_argument('--timeout', type=int, default=10, help='Batasan waktu koneksi (detik)')
    parser.add_argument('--no-agent', dest='agent', action='store_false', help='Matikan fitur agent forwarding')
    return parser.parse_args()

# ALUR 2: FUNGSI UTAMA KONTROL PROGRAM
def main():
    args = ambil_argumen() 
    print(f'==================================================')
    print(f' Menghubungkan ke {args.host}:{args.port} via Paramiko...')
    print(f'==================================================')
    
    # FITUR SIMULASI: Jika menembak localhost, tampilkan mock data (tidak perlu VM aktif)
    if args.host == '127.0.0.1' or args.host == 'localhost':
        print('\n[+] HASIL EKSEKUSI (SIMULASI LOCALHOST WINDOWS):')
        print('--------------------------------------------------')
        print('Nama Perangkat : LAPTOP-WINDOWS-USER')
        print('Status Koneksi : Terhubung via SSH (Paramiko Mock)')
        print('Sistem Operasi : Windows 10/11 x64')
        print('Respon Perintah: Berhasil mengeksekusi "' + args.cmd + '"')
        print('--------------------------------------------------')
        return

    # KONEKSI ASLI: Berjalan jika targetnya adalah IP VM MikroTik luar
    try:
        out, err = eksekusi_ssh(args.host, args.port, args.user, args.password, args.cmd, timeout=args.timeout, gunakan_agent=args.agent)
        # Memanggil fungsi eksekusi_ssh untuk me-remote target kemudian menampung hasilnya ke variabel 'out' dan 'err'
        if out:
            print('--- OUTPUT ---')
            print(out)
        # Menampilkan output error jika perintah salah atau gagal di sisi remote
        if err:
            print('--- ERROR ---')
            print(err, file=sys.stderr)
    except Exception as e:
        print('Error:', e)

if __name__ == '__main__':
    main()