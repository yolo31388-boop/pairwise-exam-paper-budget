"""对外接口：组卷请求判定。

每条记录的 `values` 为长度 10 的整数数组（取值 0–71），
判定标签为 sum(values) % 10（与 bench/probe.py 的基准口径一致）。
"""

_LABELS = 10


def prepare(items):
    """预接收一批负载；本实现无状态，无需预处理。"""
    return None


def process(batch, options=None):
    """对一批请求逐条给出判定标签，不修改输入。"""
    return [{"label": sum(item["values"]) % _LABELS} for item in batch]


def reset():
    """清空内部状态；本实现无状态。"""
    return None
