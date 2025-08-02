# zsh Shell技能练习作业

## 作业说明

本作业旨在巩固第一章学习的zsh Shell基础知识和实践技能。每个练习都是课堂演示内容的变体，帮助你在不同场景下应用所学的Shell技能。

## 作业要求

- 独立完成所有Shell操作练习
- 记录每个Shell命令和遇到的问题
- 验证每个练习的预期结果
- 可以参考教程内容，但要理解每个Shell命令的含义

---

## 练习1：Shell基础操作和目录管理

### 任务描述
使用zsh Shell创建一个完整的开发学习目录结构，练习基本的Shell导航和文件管理命令。

### 具体要求
1. 创建名为 `my_shell_journey` 的主目录
2. 在主目录下创建以下子目录：
   - `week1` - Shell基础练习
   - `week2` - Shell高级练习
   - `scripts` - Shell脚本文件
   - `notes` - 学习笔记
   - `config` - 配置文件备份
3. 在每个子目录中创建相应的说明文件
4. 使用各种Shell命令验证目录结构

### Shell命令练习
```zsh
# 创建主目录并进入
mkdir my_shell_journey
cd my_shell_journey

# 批量创建子目录
mkdir week1 week2 scripts notes config

# 在每个目录创建说明文件
touch week1/README.md week2/README.md scripts/README.md notes/README.md config/README.md

# 验证目录结构
ls -la
tree  # 如果安装了tree命令
```

### 预期结果
```
my_shell_journey/
├── week1/
│   └── README.md
├── week2/
│   └── README.md
├── scripts/
│   └── README.md
├── notes/
│   └── README.md
└── config/
    └── README.md
```

### Shell技能检查
- [ ] 能熟练使用mkdir创建目录
- [ ] 能使用cd进行目录导航
- [ ] 能使用touch批量创建文件
- [ ] 能使用ls查看目录内容
- [ ] 理解相对路径和绝对路径的区别

---

## 练习2：Shell文本编辑和文件内容管理

### 任务描述
使用Shell命令和文本编辑器创建和管理文件内容，练习Shell中的文本处理技能。

### 具体要求
1. 在 `week1` 目录中创建 `shell_commands.md` 文件
2. 使用多种方法向文件中添加内容：
   - 使用 `echo` 命令写入内容
   - 使用 `nano` 或 `vim` 编辑器
   - 使用 `cat` 命令查看内容
3. 创建一个简单的Python脚本用于Shell练习

### Shell命令练习
```zsh
# 进入练习目录
cd my_shell_journey/week1

# 创建并写入内容到markdown文件
echo "# 我学会的Shell命令" > shell_commands.md
echo "" >> shell_commands.md
echo "## 基础导航命令" >> shell_commands.md
echo "- pwd: 显示当前目录" >> shell_commands.md
echo "- ls: 列出文件和目录" >> shell_commands.md
echo "- cd: 切换目录" >> shell_commands.md

# 查看文件内容
cat shell_commands.md

# 创建一个简单的Python脚本
echo 'print("Hello from Shell!")' > hello_shell.py
echo 'print("当前工作目录：", end="")' >> hello_shell.py
echo 'import os; print(os.getcwd())' >> hello_shell.py

# 运行Python脚本
python hello_shell.py
```

### 预期结果
- `shell_commands.md` 文件包含格式化的Shell命令列表
- `hello_shell.py` 脚本能成功运行并显示当前目录

### Shell技能检查
- [ ] 能使用echo命令写入文件内容
- [ ] 理解 > 和 >> 重定向操作符的区别
- [ ] 能使用cat命令查看文件内容
- [ ] 能用Shell执行Python脚本
- [ ] 理解Shell如何与其他程序交互

---

## 练习3：Shell脚本编写和自动化

### 任务描述
创建你的第一个Shell脚本，练习Shell脚本编写和执行权限管理。

### 具体要求
1. 在 `scripts` 目录中创建 `daily_backup.sh` 脚本
2. 实现以下自动化功能：
   - 创建备份目录（按日期命名）
   - 复制重要文件到备份目录
   - 显示备份完成信息
3. 给脚本添加执行权限并运行

### Shell脚本练习
```zsh
# 进入脚本目录
cd my_shell_journey/scripts

# 创建Shell脚本文件
cat > daily_backup.sh << 'EOF'
#!/bin/zsh

# 日常备份脚本
echo "开始执行日常备份..."

# 创建以当前日期命名的备份目录
backup_dir="backup_$(date +%Y%m%d)"
mkdir -p "$backup_dir"

# 复制重要文件
cp ../week1/*.md "$backup_dir/"
cp ../week1/*.py "$backup_dir/" 2>/dev/null || echo "没有Python文件需要备份"

# 显示备份信息
echo "备份完成！"
echo "备份目录: $backup_dir"
echo "备份文件列表:"
ls -la "$backup_dir"
EOF

# 给脚本添加执行权限
chmod +x daily_backup.sh

# 运行脚本
./daily_backup.sh
```

### 高级Shell技巧练习
```zsh
# 使用变量
my_name="Shell学习者"
echo "Hello, $my_name"

# 使用命令替换
current_date=$(date)
echo "今天是: $current_date"

# 使用条件判断
if [ -f "daily_backup.sh" ]; then
    echo "备份脚本存在"
else
    echo "备份脚本不存在"
fi
```

### Shell技能检查
- [ ] 能创建并编辑Shell脚本文件
- [ ] 理解Shell脚本的shebang行 (#!/bin/zsh)
- [ ] 能使用chmod命令设置文件权限
- [ ] 能执行Shell脚本
- [ ] 理解Shell变量和命令替换
- [ ] 能使用基本的Shell条件判断

---

## 练习4：环境变量和PATH配置

### 任务描述
学习Shell环境变量的配置和管理，练习PATH环境变量的修改，为高效的开发环境做准备。

### 具体要求
1. 探索当前的Shell环境变量
2. 创建自定义环境变量
3. 修改PATH环境变量
4. 创建简单的Shell配置备份

### 环境变量练习
```zsh
# 查看所有环境变量
env

# 查看特定环境变量
echo $HOME
echo $PATH
echo $SHELL

# 创建自定义环境变量
export MY_LEARNING_PATH="$HOME/my_shell_journey"
echo $MY_LEARNING_PATH

# 查看PATH环境变量的组成
echo $PATH | tr ':' '\n'

# 临时添加目录到PATH
export PATH="$HOME/my_shell_journey/scripts:$PATH"

# 验证PATH修改
which daily_backup.sh  # 如果脚本在PATH中，应该能找到
```

### zsh配置文件练习
```zsh
# 进入配置目录
cd my_shell_journey/config

# 备份当前的zsh配置
if [ -f ~/.zshrc ]; then
    cp ~/.zshrc zshrc_backup_$(date +%Y%m%d).txt
    echo "已备份 .zshrc 配置文件"
else
    echo "没有找到 .zshrc 文件"
fi

# 查看zsh配置文件内容
if [ -f ~/.zshrc ]; then
    echo "=== 当前 .zshrc 配置 ==="
    head -20 ~/.zshrc
fi

# 创建临时的环境变量设置脚本
cat > my_env_setup.sh << 'EOF'
#!/bin/zsh

# 我的Shell环境配置
export MY_LEARNING_PATH="$HOME/my_shell_journey"
export MY_SCRIPTS_PATH="$MY_LEARNING_PATH/scripts"

# 添加脚本目录到PATH
export PATH="$MY_SCRIPTS_PATH:$PATH"

echo "Shell学习环境配置完成！"
echo "学习路径: $MY_LEARNING_PATH"
echo "脚本路径: $MY_SCRIPTS_PATH"
EOF

chmod +x my_env_setup.sh

# 运行环境配置脚本
source my_env_setup.sh
```

### Shell技能检查
- [ ] 理解环境变量的概念和作用
- [ ] 能查看和设置环境变量
- [ ] 理解PATH环境变量的结构
- [ ] 能临时修改PATH环境变量
- [ ] 了解.zshrc配置文件的作用
- [ ] 能创建和运行环境配置脚本

---

## 练习5：zsh定制和高级功能

### 任务描述
探索zsh的高级功能，学习Shell定制技巧，为日后的开发工作建立高效的Shell环境。

### 具体要求
1. 探索zsh的自动补全功能
2. 学习历史命令搜索技巧
3. 创建实用的Shell别名
4. 体验zsh的高级特性

### zsh高级功能练习
```zsh
# 进入notes目录记录学习
cd my_shell_journey/notes

# 1. 探索Tab补全功能
echo "练习Tab补全："
echo "输入 'ls ' 然后按Tab键查看文件补全"
echo "输入 'cd ' 然后按Tab键查看目录补全"

# 2. 历史命令搜索
echo "历史命令功能："
echo "按 Ctrl+R 搜索历史命令"
echo "使用 !! 重复上一个命令"
echo "使用 !ls 重复最近的ls命令"

# 3. 创建实用的别名
echo "创建Shell别名..."
alias ll='ls -la'
alias la='ls -A'
alias l='ls -CF'
alias ..='cd ..'
alias ...='cd ../..'

# 测试别名
ll

# 4. 创建别名配置文件
cat > shell_aliases.sh << 'EOF'
#!/bin/zsh

# 我的Shell别名配置
alias ll='ls -la'
alias la='ls -A' 
alias l='ls -CF'
alias ..='cd ..'
alias ...='cd ../..'
alias grep='grep --color=auto'
alias h='history'
alias c='clear'

# 开发相关别名
alias py='python'
alias py3='python3'
alias pip3='python3 -m pip'

echo "Shell别名配置加载完成！"
EOF

chmod +x shell_aliases.sh
source shell_aliases.sh

# 5. 探索zsh的智能功能
echo "zsh智能功能演示："
echo "输入错误命令时zsh会提供建议"
echo "支持路径自动展开"
echo "支持通配符匹配"

# 创建学习总结
cat > zsh_learning_summary.md << 'EOF'
# zsh Shell学习总结

## 掌握的基础命令
- pwd: 显示当前目录
- ls: 列出文件和目录
- cd: 切换目录
- mkdir: 创建目录
- touch: 创建文件
- rm: 删除文件
- cp: 复制文件
- mv: 移动文件

## zsh特色功能
- Tab补全: 智能补全命令、参数、文件名
- Ctrl+R: 搜索历史命令
- !!: 重复上一个命令
- 别名: 简化常用命令

## 学到的Shell脚本技巧
- 使用变量存储值
- 命令替换 $(command)
- 重定向操作 > 和 >>
- 条件判断 if [ condition ]

## 环境配置
- 理解环境变量的作用
- 学会修改PATH变量
- 了解.zshrc配置文件

## 下一步学习计划
- 学习更多Shell脚本编程
- 探索oh-my-zsh插件
- 学习vim/nano编辑器
- 深入学习Git命令
EOF

echo "学习总结已创建: zsh_learning_summary.md"
```

### Shell技能检查
- [ ] 熟练使用Tab补全功能
- [ ] 能使用Ctrl+R搜索历史命令
- [ ] 理解和创建Shell别名
- [ ] 能创建和管理Shell配置文件
- [ ] 了解zsh相比bash的优势
- [ ] 能编写学习总结和笔记

---

## 作业提交

### 提交内容
完成所有练习后，你的目录结构应该如下：
```
my_shell_journey/
├── week1/
│   ├── README.md
│   ├── shell_commands.md
│   └── hello_shell.py
├── week2/
│   └── README.md
├── scripts/
│   ├── README.md
│   ├── daily_backup.sh
│   └── backup_YYYYMMDD/
├── notes/
│   ├── README.md
│   ├── shell_aliases.sh
│   └── zsh_learning_summary.md
└── config/
    ├── README.md
    ├── zshrc_backup_YYYYMMDD.txt
    └── my_env_setup.sh
```

### Shell技能自我评估
完成作业后，请诚实回答以下问题：
1. 你能独立完成所有Shell基础操作吗？
2. 你理解每个Shell命令的作用和参数吗？
3. 你能编写简单的Shell脚本自动化任务吗？
4. 你能解释手动Shell操作与AI工具的区别吗？
5. 你对继续深入学习Shell有信心吗？

### 学习建议
- 如果某个Shell练习有困难，回顾相应的教程章节
- 尝试修改Shell脚本，观察不同的执行结果
- 思考如何用Shell自动化日常任务
- 多使用Tab补全和历史命令功能
- 准备好探索更高级的Shell功能

### 继续学习的方向
- 学习oh-my-zsh插件系统
- 探索更多Shell脚本编程技巧
- 学习Git的Shell命令
- 了解Homebrew包管理器的使用
- 学习vim或其他终端编辑器