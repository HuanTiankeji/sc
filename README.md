# sc

一个轻量、零依赖的文本统计分析工具集合（Python 3，纯标准库）。

## 功能

- 统计文本文件的行数、词数、字符数（类似 `wc`，但输出更详细）
- 统计中英文字符占比、空白行数量、最长行长度
- 支持批量扫描目录下的文本文件并汇总结果
- 支持从标准输入读取内容，方便配合管道使用
- 输出可选 JSON 格式，方便其他脚本调用

## 安装

无需安装额外依赖，直接克隆仓库即可运行：

```bash
git clone https://github.com/HuanTiankeji/sc.git
cd sc
python src/sc.py --help
```

要求 Python 3.10 及以上版本。

## 使用

统计单个文件：

```bash
python src/sc.py README.md
```

统计目录下所有文本文件：

```bash
python src/sc.py ./src
```

以 JSON 输出结果：

```bash
python src/sc.py README.md --json
```

与 `cat` 搭配，从标准输入读取：

```bash
cat README.md | python src/sc.py -
```

## 输出示例

```text
文件: README.md
行数:     128
非空行:    96
词数:      412
字符数:   2861
最长行:    84
```

## 目录结构

```text
sc/
├── README.md       项目说明
├── src/
│   └── sc.py       统计脚本主程序
└── docs/
    └── NOTES.md    设计笔记与待办
```

## 开发约定

- 只使用 Python 标准库，避免引入第三方依赖
- 函数保持单一职责，便于单元测试
- 新增命令参数时同步更新本 README 的「使用」一节

## 路线图

- [ ] 支持按扩展名过滤文件
- [ ] 支持忽略 `.gitignore` 中的路径
- [ ] 增加 `--top` 选项，输出出现频率最高的词
- [ ] 增加单元测试（unittest）

## 许可

个人学习与实验用途。