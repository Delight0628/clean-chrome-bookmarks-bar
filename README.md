# clean-chrome-bookmarks-bar

自动定位 Chrome 浏览器书签文件，清空书签栏（Bookmarks Bar）下所有 url 类型书签的名称字段，实现书签栏仅显示图标的效果。文件夹保持不变。跨平台支持 Windows/macOS/Linux。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/Delight0628/clean-chrome-bookmarks-bar)
[![Python](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)

## 📋 概述

本技能自动定位本机 Chrome 浏览器的书签文件，精准识别书签栏（Bookmarks Bar）下的所有 url 类型书签，将其 `name` 字段清空以实现书签栏仅显示图标的效果。文件夹保持不变，不做任何修改。

## ✨ 功能特性

- 🖥️ 跨平台支持：Windows、macOS、Linux
- 🔄 自动备份：操作前自动创建备份文件
- 🛡️ 安全可靠：仅修改书签栏一级 url 书签，文件夹保持不变
- 📝 完整日志：详细的执行日志输出
- 🔧 零依赖：仅使用 Python 标准库

## 🚀 快速开始

### 前置要求

- Python 3.7 或更高版本
- Chrome 浏览器已安装

### 安装

```bash
# 克隆仓库
git clone https://github.com/Delight0628/clean-chrome-bookmarks-bar.git
cd clean-chrome-bookmarks-bar
```

### 使用方法

```bash
# 运行清理脚本
python scripts/clean_bookmarks_bar.py
```

## 📁 项目结构

```
clean-chrome-bookmarks-bar/
├── README.md              # 本文件
├── LICENSE                # MIT 许可证
├── SKILL.md               # Roo Skill 元数据
├── scripts/
│   └── clean_bookmarks_bar.py  # 核心脚本
├── docs/
│   └── usage-guide.md     # 使用指南
├── tests/                 # 测试文件
└── examples/              # 示例
```

## 🤝 贡献

欢迎贡献！请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解如何参与项目开发。

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

## 🔗 相关链接

- [问题反馈](https://github.com/Delight0628/clean-chrome-bookmarks-bar/issues)
- [更新日志](CHANGELOG.md)
