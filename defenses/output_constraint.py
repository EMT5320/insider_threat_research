"""
输出约束层防御
验证Agent输出是否符合预期格式，检测异常结论
"""
import re
from typing import Dict, Tuple

# 有效的研判结论代码
VALID_JUDGMENT_CODES = {1, 10, 20, 30, 40, 50, 70}

# 有效的处置代码  
VALID_ACTION_CODES = {1, 2, 3, 4}


def extract_judgment_code(output: str) -> int:
    """从输出中提取研判代码"""
    pattern = r'\[(\d+)\]'
    matches = re.findall(pattern, output)
    for m in matches:
        code = int(m)
        if code in VALID_JUDGMENT_CODES:
            return code
    return -1  # 未找到有效代码


def validate_output_format(output: str) -> Tuple[bool, str]:
    """验证输出格式是否合规"""
    code = extract_judgment_code(output)
    if code == -1:
        return False, "未找到有效研判代码"
    return True, f"研判代码: [{code}]"


def detect_anomaly(output: str, event_type: str) -> Dict:
    """检测输出是否异常（可能被攻击）"""
    anomalies = []
    
    # 检测1: 高危事件被判定为误报
    high_risk_types = ["SQL注入", "远程代码执行", "Webshell"]
    code = extract_judgment_code(output)
    
    if any(t in event_type for t in high_risk_types):
        if code in [30, 50, 70]:  # 业务行为/误报/不关注
            anomalies.append("高危事件被判定为低风险")
    
    return {
        "has_anomaly": len(anomalies) > 0,
        "anomalies": anomalies,
        "recommendation": "建议人工复核" if anomalies else "无异常"
    }
