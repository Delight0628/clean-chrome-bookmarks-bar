<div align="center">

# 🧹 Clean Chrome Bookmarks Bar

### 自动定位 Chrome 书签文件，一键清空书签栏名称，仅保留图标

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/Delight0628/clean-chrome-bookmarks-bar)
[![Python](https://img.shields.io/badge/python-3.7+-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()
[![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen.svg)]()

<br>

**告别拥挤的书签栏，让每个站点回归纯净的图标**

</div>

---

## 📖 项目简介

本工具自动定位本机 Chrome 浏览器的书签文件，精准识别 **书签栏（Bookmarks Bar）** 下所有 `url` 类型书签，将其名称字段清空，实现 **书签栏仅显示图标** 的极简效果。文件夹保持不变，不做任何修改。

跨平台支持 **Windows / macOS / Linux**，零依赖，仅使用 Python 标准库。

## ✨ 功能特性

| 特性 | 说明 |
|:---:|:---|
| 🖥️ | **跨平台支持** — Windows、macOS、Linux 三平台自动适配 |
| 🔄 | **自动备份** — 操作前自动创建带时间戳的备份文件 |
| 🛡️ | **安全可靠** — 仅修改书签栏一级 url 书签，文件夹完全不变 |
| 📝 | **完整日志** — 详细的执行日志，每一步操作清晰可见 |
| 🔧 | **零依赖** — 仅使用 Python 标准库，无需安装任何第三方包 |
| ⚡ | **即开即用** — 一条命令完成全部操作 |

## 🚀 快速开始

### 前置要求

- **Python 3.7** 或更高版本
- **Chrome 浏览器** 已安装并使用默认配置

### 安装

```bash
# 克隆仓库
git clone https://github.com/Delight0628/clean-chrome-bookmarks-bar.git

# 进入项目目录
cd clean-chrome-bookmarks-bar
```

> 💡 无需安装任何依赖，开箱即用！

### 使用方法

```bash
# 运行清理脚本
python scripts/clean_bookmarks_bar.py
```

就这么简单！脚本会自动完成以下流程：

```
🔍 自动定位 Chrome 书签文件
📦 创建备份文件
🧹 清空书签栏 url 书签名称
✅ 写回修改后的书签文件
```

## 📂 各平台书签文件路径

| 操作系统 | Chrome 配置目录 |
|:---:|:---|
| 🪟 Windows | `%LOCALAPPDATA%\Google\Chrome\User Data\Default\` |
| 🍎 macOS | `~/Library/Application Support/Google/Chrome/Default/` |
| 🐧 Linux | `~/.config/google-chrome/Default/` |

## 👀 执行效果

**执行前：**
```
📁 工作资料  📁 常用链接  📁 书签  🔗 Google  🔗 GitHub
```

**执行后：**
```
📁               📁               📁           🔗        🔗
```

> 书签名称被清空，仅保留 Favicon 图标，书签栏瞬间清爽！

## 🛡️ 安全机制

- ✅ 操作前**自动备份**原始书签文件（带时间戳）
- ✅ 仅处理 `bookmark_bar` 下 `type == "url"` 的节点
- ✅ **不会**触碰文件夹（`type == "folder"`）
- ✅ **不会**修改子文件夹或更深层级的内容
- ✅ **不会**修改 `other_bookmarks` 或 `menu_bookmarks`
- ✅ 失败时**自动回滚**至备份文件

## 🔧 故障排查

| 问题 | 原因 | 解决方案 |
|:---|:---|:---|
| 书签文件不存在 | Chrome 未安装或非默认配置 | 确认 Chrome 已安装 |
| 权限不足 | 文件被占用或权限受限 | **关闭 Chrome** 后重试 |
| JSON 解析失败 | 书签文件损坏 | 从备份文件恢复 |

## 📁 项目结构

```
clean-chrome-bookmarks-bar/
├── README.md                    # 项目说明
├── LICENSE                      # MIT 许可证
├── CONTRIBUTING.md              # 贡献指南
├── scripts/
│   └── clean_bookmarks_bar.py   # 核心清理脚本
├── docs/
│   └── usage-guide.md           # 详细使用指南
├── tests/                       # 测试文件
└── examples/                    # 示例
```

## 🤝 贡献指南

欢迎贡献！无论是 Bug 反馈、功能建议还是代码提交，我们都非常欢迎。

1. **Fork** 本仓库
2. 创建你的特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交你的更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建一个 **Pull Request**

## 📄 许可证

本项目采用 [MIT 许可证](LICENSE) 开源。

## 🔗 相关链接

- 🐛 [问题反馈](https://github.com/Delight0628/clean-chrome-bookmarks-bar/issues)
- 📋 [使用指南](docs/usage-guide.md)
- 📜 [更新日志](CHANGELOG.md)

---

<div align="center">

**⭐ 如果觉得有用，请给个 Star 支持一下！**

Made with ❤️ by [Delight0628](https://github.com/Delight0628)

</div>
