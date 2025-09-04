import os
import shutil

def organize_files_by_extension(folder_path):
    try:
        for file_name in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file_name)

            if os.path.isfile(file_path):
                file_ext = os.path.splitext(file_name)[1][1:].upper()

                if not file_ext:
                    folder_name = "NO_EXTENSION"
                else:
                    folder_name = f"{file_ext}_FILES"

                target_folder = os.path.join(folder_path, folder_name)
                os.makedirs(target_folder, exist_ok=True)

                shutil.move(file_path, os.path.join(target_folder, file_name))

        print("✅ File berhasil dikelompokkan berdasarkan ekstensi (UPPERCASE).")
    except Exception as e:
        print(f"❌ Terjadi kesalahan: {e}")

if __name__ == "__main__":
    folder = input("Masukkan path folder yang ingin dikelompokkan: ").strip()

    if os.path.isdir(folder):
        organize_files_by_extension(folder)
    else:
        print("❌ Path folder tidak valid.")
