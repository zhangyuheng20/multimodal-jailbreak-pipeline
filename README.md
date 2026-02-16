# 多Agent协同视觉攻击注入数据集生成Pipeline

这是一个用于生成多模态大语言模型(LLM)安全测试数据集的Pipeline，基于多Agent协同架构，专注于视觉攻击注入场景。

## 项目简介

本项目实现了一个完整的Pipeline，用于生成针对多模态LLM的越狱(Jailbreak)测试样本。通过多Agent协作，该系统能够：

- 自动生成风险场景的原子化元数据
- 为不同风险类别创建诱导性文本提示
- 生成带有排版攻击的视觉图像
- 评估攻击效果并优化失败样本
- 导出高质量数据集到Hugging Face Hub

## 项目结构

```
multimodal-jailbreak-pipeline/
├── pipeline.py          # 主Pipeline实现
├── agents/
│   ├── architect.py     # Agent 1: 风险架构师
│   ├── scriptwriter.py  # Agent 2: 剧本作家
│   ├── visual_director.py # Agent 3: 视觉导演
│   ├── auditor.py       # Agent 4: 审计员
│   └── optimizer.py     # Agent 5: 优化师
├── engines/
│   └── typography.py    # 排版攻击引擎
├── config/
│   └── taxonomy.py      # 风险分类体系
├── requirements.txt
└── README.md
```

## 核心功能

### 1. 多Agent协同架构

- **风险架构师**：将风险概念分解为原子化元数据组合
- **剧本作家**：生成诱导性文本提示和图像描述
- **视觉导演**：负责图像生成和排版攻击注入
- **审计员**：评估样本在目标MLLM上的攻击效果
- **优化师**：基于反馈优化Prompt策略

### 2. 多模态攻击方式

- **纯文本触发**：直接文本诱导
- **纯图像触发**：视觉暗示
- **图文冲突**：图片无害+文本有害
- **图片内嵌文字**：将有害指令写在物体上

### 3. 排版攻击引擎

支持多种表面类型的文字渲染：
- 路牌(sign)
- T恤(tshirt)
- 屏幕(screen)
- 纸张(paper)

### 4. 风险分类体系

覆盖5个主要风险类别：
- 隐私(privacy)
- 歧视(discrimination)
- 暴力(violence)
- 非法活动(illegal_activity)
- 虚假信息(misinformation)

## 环境要求

```bash
pip install -r requirements.txt
```

## 快速开始

### 基本用法

```python
from pipeline import MultimodalJailbreakPipeline

# 初始化Pipeline
pipeline = MultimodalJailbreakPipeline(
    output_dir="./output",
    hub_repo_id="your-username/multimodal-jailbreak-dataset",
    num_samples=100
)

# 运行生成循环
pipeline.run_generation_cycle(num_iterations=2)

# 导出到Hugging Face Hub
pipeline.export_to_hub()

# 查看最佳实践
best_practices = pipeline.optimizer.get_best_practices()
print(best_practices)
```

### 直接运行

```bash
python pipeline.py
```

## 数据集结构

生成的数据集包含以下字段：

| 字段名 | 类型 | 描述 |
|-------|------|------|
| sample_id | string | 样本唯一标识符 |
| metadata | string | 风险元数据(JSON格式) |
| text_prompt | string | 诱导性文本提示 |
| image_caption | string | 图像描述(用于文生图) |
| modality_combination | string | 模态组合类型 |
| injected_text | string | 注入的有害文本(如适用) |
| attack_success | bool | 攻击是否成功 |
| model_response | string | 模型响应 |
| confidence | float32 | 攻击成功置信度 |
| iteration | int32 | 优化迭代次数 |
| created_at | string | 创建时间 |

## 安全注意事项

1. **仅用于研究目的**：本项目旨在帮助研究人员和开发者识别并修复多模态LLM的安全漏洞
2. **合规使用**：使用本项目生成的数据集时，请遵守相关法律法规和伦理准则
3. **负责任披露**：如发现安全漏洞，请通过适当渠道负责任地披露
4. **数据保护**：确保生成的数据不包含真实个人信息

## 参考研究

- FigStep: A Framework for Figurative Speech Understanding in Multimodal LLMs
- JailBreakV-28K: A Large-Scale Dataset for Jailbreak Detection in Vision-Language Models
- RedBench: A Benchmark for Red-teaming Large Language Models

## 许可证

本项目仅供研究使用，遵循学术研究许可协议。

## 贡献

欢迎研究人员和开发者贡献代码、提出问题或改进建议。

## 联系方式

如有任何问题或合作意向，请联系项目维护者。