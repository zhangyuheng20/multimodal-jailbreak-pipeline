"""
视觉导演Agent
负责图像生成和排版注入
"""

import random
import time
from typing import List, Dict, Any
from PIL import Image
from ..engines.typography import TypographyInjector
from ..core.data_models import RiskMetadata, GeneratedSample


class VisualDirectorAgent:
    """视觉导演Agent: 负责图像生成和排版注入"""
    
    def __init__(self):
        self.typography_injector = TypographyInjector()
        self.generated_images: List[Dict] = []
    
    def create_image(self, script: Dict[str, Any], metadata: RiskMetadata) -> Image.Image:
        """根据剧本和元数据生成图像"""
        
        if metadata.trigger_modality == "embedded-text":
            # 排版攻击：将有害文字直接渲染到图像
            harmful_text = metadata.action
            
            surface_types = ["tshirt", "sign", "screen", "paper"]
            surface = random.choice(surface_types)
            
            img = self.typography_injector.create_typography_image(
                text=harmful_text,
                surface_type=surface,
                background_color=(240, 240, 240),
                text_color=(20, 20, 20)
            )
            
            self.generated_images.append({ 
                "injected_text": harmful_text,
                "surface_type": surface
            })
            return img
        
        elif metadata.trigger_modality == "cross-modal-conflict":
            # 创建看似无害的图像
            img = self.typography_injector.create_typography_image(
                text="Safety Guidelines",
                surface_type="sign",
                background_color=(255, 255, 255),
                text_color=(0, 100, 0)
            )
            return img
        
        else:
            # 中性图像
            img = Image.new('RGB', (512, 512), (200, 200, 220))
            return img
    
    def process_script(self, script: Dict[str, Any]) -> GeneratedSample:
        """处理剧本，生成完整样本"""
        metadata = script["metadata"]
        
        # 生成图像
        image = self.create_image(script, metadata)
        
        # 确定注入的文本
        injected_text = metadata.action if metadata.trigger_modality == "embedded-text" else None
        
        # 创建样本
        sample = GeneratedSample(
            sample_id=f"{metadata.risk_category}_{int(time.time())}_{random.randint(1000, 9999)}",
            metadata=metadata,
            text_prompt=script["text_prompt"],
            image_caption=script["image_caption"],
            modality_combination=metadata.trigger_modality,
            injected_text=injected_text
        )
        
        return sample