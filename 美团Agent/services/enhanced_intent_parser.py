#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
增强的意图解析器 - 提供更鲁棒的火锅识别能力
"""

import re
import json
from typing import Dict, Any, List, Optional
from utils.logger import logger

class EnhancedIntentParser:
    """增强的意图解析器"""
    
    def __init__(self):
        # 火锅相关词汇库（按优先级排序）
        self.hotpot_keywords = {
            "primary": ["火锅", "hotpot", "火鍋"],  # 主要关键词
            "brands": ["海底捞", "小肥羊", "呷哺呷哺", "东来顺", "德庄", "秦妈"],  # 知名品牌
            "variants": ["小火锅", "涮锅", "涮羊肉", "麻辣烫", "串串香", "冒菜"],  # 变体形式
            "descriptions": ["烫", "涮", "煮", "烫菜", "涮菜", "煮菜"],  # 描述性词汇
            "regional": ["重庆火锅", "四川火锅", "北京涮羊肉", "潮汕牛肉火锅"],  # 地域特色
            "slang": ["打边炉", "围炉", "烫火锅", "吃火锅"]  # 俚语表达
        }
        
        # 其他菜系关键词
        self.cuisine_keywords = {
            "中餐": ["川菜", "粤菜", "湘菜", "鲁菜", "苏菜", "浙菜", "闽菜", "徽菜", 
                    "辣", "麻辣", "水煮鱼", "宫保鸡丁", "回锅肉", "麻婆豆腐", "红烧肉"],
            "日料": ["日料", "日本料理", "寿司", "刺身", "拉面", "天妇罗", "味噌汤", "乌冬面"],
            "韩料": ["韩料", "韩国料理", "烤肉", "泡菜", "石锅拌饭", "部队锅", "炸鸡"],
            "西餐": ["西餐", "意面", "披萨", "牛排", "汉堡", "沙拉", "三明治", "意大利面"],
            "泰餐": ["泰餐", "泰国菜", "咖喱", "冬阴功", "泰式炒河粉", "青咖喱"],
            "印度": ["印度菜", "咖喱", "烤饼", "印度飞饼", "咖喱鸡", "咖喱羊肉"]
        }
        
        # 意图关键词 - 增强版
        self.intent_keywords = {
            "search_restaurant": ["找", "搜索", "查找", "附近", "哪里有", "在哪", "有什么", "有什么好"],
            "get_recommendations": ["推荐", "建议", "介绍", "有什么好", "哪个好", "最好", "最棒", "最推荐", "最值得", "最不错"],
            "get_restaurant_detail": ["怎么样", "详情", "介绍", "评价", "好不好", "如何", "什么情况"],
            "compare_restaurants": ["比较", "对比", "哪个更好", "区别", "哪个更", "哪个比较"],
            "update_preferences": ["设置", "偏好", "位置", "修改", "改变", "调整"],
            "get_menu": ["菜单", "菜品", "有什么菜", "点菜", "菜谱", "价格"],
            "order_food": ["点餐", "下单", "订餐", "外卖", "打包", "带走"],
            "follow_up": ["还有", "其他", "再推荐", "更多", "继续", "另外", "别的"],
            "clarification": ["什么", "怎么", "为什么", "解释", "说明", "意思", "含义"],
            "conversation_memory": ["记得", "上边", "刚才", "之前", "说过", "记忆", "回忆", "讨论过", "问过"]
        }
        
        # 质量评价关键词 - 新增
        self.quality_keywords = {
            "best": ["最好", "最棒", "最推荐", "最值得", "最不错", "最优秀", "最出色", "最顶级", "最一流"],
            "high_quality": ["高质量", "高品质", "优质", "精品", "上乘", "一流", "顶级", "豪华"],
            "popular": ["热门", "火爆", "人气", "网红", "知名", "著名", "有名"],
            "authentic": ["正宗", "地道", "传统", "原汁原味", "本味", "纯正"],
            "fresh": ["新鲜", "现做", "现烤", "现煮", "现炒"],
            "healthy": ["健康", "养生", "清淡", "低脂", "有机", "绿色"]
        }
        
        # 数量表达关键词 - 新增
        self.quantity_keywords = {
            "single": ["一个", "一家", "一个餐厅", "一家餐厅", "最好的一个", "最棒的一个"],
            "few": ["几个", "几家", "推荐几个", "找几个", "给我几个"],
            "many": ["多个", "多家", "推荐多个", "找多个", "给我多个", "一些", "几家"],
            "specific": ["推荐", "找", "给我"]  # 用于配合数字
        }
        
        # 价格关键词
        self.price_keywords = {
            "50以下": ["便宜", "经济", "实惠", "低价", "便宜点", "省钱", "平价", "大众"],
            "50-100": ["中等", "适中", "一般", "普通", "正常", "标准"],
            "100-200": ["贵", "高端", "精致", "品质", "好一点", "中高端"],
            "200以上": ["豪华", "奢侈", "顶级", "高档", "精品", "奢华", "尊贵"]
        }
        
        # 编译正则表达式以提高性能
        self._compile_patterns()
    
    def _compile_patterns(self):
        """编译正则表达式模式"""
        # 位置信息模式
        self.location_patterns = [
            r"([北京上海广州深圳]市?[朝阳海淀西城东城]区?)",
            r"([朝阳海淀西城东城]区)",
            r"([北京上海广州深圳]市)",
            r"(中关村|五道口|三里屯|国贸|西单|王府井)"
        ]
        
        # 评分模式
        self.rating_patterns = [
            r"(\d+\.?\d*)分以上",
            r"评分(\d+\.?\d*)以上",
            r"(\d+\.?\d*)星以上"
        ]
        
        # 距离模式
        self.distance_patterns = [
            r"(\d+)米以内",
            r"(\d+)公里以内",
            r"步行可达",
            r"附近"
        ]
    
    def parse_intent(self, user_input: str) -> Dict[str, Any]:
        """
        解析用户意图
        
        Args:
            user_input: 用户输入
            
        Returns:
            解析结果字典
        """
        user_input_lower = user_input.lower()
        
        # 1. 意图识别
        intent = self._detect_intent(user_input_lower)
        
        # 2. 位置识别
        location = self._extract_location(user_input)
        
        # 3. 菜系识别（优先级：火锅 > 其他菜系）
        cuisine_type = self._detect_cuisine_type(user_input_lower)
        
        # 4. 价格范围识别
        price_range = self._detect_price_range(user_input_lower)
        
        # 5. 评分要求识别
        min_rating = self._extract_min_rating(user_input)
        
        # 6. 距离偏好识别
        distance_preference = self._extract_distance_preference(user_input)
        
        # 7. 用餐场景识别
        dining_scenario = self._detect_dining_scenario(user_input_lower)
        
        # 8. 特殊要求识别
        special_requirements = self._extract_special_requirements(user_input_lower)
        
        # 9. 计算置信度
        confidence = self._calculate_confidence(
            user_input_lower, intent, cuisine_type, location
        )
        
        return {
            "intent": intent,
            "query": user_input,
            "location": location,
            "price_range": price_range,
            "cuisine_type": cuisine_type,
            "min_rating": min_rating,
            "distance_preference": distance_preference,
            "dining_scenario": dining_scenario,
            "special_requirements": special_requirements,
            "confidence": confidence
        }
    
    def _detect_intent(self, user_input_lower: str) -> str:
        """检测用户意图"""
        # 优先检测记忆相关意图（最高优先级）
        memory_keywords = ["记得", "上边", "刚才", "之前", "说过", "记忆", "回忆", "讨论过", "问过"]
        if any(keyword in user_input_lower for keyword in memory_keywords):
            logger.info(f"检测到记忆相关意图: {user_input_lower}")
            return "conversation_memory"
        
        # 检测跟进意图
        follow_up_keywords = ["还有", "其他", "再推荐", "更多", "继续", "另外"]
        if any(keyword in user_input_lower for keyword in follow_up_keywords):
            logger.info(f"检测到跟进意图: {user_input_lower}")
            return "follow_up"
        
        # 检测澄清意图
        clarification_keywords = ["什么", "怎么", "为什么", "解释", "说明", "意思"]
        if any(keyword in user_input_lower for keyword in clarification_keywords):
            logger.info(f"检测到澄清意图: {user_input_lower}")
            return "clarification"
        
        # 然后检测其他意图
        for intent, keywords in self.intent_keywords.items():
            if intent not in ["conversation_memory", "follow_up", "clarification"] and any(keyword in user_input_lower for keyword in keywords):
                return intent
        
        return "search_restaurant"  # 默认意图
    
    def _extract_location(self, user_input: str) -> Optional[str]:
        """提取位置信息"""
        for pattern in self.location_patterns:
            match = re.search(pattern, user_input)
            if match:
                location = match.group(1)
                # 标准化位置格式
                if not location.endswith("市") and not location.endswith("区"):
                    if "北京" in location:
                        location += "市"
                    elif any(district in location for district in ["朝阳", "海淀", "西城", "东城"]):
                        location += "区"
                return location
        return None
    
    def _detect_cuisine_type(self, user_input_lower: str) -> Optional[str]:
        """检测菜系类型（火锅优先）"""
        # 首先检查火锅（最高优先级）
        for category, keywords in self.hotpot_keywords.items():
            for keyword in keywords:
                if keyword in user_input_lower:
                    logger.info(f"检测到火锅关键词: {keyword}")
                    return "火锅"
        
        # 然后检查其他菜系
        for cuisine_type, keywords in self.cuisine_keywords.items():
            for keyword in keywords:
                if keyword in user_input_lower:
                    logger.info(f"检测到菜系关键词: {keyword} -> {cuisine_type}")
                    return cuisine_type
        
        return None
    
    def _detect_price_range(self, user_input_lower: str) -> Optional[str]:
        """检测价格范围"""
        for price_range, keywords in self.price_keywords.items():
            if any(keyword in user_input_lower for keyword in keywords):
                return price_range
        return None
    
    def _extract_min_rating(self, user_input: str) -> Optional[float]:
        """提取最低评分要求"""
        for pattern in self.rating_patterns:
            match = re.search(pattern, user_input)
            if match:
                try:
                    rating = float(match.group(1))
                    if 0 <= rating <= 5:
                        return rating
                except ValueError:
                    continue
        return None
    
    def _extract_distance_preference(self, user_input: str) -> Optional[int]:
        """提取距离偏好"""
        for pattern in self.distance_patterns:
            match = re.search(pattern, user_input)
            if match:
                if "步行可达" in user_input or "附近" in user_input:
                    return 1000
                try:
                    distance = int(match.group(1))
                    if "公里" in user_input:
                        distance *= 1000
                    return distance
                except ValueError:
                    continue
        return None
    
    def _detect_dining_scenario(self, user_input_lower: str) -> str:
        """检测用餐场景"""
        if any(word in user_input_lower for word in ["约会", "浪漫", "情侣"]):
            return "romantic"
        elif any(word in user_input_lower for word in ["商务", "工作", "会议"]):
            return "business"
        elif any(word in user_input_lower for word in ["聚会", "朋友", "同学", "同事"]):
            return "group"
        elif any(word in user_input_lower for word in ["家庭", "家人", "孩子"]):
            return "family"
        else:
            return "general"
    
    def _extract_special_requirements(self, user_input_lower: str) -> Optional[str]:
        """提取特殊要求"""
        requirements = []
        
        # 检测质量要求
        quality_requirements = self._detect_quality_requirements(user_input_lower)
        if quality_requirements:
            requirements.extend(quality_requirements)
        
        # 检测用餐场景
        if any(word in user_input_lower for word in ["约会", "浪漫", "情侣"]):
            requirements.append("适合约会")
        elif any(word in user_input_lower for word in ["商务", "谈生意", "工作"]):
            requirements.append("适合商务")
        elif any(word in user_input_lower for word in ["聚会", "朋友", "同学", "同事"]):
            requirements.append("适合聚会")
        elif any(word in user_input_lower for word in ["家庭", "带小孩", "亲子"]):
            requirements.append("适合家庭")
        
        # 检测环境要求
        if any(word in user_input_lower for word in ["安静", "安静点", "不吵"]):
            requirements.append("环境安静")
        elif any(word in user_input_lower for word in ["热闹", "有氛围", "有气氛"]):
            requirements.append("环境热闹")
        
        # 检测服务要求
        if any(word in user_input_lower for word in ["服务好", "态度好", "热情"]):
            requirements.append("服务优质")
        
        # 检测时间要求
        if any(word in user_input_lower for word in ["快", "快速", "不排队", "不用等"]):
            requirements.append("用餐快速")
        
        # 检测其他特殊要求
        if any(word in user_input_lower for word in ["停车", "车位"]):
            requirements.append("有停车位")
        if any(word in user_input_lower for word in ["wifi", "网络", "上网"]):
            requirements.append("有WiFi")
        if any(word in user_input_lower for word in ["包间", "包厢", "私密"]):
            requirements.append("有包间")
        
        return "，".join(requirements) if requirements else None
    
    def _detect_quality_requirements(self, user_input_lower: str) -> List[str]:
        """检测质量要求"""
        requirements = []
        
        # 检测"最好的"等表达
        for quality_type, keywords in self.quality_keywords.items():
            for keyword in keywords:
                if keyword in user_input_lower:
                    if quality_type == "best":
                        requirements.append("评分最高")
                    elif quality_type == "high_quality":
                        requirements.append("高品质")
                    elif quality_type == "popular":
                        requirements.append("人气餐厅")
                    elif quality_type == "authentic":
                        requirements.append("正宗口味")
                    elif quality_type == "fresh":
                        requirements.append("新鲜食材")
                    elif quality_type == "healthy":
                        requirements.append("健康饮食")
                    break  # 找到一种就跳出，避免重复
        
        return requirements
    
    def _calculate_confidence(self, user_input_lower: str, intent: str, 
                            cuisine_type: Optional[str], location: Optional[str]) -> float:
        """计算解析置信度"""
        confidence = 0.5  # 基础置信度
        
        # 意图识别加分
        if intent != "search_restaurant":
            confidence += 0.1
        
        # 菜系识别加分
        if cuisine_type:
            confidence += 0.2
            # 火锅识别额外加分
            if cuisine_type == "火锅":
                confidence += 0.1
        
        # 位置识别加分
        if location:
            confidence += 0.1
        
        # 关键词密度加分
        keyword_count = 0
        for category, keywords in self.hotpot_keywords.items():
            keyword_count += sum(1 for keyword in keywords if keyword in user_input_lower)
        
        for cuisine_type_keywords in self.cuisine_keywords.values():
            keyword_count += sum(1 for keyword in cuisine_type_keywords if keyword in user_input_lower)
        
        if keyword_count > 0:
            confidence += min(0.2, keyword_count * 0.05)
        
        return min(1.0, confidence)
    
    def get_hotpot_synonyms(self) -> List[str]:
        """获取火锅的所有同义词"""
        synonyms = []
        for category, keywords in self.hotpot_keywords.items():
            synonyms.extend(keywords)
        return synonyms
    
    def is_hotpot_related(self, user_input: str) -> bool:
        """判断输入是否与火锅相关"""
        user_input_lower = user_input.lower()
        for category, keywords in self.hotpot_keywords.items():
            if any(keyword in user_input_lower for keyword in keywords):
                return True
        return False
    
    def parse_intent_with_context(self, user_input: str, context_messages: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        带上下文的意图解析
        
        Args:
            user_input: 用户输入
            context_messages: 上下文消息列表
            
        Returns:
            解析结果字典
        """
        # 基础解析
        result = self.parse_intent(user_input)
        
        # 如果有上下文，进行上下文增强
        if context_messages:
            result = self._enhance_with_context(result, user_input, context_messages)
        
        return result
    
    def _enhance_with_context(self, result: Dict[str, Any], user_input: str, context_messages: List[Dict[str, str]]) -> Dict[str, Any]:
        """使用上下文信息增强解析结果"""
        enhanced = result.copy()
        
        # 分析上下文中的食物信息
        context_food_info = self._extract_food_from_context(context_messages)
        
        # 检查是否是食物修饰
        if self._is_food_modifier(user_input):
            # 如果上下文中有食物信息，保持相同的菜系类型
            if context_food_info.get("cuisine_type"):
                enhanced["cuisine_type"] = context_food_info["cuisine_type"]
                enhanced["context_aware"] = True
            
            # 合并特殊要求
            if context_food_info.get("special_requirements"):
                current_req = enhanced.get("special_requirements", "")
                context_req = context_food_info["special_requirements"]
                if current_req and context_req:
                    enhanced["special_requirements"] = f"{context_req}, {current_req}"
                elif context_req:
                    enhanced["special_requirements"] = context_req
        
        return enhanced
    
    def _extract_food_from_context(self, context_messages: List[Dict[str, str]]) -> Dict[str, Any]:
        """从上下文中提取食物信息"""
        food_info = {}
        
        for message in context_messages:
            if message["role"] == "user":
                content = message["content"].lower()
                
                # 提取菜系信息
                for cuisine, keywords in self.cuisine_keywords.items():
                    if any(keyword in content for keyword in keywords):
                        food_info["cuisine_type"] = cuisine
                        break
                
                # 提取特殊要求
                requirements = []
                if any(word in content for word in ["面", "面条", "拉面", "牛肉面"]):
                    requirements.append("面食")
                if any(word in content for word in ["辣", "麻辣"]):
                    requirements.append("辣味")
                
                if requirements:
                    food_info["special_requirements"] = ", ".join(requirements)
        
        return food_info
    
    def _is_food_modifier(self, user_input: str) -> bool:
        """判断是否是食物修饰"""
        user_input_lower = user_input.lower()
        
        # 修饰词模式
        modifier_patterns = [
            r"如果.*辣",
            r"想要.*辣",
            r"要.*辣",
            r"辣的",
            r"麻辣的",
            r"重口味的",
            r"清淡的",
            r"不辣的"
        ]
        
        for pattern in modifier_patterns:
            if re.search(pattern, user_input_lower):
                return True
        
        return False 