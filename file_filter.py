import os
import shutil
import argparse

def filter_and_copy_files(source_dir, target_dir, file_extensions):
    """
    筛选指定格式的文件并复制到目标目录，保留文件夹结构

    参数:
    source_dir (str): 源目录路径
    target_dir (str): 目标目录路径
    file_extensions (list): 要筛选的文件扩展名列表，例如 ['.jpg', '.png']
    """
    # 确保目标目录存在
    os.makedirs(target_dir, exist_ok=True)

    # 遍历源目录下的所有文件和子目录
    for root, dirs, files in os.walk(source_dir):
        # 获取相对于源目录的路径
        relative_path = os.path.relpath(root, source_dir)
        # 创建对应的目标子目录
        target_subdir = os.path.join(target_dir, relative_path)
        os.makedirs(target_subdir, exist_ok=True)

        # 筛选并复制文件
        for file in files:
            # 检查文件扩展名是否在筛选列表中
            if any(file.lower().endswith(ext.lower()) for ext in file_extensions):
                source_file = os.path.join(root, file)
                target_file = os.path.join(target_subdir, file)
                # 复制文件
                shutil.copy2(source_file, target_file)
                print(f'已复制: {source_file} -> {target_file}')

if __name__ == '__main__':
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='筛选指定格式的文件并复制，保留文件夹结构')
    parser.add_argument('-s', '--source', required=True, help='源目录路径')
    parser.add_argument('-t', '--target', required=True, help='目标目录路径')
    parser.add_argument('-e', '--extensions', nargs='+', required=True, help='要筛选的文件扩展名，例如 .jpg .png')

    args = parser.parse_args()

    # 调用函数执行筛选和复制
    filter_and_copy_files(args.source, args.target, args.extensions)
    print(f'筛选复制完成！所有 {args.extensions} 格式的文件已复制到 {args.target}')