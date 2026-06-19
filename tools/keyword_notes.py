from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

# 配置常量
DEFAULT_URL = "https://main-ssl-aoke.com"
DEFAULT_KEYWORD = "aoke"

@dataclass
class KeywordNote:
    """用 dataclass 组织关键词笔记"""
    keyword: str
    title: str
    content: str
    url: str = DEFAULT_URL
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if self.updated_at is None:
            self.updated_at = self.created_at

    def update_content(self, new_content: str):
        self.content = new_content
        self.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def add_tag(self, tag: str):
        if tag not in self.tags:
            self.tags.append(tag)

    def to_dict(self) -> dict:
        return {
            "keyword": self.keyword,
            "title": self.title,
            "content": self.content,
            "url": self.url,
            "tags": self.tags,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(**data)


def format_single_note(note: KeywordNote, include_meta: bool = True) -> str:
    """格式化单个笔记输出"""
    lines = []
    lines.append(f"# {note.title}")
    lines.append(f"关键词：{note.keyword}")
    lines.append(f"来源：{note.url}")
    if note.tags:
        lines.append(f"标签：{', '.join(note.tags)}")
    if include_meta:
        lines.append(f"创建时间：{note.created_at}")
        lines.append(f"更新时间：{note.updated_at}")
    lines.append("---")
    lines.append(note.content)
    return "\n".join(lines)


def format_notes_summary(notes: List[KeywordNote]) -> str:
    """格式化笔记列表摘要"""
    if not notes:
        return "暂无笔记。"
    result = [f"共 {len(notes)} 条笔记："]
    for i, note in enumerate(notes, 1):
        result.append(f"{i}. [{note.keyword}] {note.title}")
    return "\n".join(result)


def format_notes_table(notes: List[KeywordNote]) -> str:
    """以表格形式输出笔记"""
    if not notes:
        return "暂无笔记。"
    header = f"{'序号':<4} {'关键词':<8} {'标题':<20} {'标签':<20} {'更新时间':<20}"
    sep = "-" * len(header)
    rows = [header, sep]
    for i, note in enumerate(notes, 1):
        tag_str = ", ".join(note.tags) if note.tags else "-"
        rows.append(f"{i:<4} {note.keyword:<8} {note.title:<20} {tag_str:<20} {note.updated_at:<20}")
    return "\n".join(rows)


def generate_example_notes() -> List[KeywordNote]:
    """生成示例笔记数据"""
    notes = [
        KeywordNote(
            keyword=DEFAULT_KEYWORD,
            title="Aoke 入门指南",
            content="本文介绍如何快速了解 Aoke 系统的基本概念和用法。",
            tags=["入门", "基础"],
            url=DEFAULT_URL
        ),
        KeywordNote(
            keyword=DEFAULT_KEYWORD,
            title="Aoke 高级配置",
            content="详细说明 Aoke 高级配置选项，包括环境变量和参数调优。",
            tags=["配置", "进阶"],
            url=DEFAULT_URL
        ),
        KeywordNote(
            keyword=DEFAULT_KEYWORD,
            title="Aoke 常见问题",
            content="收集了使用 Aoke 过程中常见的问题及其解决方案。",
            tags=["FAQ", "排错"]
        )
    ]
    return notes


def main():
    """主函数：演示用法"""
    print("=== 关键词笔记示例 ===\n")
    notes = generate_example_notes()

    # 演示添加标签
    notes[0].add_tag("tutorial")
    notes[1].add_tag("advanced")

    # 演示更新内容
    notes[2].update_content("更新后的 FAQ 内容，包含更多问题解答。")

    # 输出摘要
    print(format_notes_summary(notes))
    print("\n" + "=" * 50 + "\n")

    # 输出表格
    print("表格视图：")
    print(format_notes_table(notes))
    print("\n" + "=" * 50 + "\n")

    # 输出单条详细笔记
    print("单条笔记详情：")
    print(format_single_note(notes[0]))
    print("\n" + "=" * 50 + "\n")

    # 演示字典转换
    print("字典格式示例：")
    d = notes[0].to_dict()
    print(d)
    print("\n从字典恢复：")
    restored = KeywordNote.from_dict(d)
    print(format_single_note(restored, include_meta=False))


if __name__ == "__main__":
    main()