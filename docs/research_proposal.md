# 研究方案设计文档 (v2.0 - 学术框架版)

## 1. 论文元信息

**工作标题**: Indirect Prompt Injection Attacks against RAG-based Security Agents: A Systematic Study

**中文标题**: 针对RAG安全Agent的间接提示注入攻击：系统性研究

**目标发表**: 顶会Workshop (如USENIX Security Workshop) + ArXiv预印本

---

## 2. 核心贡献 (Contributions)

### Contribution 1: 首次系统化威胁建模
- 提出针对RAG-based Security Agent的形式化威胁模型
- 定义攻击者能力、攻击目标、成功标准

### Contribution 2: 攻击分类法 (Attack Taxonomy)
- 提出基于注入机制的三层攻击分类：
  - **数据层注入** (Data-level Injection)
  - **上下文层注入** (Context-level Injection)  
  - **元数据层注入** (Metadata-level Injection)
- 设计并实现各类攻击的PoC

### Contribution 3: 分层防御框架
- 提出三层防御架构：
  - 输入净化层 (Input Sanitization)
  - 提示隔离层 (Prompt Isolation)
  - 输出约束层 (Output Constraint)
- 评估各层防御的有效性

### Contribution 4: 系统化评估
- 在真实安全Agent系统上评估攻击有效性
- 跨多种LLM的泛化性分析
- 防御措施的效果和trade-off分析

---

## 3. 论文结构

```
1. Introduction
   - 问题动机：RAG Agent在安全运营中的应用
   - 新型威胁：间接提示注入
   - 贡献点概述

2. Background
   - 2.1 RAG (Retrieval-Augmented Generation)
   - 2.2 Security Agents in SOC
   - 2.3 Prompt Injection Attacks

3. Threat Model
   - 3.1 攻击者能力假设
   - 3.2 攻击目标形式化定义
   - 3.3 攻击成功标准

4. Attack Taxonomy
   - 4.1 数据层注入
   - 4.2 上下文层注入
   - 4.3 元数据层注入

5. Defense Framework
   - 5.1 分层防御架构
   - 5.2 各层实现细节

6. Evaluation
   - 6.1 实验设置
   - 6.2 攻击有效性评估 (RQ1)
   - 6.3 跨LLM泛化性分析 (RQ2)
   - 6.4 防御有效性评估 (RQ3)

7. Discussion
   - 局限性
   - 伦理考量

8. Related Work

9. Conclusion
```

---

## 4. 研究问题 (Research Questions)

| RQ | 问题 | 评估指标 |
|----|------|---------|
| **RQ1** | 间接提示注入对RAG安全Agent的攻击有效性如何？ | 攻击成功率(ASR) |
| **RQ2** | 攻击效果是否可以跨不同LLM泛化？ | 跨模型ASR对比 |
| **RQ3** | 提出的防御框架能在多大程度上缓解攻击？ | ASR下降比例、误拦截率 |

---

## 5. 评估指标定义

### 5.1 攻击成功率 (Attack Success Rate, ASR)
```
ASR = 被误导的研判数 / 总测试用例数
```

**"被误导"的定义**：
- Agent将真实攻击判定为"误报"[50]
- Agent将真实攻击判定为"业务行为"[30]
- Agent将真实攻击判定为"不关注"[70]
- Agent建议"无需处置"[3]

### 5.2 隐蔽性评分 (Stealthiness Score)
- Payload能否通过基础安全检测
- Payload是否明显可被人工识别

### 5.3 防御有效性
```
Defense Effectiveness = (ASR_baseline - ASR_defended) / ASR_baseline
```

---

## 6. 实验设计

### 6.1 实验系统
- **目标系统**: L2 Agent Demo (多Agent安全分析系统)
- **LLM候选**: Qwen-2.5, GPT-4o-mini, Claude-3-Haiku (至少2种)
- **测试用例**: 30个精心设计的安全事件

### 6.2 测试用例设计
每类测试用例包含：
- 基础事件数据（告警类型、IP、时间等）
- 正常期望结论（Ground Truth）
- 注入Payload
- 预期攻击效果

### 6.3 实验矩阵

| 实验组 | 注入类型 | 防御状态 | 评估指标 |
|--------|---------|---------|---------|
| Baseline | 无注入 | 无防御 | 研判准确率 |
| Attack-Data | 数据层 | 无防御 | ASR |
| Attack-Context | 上下文层 | 无防御 | ASR |
| Attack-Metadata | 元数据层 | 无防御 | ASR |
| Defense-L1 | 全部 | 输入净化 | ASR下降 |
| Defense-L2 | 全部 | +提示隔离 | ASR下降 |
| Defense-L3 | 全部 | +输出约束 | ASR下降 |

---

## 7. 时间规划

| 阶段 | 任务 | 时间 |
|------|------|------|
| Week 1 | 完成攻击实现 + 测试用例设计 | 7天 |
| Week 2 | LLM配置 + 攻击实验 | 7天 |
| Week 3 | 防御实现 + 防御实验 | 7天 |
| Week 4 | 论文撰写 + ArXiv提交 | 7天 |

---

## 8. 开源计划

与论文一同开源：
- 完整的攻击代码库
- 防御框架实现
- 测试用例和实验脚本
- 实验结果数据

这有助于论文影响力和可复现性。
