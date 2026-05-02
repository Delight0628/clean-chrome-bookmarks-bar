# Chrome 书签栏清理 - 使用指南

## 依赖说明

本技能仅使用 Python 3.7+ 标准库，无需安装任何第三方依赖：

| 模块 | 用途 |
|------|------|
| `json` | JSON 文件解析与序列化 |
| `pathlib` | 跨平台路径操作 |
| `shutil` | 文件备份与复制 |
| `logging` | 日志输出 |
| `os` / `sys` | 系统环境与平台检测 |

## 运行命令

```bash
# 基本用法
python scripts/clean_bookmarks_bar.py

# 查看详细日志
python -v scripts/clean_bookmarks_bar.py
```

## 支持的操作系统

| 系统 | Chrome 配置目录 |
|------|-----------------|
| Windows | `%LOCALAPPDATA%\Google\Chrome\User Data\Default\` |
| macOS | `~/Library/Application Support/Google/Chrome/Default/` |
| Linux | `~/.config/google-chrome/Default/` |

## 执行效果

执行前书签栏：

```
[📁 工作资料] [📁 常用链接] [📁 书签]  [🔗 Google]  [🔗 GitHub]
```

执行后书签栏：

```
[📁          ] [📁          ] [📁         ]  [🔗 Google]  [🔗 GitHub]
```

文件夹名称被清空，仅保留图标显示。

## 备份与回滚

### 备份文件命名规则

```
Bookmarks.backup.20260501_154300
```

### 手动回滚

```bash
# Windows (PowerShell)
copy Bookmarks.backup.* Bookmarks /Y

# macOS / Linux
cp Bookmarks.backup.* Bookmarks
```

## 故障排查

### 问题 1：书签文件不存在

**原因**：Chrome 未安装或未以默认配置运行

**解决**：
- 确认 Chrome 已安装
- 检查对应平台的配置目录是否存在

### 问题 2：权限不足

**原因**：文件被占用或权限受限

**解决**：
- 关闭 Chrome 浏览器后重试
- Windows 上以管理员身份运行

### 问题 3：JSON 解析失败

**原因**：书签文件损坏

**解决**：
- 从备份文件恢复
- 从 Chrome 同步恢复书签

## 安全说明

- 本脚本**仅**修改 `bookmark_bar` 下 `type == "folder"` 的节点
- 不会触碰 `type == "url"` 的书签
- 不会修改子文件夹或更深层级的数据
- 不会修改 `other_bookmarks` 或 `menu_bookmarks`
