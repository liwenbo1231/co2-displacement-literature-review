# co2-displacement-literature-review
CO2驱替技术文献综述和论文管理系统
# CO2驱替文献综述

这是一个使用现代工具组织和管理学术论文的完整项目，包含 Manubot、LaTeX、JabRef 和 Git 版本控制的集成。

## 🏗️ 项目结构

```
co2-displacement-literature-review/
├── README.md                    # 项目说明
├── manubot.yml                  # Manubot 配置文件
├── paper/
│   ├── main.tex                # LaTeX 主文件
│   ├── sections/               # 论文章节
│   │   ├── 01-introduction.tex
│   │   ├── 02-literature-review.tex
│   │   ├── 03-technology.tex
│   │   └── 04-conclusion.tex
│   ├── figures/                # 图表文件夹
│   └── tables/                 # 表格文件夹
├── references/
│   ├── bibliography.bib        # BibTeX 文献库
│   └── references.md           # Markdown 格式文献列表
├── data/
│   ├── raw/                    # 原始数据
│   └── processed/              # 处理后的数据
├── scripts/
│   ├── data_analysis.py        # 数据分析脚本
│   └── export_for_chatgpt.py   # ChatGPT 导出脚本
├── output/                     # 生成的 PDF
├── .github/
│   └── workflows/
│       └── compile.yml         # GitHub Actions 自动编译
├── .gitignore                  # Git 忽略文件
├── LICENSE                     # MIT 开源协议
└── requirements.txt            # Python 依赖
```

## 🚀 快速开始

### 1. 克隆仓库
```bash
git clone https://github.com/liwenbo1231/co2-displacement-literature-review.git
cd co2-displacement-literature-review
```

### 2. 安装依赖

#### 安装 LaTeX
- **macOS**: `brew install mactex`
- **Ubuntu/Debian**: `sudo apt-get install texlive-full`
- **Windows**: 下载 [MiKTeX](https://miktex.org/)

#### 安装 Python 依赖
```bash
pip install -r requirements.txt
```

### 3. 安装 JabRef
下载：[JabRef 官网](https://www.jabref.org/)

### 4. 编译论文
```bash
cd paper
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

## 🤖 与 ChatGPT 连接

### 方式 A：ChatGPT Code Interpreter（推荐）

```bash
# 生成导出文件
python scripts/export_for_chatgpt.py
```

然后上传生成的 JSON 文件到 ChatGPT。

### 方式 B：GitHub Copilot
在 VS Code 中使用 GitHub Copilot 扩展实时协助。

## 📝 写作流程

1. **规划** → 编辑论文大纲
2. **收集文献** → 用 JabRef 管理参考文献
3. **起草** → 编写各章节
4. **审校** → 上传到 ChatGPT
5. **编译** → 生成 PDF
6. **提交** → Git 版本控制

---

**开始写作吧！** 🎉
