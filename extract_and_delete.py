import os
import subprocess
import shutil

# WinRAR 路径
WINRAR_PATH = r'C:\Program Files\WinRAR\WinRAR.exe'

# 支持的压缩文件扩展名
ARCHIVE_EXTS = ['.rar', '.zip', '.7z']

def is_archive(filename):
    ext = os.path.splitext(filename)[1].lower()
    return ext in ARCHIVE_EXTS

def extract_with_winrar(archive_path, dest_dir):
    # WinRAR 命令行解压
    cmd = [
        WINRAR_PATH, 'x', '-ibck', '-o+', archive_path, dest_dir
    ]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=False)
    return result.returncode == 0

def extract_with_shutil(archive_path, dest_dir):
    ext = os.path.splitext(archive_path)[1].lower()
    try:
        if ext == '.zip':
            shutil.unpack_archive(archive_path, dest_dir, 'zip')
            return True
        elif ext == '.rar' or ext == '.7z':
            return extract_with_winrar(archive_path, dest_dir)
    except Exception as e:
        print(f"[ERROR] 解压失败: {archive_path} - {e}")
    return False

def extract_all_archives(root_dir):
    for dirpath, _, filenames in os.walk(root_dir):
        for filename in filenames:
            if is_archive(filename):
                archive_path = os.path.join(dirpath, filename)
                print(f"[INFO] 解压: {archive_path}")
                success = extract_with_shutil(archive_path, dirpath)
                if success:
                    try:
                        os.remove(archive_path)
                        print(f"[INFO] 已删除: {archive_path}")
                    except Exception as e:
                        print(f"[ERROR] 删除失败: {archive_path} - {e}")
                else:
                    print(f"[ERROR] 解压失败: {archive_path}")

if __name__ == '__main__':
    root = os.path.dirname(os.path.abspath(__file__))
    extract_all_archives(root)
