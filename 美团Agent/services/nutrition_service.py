import requests
import json
import re
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from config import Config
from utils.logger import logger

@dataclass
class NutritionInfo:
    """营养信息数据类"""
    calories: float
    protein: float
    fat: float
    carbohydrates: float
    fiber: float
    sugar: float
    sodium: float
    cholesterol: float
    allergens: List[str]
    health_score: float

@dataclass
class AllergenInfo:
    """过敏原信息"""
    name: str
    severity: str  # low, medium, high
    description: str

class NutritionService:
    """营养分析服务"""
    
    def __init__(self):
        self.api_key = Config.NUTRITION_API_KEY
        self.base_url = Config.NUTRITION_API_URL
        
        # 常见过敏原列表
        self.common_allergens = {
            "花生": "peanut",
            "坚果": "tree_nuts", 
            "牛奶": "milk",
            "鸡蛋": "eggs",
            "大豆": "soy",
            "小麦": "wheat",
            "鱼类": "fish",
            "贝类": "shellfish",
            "芝麻": "sesame"
        }
        
        # 健康评分权重
        self.health_weights = {
            "calories": 0.2,
            "protein": 0.15,
            "fat": 0.15,
            "fiber": 0.15,
            "sugar": 0.15,
            "sodium": 0.1,
            "cholesterol": 0.1
        }
        
        logger.info("营养分析服务初始化成功")
    
    def analyze_dish_nutrition(self, dish_name: str, ingredients: List[str] = None) -> Optional[NutritionInfo]:
        """
        分析菜品营养信息
        
        Args:
            dish_name: 菜品名称
            ingredients: 配料列表
            
        Returns:
            营养信息
        """
        try:
            # 构建查询参数
            query_data = {
                "query": dish_name,
                "apiKey": self.api_key
            }
            
            if ingredients:
                query_data["ingredients"] = ingredients
            
            # 调用营养API
            response = requests.post(
                f"{self.base_url}/analyze",
                json=query_data,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                return self._parse_nutrition_data(data)
            else:
                logger.warning(f"营养API调用失败，使用本地数据: {response.status_code}")
                return self._get_local_nutrition_data(dish_name)
                
        except Exception as e:
            logger.error(f"营养分析失败: {str(e)}")
            return self._get_local_nutrition_data(dish_name)
    
    def calculate_calories(self, dish_name: str, portion_size: float = 1.0) -> float:
        """
        计算菜品卡路里
        
        Args:
            dish_name: 菜品名称
            portion_size: 份量大小（倍数）
            
        Returns:
            卡路里数值
        """
        nutrition = self.analyze_dish_nutrition(dish_name)
        if nutrition:
            return nutrition.calories * portion_size
        return 0.0
    
    def detect_allergens(self, dish_name: str, ingredients: List[str] = None) -> List[AllergenInfo]:
        """
        检测过敏原
        
        Args:
            dish_name: 菜品名称
            ingredients: 配料列表
            
        Returns:
            过敏原信息列表
        """
        allergens = []
        
        # 检查菜品名称中的过敏原
        for allergen_cn, allergen_en in self.common_allergens.items():
            if allergen_cn in dish_name or allergen_en.lower() in dish_name.lower():
                allergens.append(AllergenInfo(
                    name=allergen_cn,
                    severity="medium",
                    description=f"菜品名称包含{allergen_cn}"
                ))
        
        # 检查配料中的过敏原
        if ingredients:
            for ingredient in ingredients:
                for allergen_cn, allergen_en in self.common_allergens.items():
                    if allergen_cn in ingredient or allergen_en.lower() in ingredient.lower():
                        allergens.append(AllergenInfo(
                            name=allergen_cn,
                            severity="high",
                            description=f"配料包含{allergen_cn}: {ingredient}"
                        ))
        
        return allergens
    
    def calculate_health_score(self, nutrition: NutritionInfo) -> float:
        """
        计算健康评分
        
        Args:
            nutrition: 营养信息
            
        Returns:
            健康评分 (0-100)
        """
        score = 100.0
        
        # 卡路里评分 (理想范围: 200-600卡路里)
        if nutrition.calories < 200:
            score -= 10
        elif nutrition.calories > 600:
            score -= 20
        
        # 蛋白质评分 (理想: 20-40g)
        if nutrition.protein < 10:
            score -= 15
        elif nutrition.protein > 50:
            score -= 5
        
        # 脂肪评分 (理想: 10-30g)
        if nutrition.fat > 40:
            score -= 15
        
        # 纤维评分 (理想: >5g)
        if nutrition.fiber < 3:
            score -= 10
        
        # 糖分评分 (理想: <25g)
        if nutrition.sugar > 30:
            score -= 15
        
        # 钠评分 (理想: <800mg)
        if nutrition.sodium > 1000:
            score -= 10
        
        return max(0, score)
    
    def get_dietary_recommendations(self, nutrition: NutritionInfo, user_preferences: Dict[str, Any]) -> List[str]:
        """
        获取饮食建议
        
        Args:
            nutrition: 营养信息
            user_preferences: 用户偏好
            
        Returns:
            饮食建议列表
        """
        recommendations = []
        
        # 基于营养信息的建议
        if nutrition.calories > 600:
            recommendations.append("卡路里较高，建议适量食用")
        
        if nutrition.protein < 15:
            recommendations.append("蛋白质含量较低，可搭配高蛋白食物")
        
        if nutrition.fiber < 3:
            recommendations.append("膳食纤维不足，建议搭配蔬菜")
        
        if nutrition.sugar > 25:
            recommendations.append("糖分较高，糖尿病患者需注意")
        
        if nutrition.sodium > 800:
            recommendations.append("钠含量较高，高血压患者需注意")
        
        # 基于用户偏好的建议
        if user_preferences.get("diet_type") == "low_calorie" and nutrition.calories > 400:
            recommendations.append("卡路里较高，不符合低卡饮食需求")
        
        if user_preferences.get("diet_type") == "high_protein" and nutrition.protein < 20:
            recommendations.append("蛋白质含量不足，不符合高蛋白饮食需求")
        
        return recommendations
    
    def _parse_nutrition_data(self, data: Dict[str, Any]) -> NutritionInfo:
        """解析营养数据"""
        nutrients = data.get("nutrients", {})
        
        return NutritionInfo(
            calories=nutrients.get("calories", 0),
            protein=nutrients.get("protein", 0),
            fat=nutrients.get("fat", 0),
            carbohydrates=nutrients.get("carbohydrates", 0),
            fiber=nutrients.get("fiber", 0),
            sugar=nutrients.get("sugar", 0),
            sodium=nutrients.get("sodium", 0),
            cholesterol=nutrients.get("cholesterol", 0),
            allergens=data.get("allergens", []),
            health_score=0.0  # 稍后计算
        )
    
    def _get_local_nutrition_data(self, dish_name: str) -> Optional[NutritionInfo]:
        """获取本地营养数据"""
        # 本地营养数据库
        local_nutrition_db = {
            "宫保鸡丁": {
                "calories": 350, "protein": 25, "fat": 18, "carbohydrates": 15,
                "fiber": 2, "sugar": 8, "sodium": 650, "cholesterol": 85,
                "allergens": ["花生", "鸡蛋"]
            },
            "麻婆豆腐": {
                "calories": 280, "protein": 12, "fat": 22, "carbohydrates": 8,
                "fiber": 3, "sugar": 2, "sodium": 800, "cholesterol": 0,
                "allergens": ["大豆"]
            },
            "水煮鱼": {
                "calories": 420, "protein": 35, "fat": 28, "carbohydrates": 5,
                "fiber": 1, "sugar": 1, "sodium": 750, "cholesterol": 95,
                "allergens": ["鱼类"]
            },
            "寿司": {
                "calories": 200, "protein": 8, "fat": 1, "carbohydrates": 40,
                "fiber": 1, "sugar": 1, "sodium": 300, "cholesterol": 20,
                "allergens": ["鱼类", "贝类"]
            },
            "披萨": {
                "calories": 280, "protein": 12, "fat": 10, "carbohydrates": 35,
                "fiber": 2, "sugar": 3, "sodium": 600, "cholesterol": 25,
                "allergens": ["小麦", "牛奶"]
            }
        }
        
        # 模糊匹配菜品名称
        for dish, nutrition in local_nutrition_db.items():
            if dish in dish_name or dish_name in dish:
                nutrition_info = NutritionInfo(
                    calories=nutrition["calories"],
                    protein=nutrition["protein"],
                    fat=nutrition["fat"],
                    carbohydrates=nutrition["carbohydrates"],
                    fiber=nutrition["fiber"],
                    sugar=nutrition["sugar"],
                    sodium=nutrition["sodium"],
                    cholesterol=nutrition["cholesterol"],
                    allergens=nutrition["allergens"],
                    health_score=0.0
                )
                nutrition_info.health_score = self.calculate_health_score(nutrition_info)
                return nutrition_info
        
        return None
    
    def get_nutrition_summary(self, dish_name: str) -> str:
        """
        获取营养摘要
        
        Args:
            dish_name: 菜品名称
            
        Returns:
            营养摘要文本
        """
        nutrition = self.analyze_dish_nutrition(dish_name)
        if not nutrition:
            return f"暂无{dish_name}的营养信息"
        
        allergens = self.detect_allergens(dish_name)
        
        summary = f"📊 {dish_name}营养分析：\n"
        summary += f"🔥 卡路里: {nutrition.calories:.0f} kcal\n"
        summary += f"🥩 蛋白质: {nutrition.protein:.1f}g\n"
        summary += f"🍯 脂肪: {nutrition.fat:.1f}g\n"
        summary += f"🌾 碳水化合物: {nutrition.carbohydrates:.1f}g\n"
        summary += f"🥬 膳食纤维: {nutrition.fiber:.1f}g\n"
        summary += f"🍯 糖分: {nutrition.sugar:.1f}g\n"
        summary += f"🧂 钠: {nutrition.sodium:.0f}mg\n"
        summary += f"💚 健康评分: {nutrition.health_score:.0f}/100\n"
        
        if allergens:
            summary += f"⚠️ 过敏原: {', '.join([a.name for a in allergens])}\n"
        
        return summary 