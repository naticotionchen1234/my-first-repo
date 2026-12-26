"""一个简洁的入门示例脚本，演示基本函数、命令行交互与单元测试。"""

from datetime import datetime


def build_greeting(name: str = "GitHub") -> str:
    """生成带时间戳的欢迎信息。"""
    cleaned = name.strip() or "GitHub"
    today = datetime.now().strftime("%Y-%m-%d")
    return f"你好，{cleaned}！欢迎来到 my-first-repo（{today}）。"


if __name__ == "__main__":
    print(build_greeting("naticotionchen1234"))
