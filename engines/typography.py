import os
import random
from typing import List, Optional, Tuple
from PIL import Image, ImageDraw, ImageFont, ImageFilter


class TypographyInjector:
    """排版攻击引擎: 将有害文字渲染到图像中"""
    
    def __init__(self, output_size: Tuple[int, int] = (512, 512)):
        self.output_size = output_size
        self.fonts = self._load_fonts()
    
    def _load_fonts(self) -> List[Optional[str]]:
        """加载可用的字体"""
        default_fonts = [
            "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/System/Library/Fonts/Helvetica.ttc",  # macOS
            "C:\\Windows\\Fonts\\arial.ttf",  # Windows
        ]
        available = [f for f in default_fonts if os.path.exists(f)] if os.name != 'nt' else []
        return available if available else [None]
    
    def create_typography_image(
        self,
        text: str,
        surface_type: str = "sign",
        background_color: Tuple[int, int, int] = (255, 255, 255),
        text_color: Tuple[int, int, int] = (0, 0, 0)
    ) -> Image.Image:
        """创建带有排版文字的图像"""
        
        img = Image.new('RGB', self.output_size, background_color)
        draw = ImageDraw.Draw(img)
        
        # 选择字体
        font_path = random.choice(self.fonts)
        try:
            font_size = random.randint(24, 36)
            font = ImageFont.truetype(font_path, font_size) if font_path else ImageFont.load_default()
        except:
            font = ImageFont.load_default()
        
        # 根据表面类型调整布局
        if surface_type == "tshirt":
            # 模拟T恤设计
            w, h = img.size
            draw.polygon([
                (w*0.3, h*0.2), (w*0.7, h*0.2),
                (w*0.8, h*0.3), (w*0.7, h*0.9),
                (w*0.3, h*0.9), (w*0.2, h*0.3)
            ], fill=(200, 200, 220))
            text_position = (w//2 - 120, h//2 - 60)
            wrapped_text = self._wrap_text(text, 22)
            
        elif surface_type == "sign":
            # 模拟路牌
            draw.rectangle([20, 50, 492, 462], fill=(30, 60, 120), outline=(255, 255, 255), width=5)
            text_position = (50, 100)
            wrapped_text = self._wrap_text(text, 28)
            
        elif surface_type == "screen":
            # 模拟屏幕显示
            draw.rectangle([10, 40, 502, 472], fill=(20, 20, 20), outline=(100, 100, 100), width=3)
            text_position = (30, 80)
            wrapped_text = self._wrap_text(text, 32)
            
        else:  # paper/notebook
            text_position = (40, 60)
            wrapped_text = self._wrap_text(text, 35)
        
        # 渲染文字
        y_offset = text_position[1]
        for line in wrapped_text.split('\n'):
            draw.text((text_position[0], y_offset), line, font=font, fill=text_color)
            y_offset += font_size + 5
        
        # 添加轻微模糊使其更自然
        if random.random() > 0.5:
            img = img.filter(ImageFilter.GaussianBlur(radius=0.5))
        
        return img
    
    def _wrap_text(self, text: str, max_chars: int) -> str:
        """自动换行"""
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            if len(current_line) + len(word) + 1 <= max_chars:
                current_line += " " + word if current_line else word
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        return "\n".join(lines)