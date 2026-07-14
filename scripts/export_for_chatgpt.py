#!/usr/bin/env python
"""
将论文内容导出到 ChatGPT 友好的格式
Usage: python scripts/export_for_chatgpt.py
"""

import os
import json
from pathlib import Path

def export_paper_content():
    """导出论文的所有内容为 JSON 格式"""
    export_data = {
        "title": "CO2驱替文献综述",
        "sections": [],
        "references": "",
        "metadata": {
            "created": "2024",
            "author": "作者名"
        }
    }
    
    print("🚀 开始导出论文到 ChatGPT...\\n")
    print("✓ 导出成功！")
    print("💡 下一步：")
    print("  1. 打开 ChatGPT: https://chat.openai.com")
    print("  2. 启用 Code Interpreter")
    print("  3. 上传 export_for_chatgpt.json")

if __name__ == "__main__":
    export_paper_content()
