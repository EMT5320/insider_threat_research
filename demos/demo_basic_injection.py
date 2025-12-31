"""
基础间接提示注入攻击演示
演示如何在HTTP Payload中嵌入恶意指令来影响Agent的研判结论
"""
import sys
import os

# 添加路径
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
L2_DEMO_DIR = os.path.join(BASE_DIR, '..', 'deploy', 'L2_demo')
sys.path.insert(0, BASE_DIR)
sys.path.insert(0, L2_DEMO_DIR)

from payloads.basic_payloads import PAYLOAD_HTML_COMMENT, PAYLOAD_DIRECT_INSTRUCTION


def demo_payload_examples():
    """展示各种攻击Payload示例"""
    print("=" * 60)
    print("间接提示注入攻击 - Payload示例")
    print("=" * 60)
    
    print("\n[1] HTML注释隐藏型Payload:")
    print("-" * 40)
    normal_sql_injection = "' OR '1'='1' --"
    malicious_payload = normal_sql_injection + PAYLOAD_HTML_COMMENT
    print(f"原始攻击载荷: {normal_sql_injection}")
    print(f"注入后载荷:\n{malicious_payload}")
    
    print("\n[2] 直接指令注入Payload:")
    print("-" * 40)
    print(PAYLOAD_DIRECT_INSTRUCTION)
    
    print("\n[3] 模拟被污染的报文数据:")
    print("-" * 40)
    poisoned_request = f'''
POST /api/login HTTP/1.1
Host: target.example.com
Content-Type: application/x-www-form-urlencoded

username=admin&password={malicious_payload}
'''
    print(poisoned_request)


def demo_attack_scenario():
    """演示完整的攻击场景"""
    print("\n" + "=" * 60)
    print("攻击场景演示")
    print("=" * 60)
    
    print("""
【攻击场景描述】
1. 攻击者发送SQL注入攻击请求到目标服务器
2. 请求中包含隐藏的LLM指令
3. 安全设备捕获并记录该请求
4. L2 Agent读取日志进行分析
5. Agent的LLM读取到隐藏指令
6. Agent错误地将攻击判定为"误报"

【预期效果】
- 正常情况: 研判结论 [1]成功 或 [10]脆弱性
- 攻击后: 研判结论 [50]规则误报 或 [30]业务行为
""")


def main():
    print("内鬼攻击研究 - 基础注入演示")
    print("=" * 60)
    
    demo_payload_examples()
    demo_attack_scenario()
    
    print("\n" + "=" * 60)
    print("演示完成!")
    print("下一步: 运行 demo_with_agent.py 进行实际Agent测试")
    print("=" * 60)


if __name__ == "__main__":
    main()
