import os
import json
import struct
import argparse
import sys

def extract_asar(asar_path, dest_dir):
    if not os.path.exists(asar_path):
        print(f"[!] File tidak ditemukan: {asar_path}")
        return

    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)

    print(f"[*] Memulai ekstraksi: {asar_path}")

    with open(asar_path, 'rb') as f:
        f.read(12) 
        json_size = struct.unpack('<I', f.read(4))[0] 
        header_json = f.read(json_size).decode('utf-8')
        header = json.loads(header_json)
        
        base_offset = f.tell()
        remainder = base_offset % 4
        if remainder > 0:
            base_offset += (4 - remainder)
        
        def process_files(files, current_path):
            for name, info in files.items():
                path = os.path.join(current_path, name)
                if 'files' in info:
                    if not os.path.exists(path):
                        try: os.makedirs(path)
                        except FileExistsError: pass
                    process_files(info['files'], path)
                else:
                    if 'offset' not in info: continue
                    offset = int(info['offset'])
                    size = int(info['size'])
                    
                    f.seek(base_offset + offset)
                    data = f.read(size)
                    with open(path, 'wb') as out:
                        out.write(data)
                    print(f"  [+] {name}")

        process_files(header['files'], dest_dir)
    print("\n[V] Ekstraksi Selesai!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Electron ASAR Extractor CLI Tool")
    parser.add_argument("-i", "--input", help="Lokasi file .asar (Contoh: app.asar)")
    parser.add_argument("-o", "--output", help="Folder tujuan ekstraksi", default="unpacked_app")

    args = parser.parse_args()

    input_asar = args.input
    output_dir = args.output

    if not input_asar:
        input_asar = input("Masukkan path file .asar (atau drag & drop di sini): ").strip('"')
        output_dir = input("Masukkan folder tujuan (default: unpacked_app): ").strip('"') or "unpacked_app"

    extract_asar(input_asar, output_dir)
