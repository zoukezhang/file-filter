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

# 检查pip是否安装
if ! command -v pip3 &> /dev/null
then
    echo "错误: 未找到pip3。请先安装pip3。"
    read -p "按Enter键退出..."
    exit 1
fi

# 安装py2app
echo "正在安装py2app..."
pip3 install py2app

# 清理之前的构建文件和临时文件
  echo "正在清理之前的构建文件和临时文件..."
  rm -rf build dist dmg_temp *.dmg
  rm -rf ~/Library/Caches/py2app
  rm -rf /tmp/py2app-*
  rm -rf /var/folders/*/*/*/py2app-*
  echo "等待2秒，确保文件系统完成删除操作..."
  sleep 2

# 构建应用程序
echo "正在构建应用程序..."
python3 setup.py py2app

# 检查构建是否成功
if [ ! -d "dist/文件筛选器.app" ]
then
    echo "错误: 应用程序构建失败。"
    read -p "按Enter键退出..."
    exit 1
fi

# 创建临时目录用于制作DMG
echo "正在创建DMG安装文件..."
DMG_TEMP="dmg_temp"
rm -rf "$DMG_TEMP"
mkdir -p "$DMG_TEMP"

# 复制应用到临时目录
cp -R "dist/文件筛选器.app" "$DMG_TEMP/"

# 创建 Applications 链接
ln -s /Applications "$DMG_TEMP/Applications"

# 创建DMG文件
DMG_NAME="文件筛选器_v1.0.dmg"
rm -f "$DMG_NAME"

hdiutil create -srcfolder "$DMG_TEMP" -volname "文件筛选器" -format UDZO -size 500m "$DMG_NAME"

# 清理临时文件
rm -rf "$DMG_TEMP"

# 检查DMG是否创建成功
if [ -f "$DMG_NAME" ]
then
    echo "成功创建DMG安装文件: $DMG_NAME"
    echo "打包完成！"
else
    echo "错误: DMG安装文件创建失败。"
    read -p "按Enter键退出..."
    exit 1
fi