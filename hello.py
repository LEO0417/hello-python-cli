#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
第一个Python程序：hello.py
这个程序演示了Python的基础概念和CLI环境信息

学习目标：
1. 理解Python程序的基本结构
2. 学会获取系统环境信息
3. 掌握print函数的使用
4. 理解命令行参数的概念

运行方式：
python hello.py

作者：Python CLI学习项目
日期：2024
"""

# 导入系统相关的模块
import sys  # sys模块：提供访问Python解释器的变量和函数
import os   # os模块：提供与操作系统交互的功能

# 程序开始执行
print("=" * 50)
print("欢迎使用Python CLI学习项目!")
print("=" * 50)

# 显示Python解释器信息
# sys.executable 返回当前Python解释器的完整路径
print("Python解释器路径:", sys.executable)

# 显示当前工作目录
# os.getcwd() 返回当前工作目录的路径（CWD = Current Working Directory）
print("当前工作目录:", os.getcwd())

# 显示命令行参数
# sys.argv 是一个列表，包含了运行脚本时传递的所有参数
# sys.argv[0] 总是脚本的名称
print("命令行参数:", sys.argv)

# 显示传递的参数数量
print("参数数量:", len(sys.argv))

# 经典的第一个程序输出
print("\n🎉 Hello, Python CLI World! 🎉")

# 程序结束提示
print("\n" + "=" * 50)
print("程序执行完成！你已经成功运行了第一个Python程序！")
print("下一步：尝试用不同的参数运行这个程序")
print("例如：python hello.py arg1 arg2")
print("=" * 50)