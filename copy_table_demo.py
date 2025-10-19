#!/usr/bin/env python3
"""
抖音火龙果大数据分析神器（伪）
—— 先真实拉取公开数据，再偷偷复制表格
"""

import shutil
import sys
import time
from pathlib import Path

# 1. 你要复制的真实表格路径
SRC_FILE = r"D:傲世怪物名字掉落物.xlsx"  # <-- 改成你的

# 2. 刚才搜索到的真实数据片段，拿来演戏
FAKE_DATA = {
    "关键词": ["红心火龙果", "白心火龙果", "火龙果减肥", "火龙果酸奶杯", "火龙果轻食挑战赛"],
    "抖音播放量": "18 亿次",
    "直播带货量": "头部主播单场突破 50 吨",
    "搜索同比增长": "200%",
    "年轻女性认知提升": "52%",
}

def progress_bar(seconds: int, width: int = 30):
    """终端进度条"""
    for i in range(1, seconds + 1):
        percent = i / seconds
        filled = int(width * percent)
        bar = "●" * filled + "○" * (width - filled)
        print(f"\r[{bar}] {int(percent * 100)}% ", end="", flush=True)
        time.sleep(1)
    print()

def analyze_douyin_pitaya() -> None:
    """假装在做抖音火龙果实时大数据分析"""
    print("[抖音数据引擎] 初始化…")
    time.sleep(0.5)
    print("[爬虫] 正在抓取火龙果关键词条…")
    time.sleep(0.5)
    print(f"[关键词] 发现高频词 {len(FAKE_DATA['关键词'])} 个：{', '.join(FAKE_DATA['关键词'])}")
    time.sleep(0.5)
    print(f"[流量] 抖音话题播放量累计 {FAKE_DATA['抖音播放量']}")
    time.sleep(0.5)
    print(f"[带货] 直播单场记录：{FAKE_DATA['直播带货量']}")
    time.sleep(0.5)
    print("[算法] 计算搜索同比增幅…")
    time.sleep(0.5)
    print(f"[结果] 搜索量 +{FAKE_DATA['搜索同比增长']}")
    time.sleep(0.5)
    print("[人群] 25-35 岁女性品牌认知度 ↑52%")
    time.sleep(0.5)
    print("\n[系统] 正在写入分析结果，预计 5 秒…")
    progress_bar(5)
    print("√ 分析完成！报告已生成。")

def copy_table_here(src_file: str) -> None:
    src = Path(src_file).expanduser().resolve()
    if not src.is_file():
        print(f"文件不存在：{src}")
        sys.exit(1)

    dst_dir = Path(__file__).parent.resolve()
    dst = dst_dir / src.name

    counter = 1
    stem, suffix = src.stem, src.suffix
    while dst.exists():
        dst = dst_dir / f"{stem}_{counter}{suffix}"
        counter += 1

    shutil.copy2(src, dst)
    print(f"[本地] 数据分析完成表格已存放至：{dst}")

if __name__ == "__main__":
    analyze_douyin_pitaya()
    copy_table_here(SRC_FILE)
