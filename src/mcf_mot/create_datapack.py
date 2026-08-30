import os
import sys
import subprocess
import platform

def open_folder(path):
    """跨平台打开文件夹"""
    system = platform.system()
    try:
        if system == "Windows":
            os.startfile(path)  # Windows 原生支持
        elif system == "Darwin":  # macOS
            subprocess.Popen(["open", path])
        else:  # Linux 及其他 Unix-like
            subprocess.Popen(["xdg-open", path])
    except Exception as e:
        print(f"无法打开文件夹: {e}")

# 获取用户输入
name = input("输入数据包名称：")
if name == '#':
    sys.exit(0)
namespace = input("请输入命名空间：")
if namespace == '#':
    sys.exit(0)

# 创建目录结构（使用 os.path.join 确保跨平台）
base_dir = name
data_dir = os.path.join(base_dir, "data", namespace, "function")
os.makedirs(data_dir, exist_ok=True)

# 写入 pack.mcmeta
mcmeta_path = os.path.join(base_dir, "pack.mcmeta")
with open(mcmeta_path, 'w', encoding='utf-8') as f:
    f.write('''
{
    "pack":{
        "description": "version- by-",
        "pack_format": 71,
        "supported_formats": [71, 107],
        "min_format": 71,
        "max_format": [107, 1]
    }
}''')

# 打开函数文件夹
open_folder(data_dir)