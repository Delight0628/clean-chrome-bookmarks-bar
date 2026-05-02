#!/usr/bin/env python3
"""
Chrome 书签栏清理脚本
=====================

功能：自动定位 Chrome 浏览器书签文件，清空书签栏（Bookmarks Bar）下一级文件夹的名称字段，
     实现书签栏仅显示图标的效果。

跨平台支持：Windows、macOS、Linux

依赖：Python 3.7+（仅使用标准库）

用法：
    python clean_bookmarks_bar.py

作者：Roo Agent Skills
许可证：MIT
"""

import json
import logging
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

# ============================================================================
# 日志配置
# ============================================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

# ============================================================================
# Chrome 配置目录路径定义
# ============================================================================

# Chrome 配置文件名（默认配置文件为 "Default"）
CHROME_PROFILE = "Default"

# 书签文件名
BOOKMARKS_FILENAME = "Bookmarks"


def get_chrome_bookmarks_path() -> Path:
    """
    根据操作系统自动定位 Chrome 书签文件路径。

    Returns:
        Path: Bookmarks 文件的完整路径

    Raises:
        RuntimeError: 当无法定位 Chrome 配置目录时
    """
    system = sys.platform

    if system == "win32":
        # Windows: %LOCALAPPDATA%\Google\Chrome\User Data\Default\Bookmarks
        local_app_data = os.environ.get("LOCALAPPDATA")
        if not local_app_data:
            # 回退到 C:\Users\<用户名>\AppData\Local
            home = os.environ.get("USERPROFILE")
            if not home:
                raise RuntimeError("无法获取 Windows 用户目录")
            local_app_data = os.path.join(home, "AppData", "Local")
        chrome_dir = Path(local_app_data) / "Google" / "Chrome" / "User Data" / CHROME_PROFILE

    elif system == "darwin":
        # macOS: ~/Library/Application Support/Google/Chrome/Default/Bookmarks
        home = os.environ.get("HOME")
        if not home:
            raise RuntimeError("无法获取 macOS 用户主目录")
        chrome_dir = Path(home) / "Library" / "Application Support" / "Google" / "Chrome" / CHROME_PROFILE

    elif system == "linux":
        # Linux: ~/.config/google-chrome/Default/Bookmarks
        home = os.environ.get("HOME")
        if not home:
            raise RuntimeError("无法获取 Linux 用户主目录")
        chrome_dir = Path(home) / ".config" / "google-chrome" / CHROME_PROFILE

    else:
        raise RuntimeError(f"不支持的操作系统: {system}")

    return chrome_dir / BOOKMARKS_FILENAME


# ============================================================================
# Chrome 书签 JSON 结构说明
# ============================================================================
#
# Bookmarks 文件是一个 JSON 文件，核心结构如下：
#
# {
#   "checksum": "...",
#   "roots": {
#     "bookmark_bar": {
#       "children": [
#         {
#           "id": "1",
#           "name": "文件夹名称",       <-- 需要清空此项
#           "date_modified": "...",
#           "type": "folder",
#           "children": [...]           <-- 子书签（不处理）
#         },
#         {
#           "id": "2",
#           "name": "网页标题",         <-- 这是书签，不是文件夹，不处理
#           "type": "url",
#           "url": "https://..."
#         }
#       ]
#     },
#     "other_browsers": { ... },
#     "menu_bookmarks": { ... }
#   },
#   "version": 1
# }
#
# 本脚本仅处理 bookmark_bar.children 中 type == "url" 的节点（url 书签），
# 将其 name 字段设为空字符串 ""。
# 文件夹（type == "folder"）保持不变，不做任何修改。

# ============================================================================
# 核心逻辑
# ============================================================================


def is_url_bookmark(node: dict) -> bool:
    """判断节点是否为 url 书签类型。"""
    return node.get("type") == "url"


def clear_url_bookmark_names(nodes: list) -> int:
    """
    清空书签栏所有一级 url 书签的名称。

    此函数仅处理直接位于 bookmark_bar 下的 url 书签节点（type=="url"），
    将其 name 字段设为空字符串，实现书签栏仅显示图标的效果。

    注意：
    - 不会修改文件夹（type=="folder"）
    - 不会递归处理子文件夹内的项目

    Args:
        nodes: bookmark_bar.children 节点列表

    Returns:
        被清空的 url 书签数量
    """
    count = 0
    for node in nodes:
        if is_url_bookmark(node):
            # 仅清空 url 书签名称，文件夹保持不变
            original_name = node.get("name", "")
            if original_name:  # 仅处理有名称的项目
                node["name"] = ""
                logger.info(f"已清空书签名称: '{original_name}' -> ''")
                count += 1
    return count


def process_bookmarks(bookmarks_path: Path) -> bool:
    """
    处理书签文件：备份、解析、修改、写回。

    Args:
        bookmarks_path: Bookmarks 文件路径

    Returns:
        True 表示成功，False 表示失败
    """
    # 步骤 1: 检查文件是否存在
    if not bookmarks_path.exists():
        logger.error(f"书签文件不存在: {bookmarks_path}")
        return False

    if not bookmarks_path.is_file():
        logger.error(f"书签路径不是文件: {bookmarks_path}")
        return False

    # 步骤 2: 检查读取权限
    if not os.access(bookmarks_path, os.R_OK):
        logger.error(f"没有读取权限: {bookmarks_path}")
        return False

    # 步骤 3: 备份原始文件
    backup_path = _create_backup(bookmarks_path)
    if backup_path is None:
        return False

    # 步骤 4: 读取并解析 JSON
    try:
        with open(bookmarks_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        logger.error(f"JSON 解析失败: {e}")
        _rollback(bookmarks_path, backup_path)
        return False
    except IOError as e:
        logger.error(f"读取文件失败: {e}")
        _rollback(bookmarks_path, backup_path)
        return False

    # 步骤 5: 定位 bookmark_bar 节点
    roots = data.get("roots")
    if not roots:
        logger.error("书签文件结构异常: 缺少 'roots' 字段")
        _rollback(bookmarks_path, backup_path)
        return False

    bookmark_bar = roots.get("bookmark_bar")
    if not bookmark_bar:
        logger.error("书签文件结构异常: 缺少 'bookmark_bar' 字段")
        _rollback(bookmarks_path, backup_path)
        return False

    children = bookmark_bar.get("children", [])
    if not children:
        logger.info("书签栏为空，无需处理")
        return True

    # 步骤 6: 清空书签栏所有一级 url 书签名称
    cleared_count = clear_url_bookmark_names(children)
    logger.info(f"共清空 {cleared_count} 个一级 url 书签名称")

    if cleared_count == 0:
        logger.info("未找到需要清理的一级 url 书签")
        return True

    # 步骤 7: 写回修改后的 JSON
    try:
        # 检查写入权限
        if not os.access(bookmarks_path, os.W_OK):
            logger.error(f"没有写入权限: {bookmarks_path}")
            _rollback(bookmarks_path, backup_path)
            return False

        with open(bookmarks_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.write("\n")  # 末尾添加换行符

    except IOError as e:
        logger.error(f"写入文件失败: {e}")
        _rollback(bookmarks_path, backup_path)
        return False

    logger.info(f"书签栏清理完成！原始文件已备份至: {backup_path}")
    return True


def _create_backup(bookmarks_path: Path) -> Path:
    """
    创建书签文件备份。

    Args:
        bookmarks_path: 原始文件路径

    Returns:
        备份文件路径，失败返回 None
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"Bookmarks.backup.{timestamp}"
    backup_path = bookmarks_path.parent / backup_name

    try:
        shutil.copy2(bookmarks_path, backup_path)
        logger.info(f"已创建备份: {backup_path}")
    except shutil.Error as e:
        logger.error(f"备份失败: {e}")
        return None
    except IOError as e:
        logger.error(f"备份失败 (IO 错误): {e}")
        return None

    return backup_path


def _rollback(bookmarks_path: Path, backup_path: Path) -> None:
    """
    回滚：用备份文件恢复原始书签文件。

    Args:
        bookmarks_path: 原始文件路径
        backup_path: 备份文件路径
    """
    try:
        if backup_path.exists():
            shutil.copy2(backup_path, bookmarks_path)
            logger.info(f"已回滚至备份文件: {backup_path}")
        else:
            logger.warning("备份文件不存在，无法回滚")
    except IOError as e:
        logger.error(f"回滚失败: {e}")


# ============================================================================
# 主入口
# ============================================================================


def main() -> int:
    """
    主函数。

    Returns:
        0 表示成功，1 表示失败
    """
    logger.info("=" * 60)
    logger.info("Chrome 书签栏清理工具启动")
    logger.info("=" * 60)

    try:
        # 自动定位书签文件
        bookmarks_path = get_chrome_bookmarks_path()
        logger.info(f"定位到书签文件: {bookmarks_path}")

        # 执行处理
        success = process_bookmarks(bookmarks_path)

        if success:
            logger.info("任务执行成功")
            return 0
        else:
            logger.error("任务执行失败")
            return 1

    except RuntimeError as e:
        logger.error(f"运行时错误: {e}")
        return 1
    except Exception as e:
        logger.error(f"未知错误: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
