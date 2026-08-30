import os
import time

# 获取当前路径的所有目录部分（从深到浅，不含根）
cwd = os.getcwd()
parts = []
while True:
    head, tail = os.path.split(cwd)
    if tail == '':
        break
    parts.append(tail)          # 先加入深层目录
    cwd = head

# 查找锚点 functions/function
anchor_found = False
sub_folders = []                # 存储锚点以下的子目录（最终顺序从浅到深）
namespace = None

for folder in parts:            # parts 是从深到浅
    if not anchor_found:
        if folder in ('functions', 'function'):
            anchor_found = True
            continue
        else:
            # 锚点之前的目录都是子目录，插入到前面以保持从浅到深的顺序
            sub_folders.insert(0, folder)
    else:
        # 找到锚点后，遇到的第一个目录就是命名空间
        namespace = folder
        break

if not anchor_found:
    print("路径不满足要求！")
    time.sleep(5)
    raise ValueError('path error')

# 若命名空间不存在（如锚点在根目录），设为空字符串
if namespace is None:
    namespace = ''

# 生成函数前缀
prefix = f'{namespace}:' + '/'.join(sub_folders)
if sub_folders:
    prefix += '/'

module_name = namespace
if sub_folders:
    module_name = sub_folders[-1]   # 最深的子目录作为模块名

# 模板内容（默认 _this 占位）
this_fill = """_this:{
	
}"""

try:
    with open('.mot_memory/templates/.doc.mcfo', 'r', encoding='utf-8') as file:
        this_fill = file.read()
except:
    pass

# 写入 .doc.mcfo
with open('.doc.mcfo', 'w', encoding='utf-8') as file:
    content = f"""#{prefix}doc.mcfo

# {module_name}临时对象
{this_fill}"""
    file.write(content)