import os
import hashlib


md5_dict = {}

# 指定要扫描的目录
directory = r'E:\2026封版\0109月版\old'

for filename in os.listdir(directory):
    if os.path.isfile(os.path.join(directory, filename)):
        try:
            with open(os.path.join(directory, filename), 'rb') as file:
                md5 = hashlib.md5()
                chunk = True
                while chunk:
                    chunk = file.read(8192)
                    if not chunk:
                        break
                    md5.update(chunk)
                file_md5 = md5.hexdigest()
                md5_dict[filename] = file_md5
        except Exception as e:
            print(f"Error processing {os.path.join(directory, filename)}: {e}")


with open('md5.txt', 'w', encoding='utf-8') as f:
    for filename, md5 in md5_dict.items():
        f.write(f"{filename}: {md5}\n")

print("文件MD5值已保存到md5.txt.")