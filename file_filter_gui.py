import os
import sys
import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import threading
from file_filter import filter_and_copy_files

class FileFilterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("文件筛选器")
        self.root.geometry("600x400")
        self.root.resizable(True, True)

        # 设置中文字体
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("SimHei", 10))
        self.style.configure("TButton", font=("SimHei", 10))
        self.style.configure("TEntry", font=("SimHei", 10))

        # 创建主框架
        self.main_frame = ttk.Frame(root, padding="20 20 20 20")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # 源目录选择
        ttk.Label(self.main_frame, text="源目录:", anchor="w").pack(fill=tk.X, pady=(0, 5))
        self.source_frame = ttk.Frame(self.main_frame)
        self.source_frame.pack(fill=tk.X, pady=(0, 10))

        self.source_path = tk.StringVar()
        ttk.Entry(self.source_frame, textvariable=self.source_path).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        ttk.Button(self.source_frame, text="浏览...", command=self.browse_source).pack(side=tk.RIGHT)

        # 目标目录选择
        ttk.Label(self.main_frame, text="目标目录:", anchor="w").pack(fill=tk.X, pady=(0, 5))
        self.target_frame = ttk.Frame(self.main_frame)
        self.target_frame.pack(fill=tk.X, pady=(0, 10))

        self.target_path = tk.StringVar()
        ttk.Entry(self.target_frame, textvariable=self.target_path).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        ttk.Button(self.target_frame, text="浏览...", command=self.browse_target).pack(side=tk.RIGHT)

        # 文件扩展名输入
        ttk.Label(self.main_frame, text="文件扩展名 (用逗号分隔，如 .jpg,.png):", anchor="w").pack(fill=tk.X, pady=(0, 5))
        self.extensions = tk.StringVar(value=".jpg")
        ttk.Entry(self.main_frame, textvariable=self.extensions).pack(fill=tk.X, pady=(0, 10))

        # 常用格式按钮组
        self.format_frame = ttk.Frame(self.main_frame)
        self.format_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Button(self.format_frame, text="图片", command=lambda: self.set_extensions(".jpg,.jpeg,.png,.gif,.bmp")).pack(side=tk.LEFT, padx=5)
        ttk.Button(self.format_frame, text="文档", command=lambda: self.set_extensions(".doc,.docx,.pdf,.txt,.xls,.xlsx")).pack(side=tk.LEFT, padx=5)
        ttk.Button(self.format_frame, text="视频", command=lambda: self.set_extensions(".mp4,.avi,.mov,.mkv")).pack(side=tk.LEFT, padx=5)
        ttk.Button(self.format_frame, text="音频", command=lambda: self.set_extensions(".mp3,.wav,.flac,.aac")).pack(side=tk.LEFT, padx=5)

        # 进度条
        self.progress = ttk.Progressbar(self.main_frame, orient="horizontal", length=100, mode="indeterminate")
        self.progress.pack(fill=tk.X, pady=(10, 10))

        # 状态框
        ttk.Label(self.main_frame, text="状态:", anchor="w").pack(fill=tk.X, pady=(0, 5))
        self.status_text = tk.Text(self.main_frame, height=5, wrap=tk.WORD)
        self.status_text.pack(fill=tk.BOTH, expand=True)
        scroll = ttk.Scrollbar(self.status_text, command=self.status_text.yview)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.status_text.config(yscrollcommand=scroll.set)

        # 按钮框
        self.button_frame = ttk.Frame(self.main_frame)
        self.button_frame.pack(fill=tk.X, pady=(10, 0))

        ttk.Button(self.button_frame, text="开始筛选", command=self.start_filter).pack(side=tk.LEFT, padx=5)
        ttk.Button(self.button_frame, text="退出", command=root.quit).pack(side=tk.RIGHT, padx=5)

    def browse_source(self):
        directory = filedialog.askdirectory(title="选择源目录")
        if directory:
            self.source_path.set(directory)

    def browse_target(self):
        directory = filedialog.askdirectory(title="选择目标目录")
        if directory:
            self.target_path.set(directory)

    def set_extensions(self, extensions):
        self.extensions.set(extensions)

    def update_status(self, message):
        """更新状态文本框"""
        self.status_text.insert(tk.END, message + "\n")
        self.status_text.see(tk.END)

    def run_filter(self):
        """在后台线程中运行筛选功能"""
        source = self.source_path.get().strip()
        target = self.target_path.get().strip()
        extensions_str = self.extensions.get().strip()

        # 验证输入
        if not source:
            messagebox.showerror("错误", "请选择源目录")
            self.progress.stop()
            return

        if not target:
            messagebox.showerror("错误", "请选择目标目录")
            self.progress.stop()
            return

        if not extensions_str:
            messagebox.showerror("错误", "请输入文件扩展名")
            self.progress.stop()
            return

        # 格式化扩展名列表
        extensions = [ext.strip() for ext in extensions_str.split(",")]
        # 确保每个扩展名都以.开头
        extensions = [ext if ext.startswith('.') else '.' + ext for ext in extensions]

        # 检查源目录是否存在
        if not os.path.isdir(source):
            messagebox.showerror("错误", f"源目录不存在: {source}")
            self.progress.stop()
            return

        # 确保目标目录存在或创建
        if not os.path.exists(target):
            try:
                os.makedirs(target)
            except Exception as e:
                messagebox.showerror("错误", f"无法创建目标目录: {str(e)}")
                self.progress.stop()
                return

        # 重定向print输出到状态框
        class StatusOutput:
            def __init__(self, gui):
                self.gui = gui

            def write(self, message):
                if message.strip():
                    self.gui.update_status(message.strip())

            def flush(self):
                pass

        old_stdout = sys.stdout
        sys.stdout = StatusOutput(self)

        try:
            # 运行筛选功能
            self.update_status(f"开始筛选...")
            self.update_status(f"源目录: {source}")
            self.update_status(f"目标目录: {target}")
            self.update_status(f"文件格式: {', '.join(extensions)}")

            filter_and_copy_files(source, target, extensions)

            self.update_status("筛选完成！")
            messagebox.showinfo("完成", "文件筛选复制已完成")
        except Exception as e:
            self.update_status(f"错误: {str(e)}")
            messagebox.showerror("错误", f"处理过程中出错: {str(e)}")
        finally:
            # 恢复标准输出
            sys.stdout = old_stdout
            self.progress.stop()

    def start_filter(self):
        """开始筛选过程"""
        # 检查是否正在运行
        if hasattr(self, 'filter_thread') and self.filter_thread.is_alive():
            messagebox.showinfo("提示", "筛选正在进行中，请稍候...")
            return

        # 启动后台线程
        self.filter_thread = threading.Thread(target=self.run_filter)
        self.filter_thread.daemon = True
        self.filter_thread.start()

        # 启动进度条
        self.progress.start()

if __name__ == '__main__':
    root = tk.Tk()
    app = FileFilterGUI(root)
    root.mainloop()