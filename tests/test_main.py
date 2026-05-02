#!/usr/bin/env python3
"""
clean-chrome-bookmarks-bar 测试套件
"""

import pytest
import sys
from pathlib import Path

# 添加 scripts 目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))


class TestSkillBasic:
    """基本功能测试"""

    def test_skill_exists(self):
        """测试技能文件存在"""
        skill_path = Path(__file__).parent.parent / "scripts"
        assert skill_path.exists(), f"scripts 目录不存在: {skill_path}"

    def test_skill_md_exists(self):
        """测试 SKILL.md 存在"""
        skill_md = Path(__file__).parent.parent / "SKILL.md"
        assert skill_md.exists(), f"SKILL.md 不存在: {skill_md}"

    def test_skill_md_has_metadata(self):
        """测试 SKILL.md 包含元数据"""
        skill_md = Path(__file__).parent.parent / "SKILL.md"
        if skill_md.exists():
            content = skill_md.read_text(encoding="utf-8")
            assert "---" in content, "SKILL.md 缺少 YAML front matter"
            assert "name:" in content, "SKILL.md 缺少 name 字段"
            assert "description:" in content, "SKILL.md 缺少 description 字段"

    def test_script_syntax(self):
        """测试脚本语法正确"""
        script = Path(__file__).parent.parent / "scripts" / "clean_bookmarks_bar.py"
        if script.exists():
            content = script.read_text(encoding="utf-8")
            compile(content, str(script), "exec")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
