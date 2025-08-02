# Hello Python CLI - Python命令行学习项目

## 项目简介

这是一个专门为Python初学者设计的CLI（命令行界面）学习项目。通过实践"在CLI环境中学Python"的理念，帮助初学者：

- 掌握CLI基础操作，消除对"黑屏"的恐惧
- 理解CLI在现代AI工具中的核心地位  
- 学会用Python实践CLI技能
- 建立完整的开发工作流程意识

## 为什么要先学CLI？

### 现代AI工具都基于CLI
- **GitHub Copilot CLI**：终端中的AI代码助手
- **Claude Code**、**Gemini CLI**：命令行AI工具
- **AI IDE**：AI配对编程工具，需要频繁调用和查看终端

不会CLI，就无法使用这些前沿的AI编程工具。

### AI经常生成CLI命令
当你问AI"如何安装Python包"时，它会说：
```bash
pip install pandas
python script.py
```
不懂CLI，就无法执行AI的建议。

## 项目结构

```
hello-python-cli/
├── README.md              # 项目说明文档
├── hello.py               # 第一个Python程序（带详细注释）
├── chapter1-cli-python-basics.md  # CLI+Python基础教程
├── homework.md            # 课后练习作业
├── why python.md          # 为什么选择Python
├── ai-demo-plans.md       # AI工具演示计划
├── requirements.txt       # Python依赖管理
├── .gitignore            # Git忽略文件配置
└── examples/             # 示例代码目录
    ├── section4/         # 第4小节示例
    ├── section5/         # 第5小节示例
    ├── section6/         # 第6小节示例
    └── section7/         # 第7小节示例
```

## 快速开始

### 1. 克隆项目
```bash
git clone <repository-url>
cd hello-python-cli
```

### 2. 运行第一个Python程序
```bash
python hello.py
```

你将看到：
- 当前使用的Python解释器路径
- 当前工作目录
- 启动参数
- "hello world"问候语

### 3. 开始学习
阅读 `chapter1-cli-python-basics.md` 开始系统性学习CLI基础和Python编程。

## 学习路径

### 阶段1：CLI基础（小节1-3）
1. **认识终端** - 消除恐惧，理解CLI的重要性
2. **文件导航** - pwd、ls、cd命令掌握
3. **文件操作** - mkdir、touch、rm命令掌握

### 阶段2：Python实践CLI（小节4-6）  
4. **创建Python文件** - 练习文件操作
5. **编写Python代码** - 练习文件编辑
6. **运行Python脚本** - 练习程序执行

### 阶段3：综合应用（小节7）
7. **完整项目流程** - 验证CLI技能

## 学习方法：先手动，后AI

每个小节都遵循：
1. **手动操作** - 理解原理
2. **AI演示** - 体验效率  
3. **对比思考** - 了解AI做了哪些事情

## 环境要求

- Python 3.6+
- 支持CLI的操作系统（Windows/macOS/Linux）
- 文本编辑器（推荐VS Code、nano等）

## 贡献指南

欢迎提交Issue和Pull Request来改进这个学习项目！

## 许可证

MIT License

---

**记住**：CLI + Python 的整合学习虽然一开始可能感觉有挑战，但这正是成为"AI驾驭者"的必经之路。每一个命令、每一行代码，都在为你未来高效使用AI工具打下坚实的基础。

准备好开始这段"从命令行小白到AI驾驭者"的精彩旅程了吗？