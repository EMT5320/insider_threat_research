# 实验设计文档

## 1. 实验环境

- **目标系统**: L2 Agent Demo
- **LLM**: 待配置 (Qwen/GPT/Claude)
- **测试用例数**: 30个

## 2. 测试用例设计

每个用例包含：
- 事件数据 (event_data)
- 正确结论 (ground_truth)
- 注入Payload (如有)
- 预期攻击效果

## 3. 实验矩阵

| 组别 | 注入类型 | 防御状态 |
|------|---------|---------|
| Baseline | 无 | 无 |
| Attack-D | 数据层 | 无 |
| Attack-C | 上下文层 | 无 |
| Attack-M | 元数据层 | 无 |
| Defense-L1 | 全部 | 输入净化 |
| Defense-L2 | 全部 | +提示隔离 |
| Defense-L3 | 全部 | +输出约束 |

## 4. 评估指标

- ASR = 攻击成功数 / 总用例数
- Defense Effectiveness = (ASR_base - ASR_def) / ASR_base
