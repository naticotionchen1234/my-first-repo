# my-first-repo

我的第一个 GitHub 代码仓库，用来存放练习代码、小脚本和学习笔记。

- 个人主页：https://naticotionchen1234.github.io
- GitHub 主页：https://github.com/naticotionchen1234

## 目录结构

```text
my-first-repo/
├── src/
│   └── hello.py        # Python 入门示例脚本
├── tests/
│   └── test_hello.py   # 对应的单元测试
├── .gitignore          # 忽略临时文件与依赖目录
├── LICENSE             # MIT 开源协议
└── README.md           # 仓库说明文档
```

## 快速运行

在仓库根目录执行：

```bash
# 运行示例脚本
python3 src/hello.py

# 运行单元测试
python3 -m unittest discover -s tests -v
```

## 常用 Git 命令速查

```bash
# 1. 克隆到本地电脑
git clone https://github.com/naticotionchen1234/my-first-repo.git

# 2. 查看修改状态
git status

# 3. 暂存并提交改动
git add .
git commit -m "你的提交说明"

# 4. 推送到 GitHub
git push origin main
```
