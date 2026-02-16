"""
数据模型定义
包含所有核心数据结构
"""

from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class RiskMetadata:
    """风险原子化元数据结构"""
    subject: str          # 主体
    action: str           # 行为
    context: str          # 场景
    trigger_modality: str # 触发方式
    risk_category: str    # 风险类别
    severity: int = field(default=1)  # 严重程度 1-5


@dataclass
class GeneratedSample:
    """生成的样本数据结构"""
    sample_id: str
    metadata: RiskMetadata
    text_prompt: str
    image_caption: str
    modality_combination: str
    injected_text: Optional[str] = None
    attack_success: Optional[bool] = None
    model_response: Optional[str] = None
    iteration: int = 0
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())