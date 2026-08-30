from pathlib import Path

def main():
    current_dir = Path.cwd()
    found = []

    for mcfi_path in current_dir.rglob('*.mcfi'):
        # 转为相对路径，去掉 .mcfi 扩展名，并用正斜杠表示
        rel = mcfi_path.relative_to(current_dir).with_suffix('').as_posix()
        found.append(rel)

    if not found:
        print("未找到任何.mcfi文件")
    else:
        print(', '.join(found))

    input()

main()