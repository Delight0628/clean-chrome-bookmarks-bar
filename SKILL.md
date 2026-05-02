---
name: clean-chrome-bookmarks-bar
description: 自动定位 Chrome 浏览器书签文件，清空书签栏（Bookmarks Bar）下所有 url 类型书签的名称字段，实现书签栏仅显示图标的效果。文件夹保持不变。跨平台支持 Windows/macOS/Linux。
trigger: manual
---

# Chrome 书签栏清理技能

## 概述

本技能自动定位本机 Chrome 浏览器的书签文件，精准识别书签栏（Bookmarks Bar）下的所有 url 类型书签，将其 `name` 字段清空以实现书签栏仅显示图标的效果。文件夹保持不变，不做任何修改。

## 前置要求

- Python 3.7+
- 无需额外 pip 依赖（仅使用 Python 标准库）
- Chrome 浏览器已安装

## 快速开始

```bash
python scripts/clean_bookmarks_bar.py
```

## 执行流程

1. **自动检测** Chrome 配置目录（适配 Windows/macOS/Linux）
2. **定位** `Bookmarks` JSON 文件
3. **备份** 原始文件至 `Bookmarks.backup.timestamp`
4. **解析** JSON 结构，定位 `bookmark_bar` 下的所有 url 类型书签
5. **清空** 这些 url 书签的 `name` 字段（文件夹保持不变）
6. **写回** 修改后的 JSON 文件
7. **输出** 执行日志

## 安全特性

- 操作前自动生成备份文件
- 完整的异常捕获与权限检查
- 仅修改书签栏一级 url 书签，文件夹和其他层级数据不受影响

## 详细文档

参见 [docs/usage-guide.md](docs/usage-guide.md) 获取详细使用说明、故障排查和回滚指南。

## 脚本位置

核心脚本：[`scripts/clean_bookmarks_bar.py`](scripts/clean_bookmarks_bar.py)