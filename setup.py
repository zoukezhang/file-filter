from setuptools import setup
import os

APP = ['file_filter_gui.py']
DATA_FILES = [
    ('', ['file_filter.py', 'README.md'])
]
OPTIONS = {
    'argv_emulation': False,
    'plist': {
        'CFBundleName': '文件筛选器',
        'CFBundleDisplayName': '文件筛选器',
        'CFBundleGetInfoString': '筛选指定格式的文件并保留文件夹结构复制',
        'CFBundleIdentifier': 'com.example.filefilter',
        'CFBundleVersion': '1.0',
        'CFBundleShortVersionString': '1.0',
        'NSHumanReadableCopyright': 'Copyright © 2023, All Rights Reserved',
        'LSUIElement': False,
        'CODE_SIGNING_REQUIRED': 'NO'
    },
    'packages': ['tkinter'],
    'includes': ['tkinter'],
    'excludes': ['Carbon']
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)