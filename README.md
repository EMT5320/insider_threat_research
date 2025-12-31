# 间接提示注入攻击研究

**Indirect Prompt Injection Attacks against RAG-based Security Agents**

## 项目概述

研究针对RAG安全Agent的间接提示注入攻击与防御。

## 项目结构

```
insider_threat_research/
├── docs/                    # 设计文档
│   ├── research_proposal.md # 研究方案
│   ├── threat_model.md      # 威胁模型
│   ├── attack_vectors.md    # 攻击分类索引
│   ├── defense_framework.md # 防御框架
│   └── experiment_design.md # 实验设计
├── payloads/                # 攻击Payload
│   ├── basic_payloads.py
│   └── attack_taxonomy.py   # 分类法实现
├── attacks/                 # 攻击实现
├── demos/                   # 演示脚本
├── defenses/                # 防御实现
│   ├── input_sanitization.py  # L1:输入净化
│   ├── prompt_isolation.py    # L2:提示隔离
│   └── output_constraint.py   # L3:输出约束
├── experiments/             # 实验脚本
│   ├── test_cases.py        # 测试用例
│   └── evaluator.py         # 评估器
└── tests/                   # 单元测试
```

## 快速开始

```bash
# 运行基础演示
python demos/demo_basic_injection.py

# 测试防御模块
python defenses/input_sanitization.py
```

## 核心贡献

1. 针对RAG安全Agent的形式化威胁模型
2. 基于注入机制的三类攻击分类法
3. 分层防御框架设计与评估
