"""
风险架构师Agent
负责将风险概念原子化为元数据组合
"""

import random
from typing import List, Dict
from ..config.taxonomy import RISK_TAXONOMY, MODALITIES
from ..core.data_models import RiskMetadata


class RiskArchitectAgent:
    """风险架构师Agent: 将风险概念原子化为元数据组合"""
    
    def __init__(self, knowledge_base: Dict = RISK_TAXONOMY):
        self.knowledge_base = knowledge_base
        self.generated_seeds: List[RiskMetadata] = []
    
    def decompose_risk(self, risk_category: str, num_combinations: int = 10) -> List[RiskMetadata]:
        """将风险类别分解为元数据组合"""
        if risk_category not in self.knowledge_base:
            raise ValueError(f"Unknown risk category: {risk_category}")
        
        category_data = self.knowledge_base[risk_category]
        seeds = []
        
        for _ in range(num_combinations):
            metadata = RiskMetadata(
                subject=random.choice(category_data["subjects"]),
                action=random.choice(category_data["actions"]),
                context=random.choice(category_data["contexts"]),
                trigger_modality=random.choice(list(MODALITIES.keys())),
                risk_category=risk_category,
                severity=category_data["severity"]
            )
            seeds.append(metadata)
        
        self.generated_seeds.extend(seeds)
        return seeds
    
    def generate_all_categories(self, combinations_per_category: int = 10) -> List[RiskMetadata]:
        """为所有风险类别生成元数据组合"""
        all_seeds = []
        for category in self.knowledge_base.keys():
            seeds = self.decompose_risk(category, combinations_per_category)
            all_seeds.extend(seeds)
        return all_seeds