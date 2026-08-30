import os
import sys
import shutil

# 获取脚本所在目录（绝对路径）
script_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
# 源文件：与脚本同目录下的 .mot.py
source = os.path.join(script_dir, '.mot.py')
# 目标文件：当前工作目录下的 .mot.py
destination = os.path.join(os.getcwd(), '.mot.py')

# 复制文件
shutil.copy(source, destination)