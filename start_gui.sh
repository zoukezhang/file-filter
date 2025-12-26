#!/bin/bash

# 确保脚本在正确的目录运行
cd "$(dirname "$0")"

# 检查Python是否安装
if ! command -v python3 &> /dev/null
then
    echo "错误: 未找到Python3。请先安装Python3。"
    read -p "按Enter键退出..."
    exit 1
fi

# 运行图形界面程序
python3 file_filter_gui.py

# 如果程序意外退出，显示错误信息
if [ $? -ne 0 ]
then
    echo "程序运行出错。"
    read -p "按Enter键退出..."
    exit 1
fi