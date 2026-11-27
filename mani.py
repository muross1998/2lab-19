import os
import sys
import shutil
import zipfile
import tarfile

# 1. Отримання імені текстового файлу з аргументів командного рядка (sys.argv)
# Якщо аргумент не передано при запуску (наприклад, з IDE), використовується 'dir_list.txt'
if len(sys.argv) > 1:
    txt_filename = sys.argv[1]
else:
    txt_filename = "dir_list.txt"

cwd = os.getcwd()  # поточний робочий каталог
zip_filename = "archive_txt.zip"
tar_filename = "archive_dir.tar"
target_dir = "backup_copy"

# 2. Запис списку елементів поточного та вкладених каталогів у текстовий файл (os.walk)
with open(txt_filename, "w", encoding="utf-8") as f:
    for root, dirs, files in os.walk(cwd):
        f.write(f"Каталог: {root}\n")
        for d in dirs:
            f.write(f"  [DIR]  {d}\n")
        for file in files:
            f.write(f"  [FILE] {file}\n")
        f.write("\n")

print(f"Список елементів збережено у файл: {txt_filename}")

# 3. Створення zip-архіву із текстовим файлом
with zipfile.ZipFile(zip_filename, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
    zf.write(txt_filename)

# 4. Створення tar-архіву із поточним каталогом (виключаючи самі архіви та цільову папку)
with tarfile.open(tar_filename, mode="w") as tf:
    for root, dirs, files in os.walk(cwd):
        # Виключаємо папку призначення з обходу
        if target_dir in dirs:
            dirs.remove(target_dir)
        for file in files:
            if file in (zip_filename, tar_filename):
                continue
            full_path = os.path.join(root, file)
            rel_path = os.path.relpath(full_path, cwd)
            tf.add(full_path, arcname=rel_path)

# 5. Визначення розміру створених архівів у байтах (os.path.getsize)
zip_size = os.path.getsize(zip_filename)
tar_size = os.path.getsize(tar_filename)

print(f"Розмір ZIP-архіву ({zip_filename}): {zip_size} байт")
print(f"Розмір TAR-архіву ({tar_filename}): {tar_size} байт")

# 6. Створення нового каталогу та копіювання в нього текстового файлу й обох архівів
if not os.path.exists(target_dir):
    os.mkdir(target_dir)

for filename in (txt_filename, zip_filename, tar_filename):
    shutil.copyfile(filename, os.path.join(target_dir, filename))

print(f"Файли успішно скопійовано до каталогу: {os.path.abspath(target_dir)}")
