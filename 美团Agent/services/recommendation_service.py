import math
import random
from typing import List, Dict, Any, Optional
from datetime import datetime, time
from models.data_models import Restaurant, CuisineType, PriceRange
from data.comprehensive_restaurant_database import get_restaurants_by_district_comprehensive, get_restaurants_by_cuisine_comprehensive, get_restaurants_by_keyword_comprehensive, get_comprehensive_restaurants
from services.location_service import LocationService
from utils.logger import logger
from config import Config

class RecommendationService:
    """智能推荐服务"""
    
    def __init__(self):
        self.location_service = LocationService()
        
        # 使用配置文件中的推荐权重
        self.weights = Config.RECOMMENDATION_WEIGHTS
        
        # 时间段偏好
        self.time_preferences = {
            "breakfast": (time(6, 0), time(10, 0)),
            "lunch": (time(11, 0), time(14, 0)),
            "dinner": (time(17, 0), time(21, 0)),
            "late_night": (time(21, 0), time(6, 0))
        }
    
    def get_smart_recommendations(self, 
                                user_input: str,
                                location: str,
                                user_preferences: Dict[str, Any] = None,
                                limit: int = 10) -> List[Dict[str, Any]]:
        """
        智能推荐餐厅
        
        Args:
            user_input: 用户输入
            location: 位置信息
            user_preferences: 用户偏好
            limit: 推荐数量
            
        Returns:
            推荐餐厅列表
        """
        try:
            # 解析位置信息
            location_info = self.location_service.get_location_info(location)
            district = location_info.get("district")
            
            # 判断用户是否明确指定了区域
            # 检查用户输入中是否包含明确的区域信息
            user_specified_district = self._check_user_specified_district(user_input, location)
            
            # 如果用户明确指定了区域，使用该区域；否则使用所有区域
            if user_specified_district:
                logger.info(f"用户明确指定了区域: {user_specified_district}")
                district_restaurants = get_restaurants_by_district_comprehensive(user_specified_district)
                search_scope = user_specified_district
            else:
                logger.info("用户没有明确指定区域，搜索所有区域")
                # 获取所有餐厅数据
                district_restaurants = get_comprehensive_restaurants()
                search_scope = "所有区域"
            
            # 如果没有找到餐厅数据，返回空列表
            if not district_restaurants:
                logger.warning(f"在{search_scope}没有找到餐厅数据")
                return []
            
            # 解析用户意图和偏好
            intent_analysis = self._analyze_user_intent(user_input)
            
            # 检查用户是否要求推荐"一个"餐厅
            recommended_limit = self._determine_recommendation_limit(user_input, limit)
            
            # 应用过滤条件
            filtered_restaurants = self._apply_filters(
                district_restaurants, intent_analysis, user_preferences
            )
            
            # 如果没有过滤后的餐厅，尝试提供替代推荐
            if not filtered_restaurants:
                logger.info(f"没有找到符合过滤条件的餐厅，尝试提供替代推荐")
                # 尝试放宽过滤条件
                alternative_restaurants = self._get_alternative_recommendations(
                    district_restaurants, intent_analysis, user_preferences
                )
                if alternative_restaurants:
                    filtered_restaurants = alternative_restaurants
                else:
                    return []
            
            # 计算推荐分数
            scored_restaurants = self._calculate_recommendation_scores(
                filtered_restaurants, intent_analysis, user_preferences, location_info
            )
            
            # 排序并返回推荐结果
            scored_restaurants.sort(key=lambda x: x["score"], reverse=True)
            
            # 添加推荐理由并去重
            recommendations = []
            seen_restaurant_ids = set()
            
            for i, restaurant in enumerate(scored_restaurants[:recommended_limit]):
                restaurant_id = restaurant["restaurant"].get("id")
                
                # 如果餐厅ID已经存在，跳过
                if restaurant_id in seen_restaurant_ids:
                    continue
                
                seen_restaurant_ids.add(restaurant_id)
                
                recommendation = restaurant["restaurant"].copy()
                # 判断是否为替代推荐
                is_alternative = (len(filtered_restaurants) != len(district_restaurants) and 
                                restaurant["restaurant"].get("cuisine_type") != intent_analysis.get("cuisine_type"))
                
                recommendation["recommendation_reason"] = self._generate_recommendation_reason(
                    restaurant, intent_analysis, location_info, len(recommendations) + 1, is_alternative
                )
                recommendation["score"] = restaurant["score"]
                recommendations.append(recommendation)
            
            logger.info(f"生成了 {len(recommendations)} 个智能推荐")
            return recommendations
            
        except Exception as e:
            logger.error(f"智能推荐失败: {str(e)}")
            return []
    
    def _determine_recommendation_limit(self, user_input: str, default_limit: int) -> int:
        """
        根据用户输入确定推荐数量
        
        Args:
            user_input: 用户输入
            default_limit: 默认推荐数量
            
        Returns:
            推荐数量
        """
        user_input_lower = user_input.lower()
        
        # 检查是否要求推荐"一个"餐厅
        single_restaurant_keywords = [
            "一个", "一家", "一个餐厅", "一家餐厅", "最好的一个", "最棒的一个",
            "推荐一个", "找一个", "给我一个", "推荐一家", "找一家"
        ]
        
        if any(keyword in user_input_lower for keyword in single_restaurant_keywords):
            logger.info(f"用户要求推荐一个餐厅: {user_input}")
            return 1
        
        # 检查是否要求推荐特定数量
        import re
        number_patterns = [
            r"推荐(\d+)个",
            r"找(\d+)个", 
            r"给我(\d+)个",
            r"推荐(\d+)家",
            r"找(\d+)家",
            r"给我(\d+)家"
        ]
        
        for pattern in number_patterns:
            match = re.search(pattern, user_input_lower)
            if match:
                try:
                    number = int(match.group(1))
                    if 1 <= number <= 20:  # 限制最大推荐数量
                        logger.info(f"用户要求推荐 {number} 个餐厅: {user_input}")
                        return number
                except ValueError:
                    continue
        
        # 检查是否要求推荐"几个"餐厅
        few_keywords = ["几个", "几家", "推荐几个", "找几个", "给我几个"]
        if any(keyword in user_input_lower for keyword in few_keywords):
            logger.info(f"用户要求推荐几个餐厅: {user_input}")
            return 3  # 默认推荐3个
        
        # 检查是否要求推荐"多个"餐厅
        many_keywords = ["多个", "多家", "推荐多个", "找多个", "给我多个", "一些", "几家"]
        if any(keyword in user_input_lower for keyword in many_keywords):
            logger.info(f"用户要求推荐多个餐厅: {user_input}")
            return 5  # 默认推荐5个
        
        # 默认返回原始限制
        return default_limit
    
    def _check_user_specified_district(self, user_input: str, location: str) -> Optional[str]:
        """
        检查用户是否明确指定了区域
        
        Args:
            user_input: 用户输入
            location: 位置信息
            
        Returns:
            如果用户明确指定了区域，返回区域名称；否则返回None
        """
        # 检查用户输入中是否包含区域信息
        specified_district = self.location_service.identify_district(user_input)
        if specified_district:
            logger.info(f"从用户输入中识别到区域: {specified_district}")
            return specified_district
        
        # 检查位置信息中是否包含明确的区域
        # 只有当位置不是默认的"北京市"或"北京"时，才认为用户可能指定了区域
        if location and location not in ["北京市", "北京", "北京市朝阳区"]:
            location_district = self.location_service.identify_district(location)
            if location_district:
                logger.info(f"从位置信息中识别到区域: {location_district}")
                return location_district
        
        logger.info("用户没有明确指定区域")
        return None
    
    def _analyze_user_intent(self, user_input: str) -> Dict[str, Any]:
        """
        分析用户意图
        
        Args:
            user_input: 用户输入
            
        Returns:
            意图分析结果
        """
        user_input_lower = user_input.lower()
        
        # 菜系偏好
        cuisine_preferences = []
        
        # 质量要求识别 - 新增
        quality_requirements = []
        quality_keywords = {
            "best": ["最好", "最棒", "最推荐", "最值得", "最不错", "最优秀", "最出色", "最顶级", "最一流"],
            "high_quality": ["高质量", "高品质", "优质", "精品", "上乘", "一流", "顶级", "豪华"],
            "popular": ["热门", "火爆", "人气", "网红", "知名", "著名", "有名"],
            "authentic": ["正宗", "地道", "传统", "原汁原味", "本味", "纯正"],
            "fresh": ["新鲜", "现做", "现烤", "现煮", "现炒"],
            "healthy": ["健康", "养生", "清淡", "低脂", "有机", "绿色"]
        }
        
        # 检测质量要求
        for quality_type, keywords in quality_keywords.items():
            for keyword in keywords:
                if keyword in user_input_lower:
                    if quality_type == "best":
                        quality_requirements.append("评分最高")
                    elif quality_type == "high_quality":
                        quality_requirements.append("高品质")
                    elif quality_type == "popular":
                        quality_requirements.append("人气餐厅")
                    elif quality_type == "authentic":
                        quality_requirements.append("正宗口味")
                    elif quality_type == "fresh":
                        quality_requirements.append("新鲜食材")
                    elif quality_type == "healthy":
                        quality_requirements.append("健康饮食")
                    logger.info(f"检测到质量要求: {quality_type} - {keyword}")
                    break
        
        # 具体餐厅名称识别（最高优先级）
        specific_restaurant_names = []
        restaurant_keywords = [
            "海底捞", "小肥羊", "呷哺呷哺", "东来顺", "德庄", "秦妈",
            "川味小厨", "寿司の屋", "国贸烤鸭店", "望京韩式烤肉",
            "中关村火锅城", "五道口海底捞", "清华园小火锅"
        ]
        
        # 面食类关键词识别
        noodle_keywords = [
            "面食", "面条", "拉面", "油泼面", "炸酱面", "刀削面", "阳春面",
            "担担面", "热干面", "牛肉面", "羊肉面", "鸡汤面", "海鲜面",
            "拌面", "炒面", "汤面", "凉面", "臊子面", "biangbiang面"
        ]
        
        # 检查是否包含面食关键词
        has_noodle_keywords = any(keyword in user_input for keyword in noodle_keywords)
        if has_noodle_keywords:
            logger.info(f"检测到面食关键词: {[k for k in noodle_keywords if k in user_input]}")
        
        for restaurant_name in restaurant_keywords:
            if restaurant_name in user_input:
                specific_restaurant_names.append(restaurant_name)
                logger.info(f"检测到具体餐厅名称: {restaurant_name}")
        
        # 火锅识别（优先级最高）
        if any(word in user_input_lower for word in ["火锅", "海底捞", "小火锅", "涮锅"]):
            cuisine_preferences.append(CuisineType.HOTPOT)
        # 中国菜系识别
        elif any(word in user_input_lower for word in ["川菜", "四川菜", "辣", "麻辣", "水煮鱼", "宫保鸡丁", "回锅肉", "麻婆豆腐", "川式", "四川"]):
            cuisine_preferences.append(CuisineType.SICHUAN)
        
        # 中餐面食识别（优先级较高）
        if any(word in user_input_lower for word in ["油泼面", "炸酱面", "刀削面", "阳春面", "担担面", "热干面", "牛肉面", "羊肉面", "臊子面", "biangbiang面", "面食", "面条"]):
            cuisine_preferences.append(CuisineType.CHINESE)
        if any(word in user_input_lower for word in ["粤菜", "广东菜", "早茶", "点心", "烧鹅", "奶茶", "菠萝包", "粤式", "广东"]):
            cuisine_preferences.append(CuisineType.CANTONESE)
        if any(word in user_input_lower for word in ["鲁菜", "山东菜", "糖醋里脊", "九转大肠", "德州扒鸡", "鲁式", "山东"]):
            cuisine_preferences.append(CuisineType.SHANDONG)
        if any(word in user_input_lower for word in ["苏菜", "江苏菜", "松鼠桂鱼", "清炖狮子头", "大煮干丝", "苏式", "江苏"]):
            cuisine_preferences.append(CuisineType.JIANGSU)
        if any(word in user_input_lower for word in ["浙菜", "浙江菜", "西湖醋鱼", "龙井虾仁", "东坡肉", "浙式", "浙江"]):
            cuisine_preferences.append(CuisineType.ZHEJIANG)
        if any(word in user_input_lower for word in ["闽菜", "福建菜", "佛跳墙", "荔枝肉", "红糟鸡", "闽式", "福建"]):
            cuisine_preferences.append(CuisineType.FUJIAN)
        if any(word in user_input_lower for word in ["湘菜", "湖南菜", "剁椒鱼头", "农家小炒肉", "臭豆腐", "湘式", "湖南"]):
            cuisine_preferences.append(CuisineType.HUNAN)
        if any(word in user_input_lower for word in ["徽菜", "安徽菜", "臭鳜鱼", "毛豆腐", "徽州烧饼", "徽式", "安徽"]):
            cuisine_preferences.append(CuisineType.ANHUI)
        if any(word in user_input_lower for word in ["京菜", "北京菜", "烤鸭", "炸酱面", "豆汁", "京式", "北京"]):
            cuisine_preferences.append(CuisineType.BEIJING)
        if any(word in user_input_lower for word in ["东北菜", "锅包肉", "地三鲜", "小鸡炖蘑菇", "东北", "东三省"]):
            cuisine_preferences.append(CuisineType.DONGBAI)
        if any(word in user_input_lower for word in ["新疆菜", "大盘鸡", "烤羊肉串", "手抓饭", "新疆", "维吾尔"]):
            cuisine_preferences.append(CuisineType.XINJIANG)
        if any(word in user_input_lower for word in ["云南菜", "过桥米线", "汽锅鸡", "鲜花饼", "云南", "滇菜"]):
            cuisine_preferences.append(CuisineType.YUNNAN)
        if any(word in user_input_lower for word in ["藏餐", "西藏菜", "酥油茶", "青稞酒", "牦牛肉", "藏式", "西藏"]):
            cuisine_preferences.append(CuisineType.TIBETAN)
        
        # 国际菜系识别
        if any(word in user_input_lower for word in ["日料", "日本料理", "寿司", "刺身", "烧肉", "和牛", "拉面", "天妇罗", "日本"]):
            cuisine_preferences.append(CuisineType.JAPANESE)
        if any(word in user_input_lower for word in ["韩料", "韩国料理", "烤肉", "泡菜", "五花肉", "牛小排", "韩式", "韩国"]):
            cuisine_preferences.append(CuisineType.KOREAN)
        if any(word in user_input_lower for word in ["泰餐", "泰国菜", "咖喱", "冬阴功", "泰式", "泰国"]):
            cuisine_preferences.append(CuisineType.THAI)
        if any(word in user_input_lower for word in ["越餐", "越南菜", "河粉", "春卷", "越南", "越式"]):
            cuisine_preferences.append(CuisineType.VIETNAMESE)
        if any(word in user_input_lower for word in ["印度餐", "印度菜", "咖喱", "烤饼", "印度", "印式"]):
            cuisine_preferences.append(CuisineType.INDIAN)
        if any(word in user_input_lower for word in ["意餐", "意大利菜", "披萨", "意面", "提拉米苏", "意式", "意大利"]):
            cuisine_preferences.append(CuisineType.ITALIAN)
        if any(word in user_input_lower for word in ["法餐", "法国菜", "鹅肝", "蜗牛", "红酒", "法式", "法国"]):
            cuisine_preferences.append(CuisineType.FRENCH)
        if any(word in user_input_lower for word in ["美餐", "美国菜", "汉堡", "薯条", "炸鸡", "美式", "美国"]):
            cuisine_preferences.append(CuisineType.AMERICAN)
        if any(word in user_input_lower for word in ["墨餐", "墨西哥菜", "塔可", "玉米卷", "辣椒", "墨式", "墨西哥"]):
            cuisine_preferences.append(CuisineType.MEXICAN)
        if any(word in user_input_lower for word in ["俄餐", "俄罗斯菜", "红菜汤", "鱼子酱", "伏特加", "俄式", "俄罗斯"]):
            cuisine_preferences.append(CuisineType.RUSSIAN)
        if any(word in user_input_lower for word in ["土耳其餐", "土耳其菜", "烤肉", "烤饼", "咖啡", "土式", "土耳其"]):
            cuisine_preferences.append(CuisineType.TURKISH)
        if any(word in user_input_lower for word in ["黎巴嫩餐", "黎巴嫩菜", "烤肉", "鹰嘴豆泥", "皮塔饼", "黎式", "黎巴嫩"]):
            cuisine_preferences.append(CuisineType.LEBANESE)
        if any(word in user_input_lower for word in ["希腊餐", "希腊菜", "沙拉", "烤肉", "橄榄", "希式", "希腊"]):
            cuisine_preferences.append(CuisineType.GREEK)
        if any(word in user_input_lower for word in ["西班牙餐", "西班牙菜", "海鲜饭", "火腿", "桑格利亚", "西式", "西班牙"]):
            cuisine_preferences.append(CuisineType.SPANISH)
        if any(word in user_input_lower for word in ["德餐", "德国菜", "香肠", "啤酒", "猪肘", "德式", "德国"]):
            cuisine_preferences.append(CuisineType.GERMAN)
        
        # 通用中餐识别
        if any(word in user_input_lower for word in ["中餐", "家常菜", "传统"]) and not cuisine_preferences:
            cuisine_preferences.append(CuisineType.CHINESE)
        
        # 价格偏好
        price_preference = None
        if any(word in user_input_lower for word in ["便宜", "经济", "实惠", "50以下"]):
            price_preference = PriceRange.BUDGET
        elif any(word in user_input_lower for word in ["中等", "适中", "50-100"]):
            price_preference = PriceRange.MODERATE
        elif any(word in user_input_lower for word in ["贵", "高端", "100-200"]):
            price_preference = PriceRange.EXPENSIVE
        elif any(word in user_input_lower for word in ["豪华", "奢侈", "200以上"]):
            price_preference = PriceRange.LUXURY
        
        # 评分要求
        min_rating = 4.0
        if any(word in user_input_lower for word in ["高分", "评分高", "4.5以上"]):
            min_rating = 4.5
        elif any(word in user_input_lower for word in ["评分", "4.0以上"]):
            min_rating = 4.0
        
        # 距离偏好
        distance_preference = 5000
        if any(word in user_input_lower for word in ["附近", "步行", "很近"]):
            distance_preference = 1000
        elif any(word in user_input_lower for word in ["远一点", "远一些"]):
            distance_preference = 10000
        
        # 用餐场景
        dining_scenario = "general"
        if any(word in user_input_lower for word in ["约会", "浪漫", "情侣"]):
            dining_scenario = "romantic"
        elif any(word in user_input_lower for word in ["商务", "工作", "会议"]):
            dining_scenario = "business"
        elif any(word in user_input_lower for word in ["聚会", "朋友", "同学", "同事"]):
            dining_scenario = "group"
        elif any(word in user_input_lower for word in ["家庭", "家人", "孩子"]):
            dining_scenario = "family"
        
        # 特殊要求
        special_requirements = []
        
        # 口味偏好（高优先级）
        if any(word in user_input_lower for word in ["辣", "麻辣", "重口味", "香辣", "酸辣"]):
            special_requirements.append("辣味")
        if any(word in user_input_lower for word in ["清淡", "不辣", "微辣"]):
            special_requirements.append("清淡口味")
        if any(word in user_input_lower for word in ["酸", "酸辣", "醋"]):
            special_requirements.append("酸味")
        if any(word in user_input_lower for word in ["甜", "甜味", "糖"]):
            special_requirements.append("甜味")
        
        # 其他要求
        if any(word in user_input_lower for word in ["无烟", "禁烟"]):
            special_requirements.append("无烟区")
        if any(word in user_input_lower for word in ["停车", "车位"]):
            special_requirements.append("停车方便")
        if any(word in user_input_lower for word in ["wifi", "网络"]):
            special_requirements.append("有WiFi")
        if any(word in user_input_lower for word in ["包间", "包厢"]):
            special_requirements.append("需要包间")
        if any(word in user_input_lower for word in ["素食", "素菜"]):
            special_requirements.append("素食友好")
        
        # 将质量要求添加到特殊要求中
        special_requirements.extend(quality_requirements)
        
        # 提取关键词
        keywords = self._extract_keywords(user_input)
        
        return {
            "cuisine_preferences": cuisine_preferences,
            "specific_restaurant_names": specific_restaurant_names,
            "price_preference": price_preference,
            "min_rating": min_rating,
            "distance_preference": distance_preference,
            "dining_scenario": dining_scenario,
            "special_requirements": special_requirements,
            "keywords": keywords,
            "has_noodle_keywords": has_noodle_keywords,
            "quality_requirements": quality_requirements  # 新增：单独返回质量要求
        }
    
    def _extract_keywords(self, user_input: str) -> List[str]:
        """提取关键词"""
        keywords = []
        common_keywords = [
            "好吃", "美味", "推荐", "特色", "招牌", "人气", "网红",
            "老字号", "传统", "创新", "健康", "有机", "素食",
            "快速", "便捷", "外卖", "堂食", "包间", "露台",
            "火锅", "烤肉", "烧烤", "麻辣", "川菜"
        ]
        
        for keyword in common_keywords:
            if keyword in user_input:
                keywords.append(keyword)
        
        return keywords
    
    def _apply_filters(self, 
                      restaurants: List[Dict[str, Any]], 
                      intent_analysis: Dict[str, Any],
                      user_preferences: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """
        应用过滤条件
        
        Args:
            restaurants: 餐厅列表
            intent_analysis: 意图分析结果
            user_preferences: 用户偏好
            
        Returns:
            过滤后的餐厅列表
        """
        filtered_restaurants = []
        keywords = intent_analysis.get("keywords", [])
        
        for restaurant in restaurants:
            try:
                # 评分过滤
                if restaurant.get("overall_rating", 0) < intent_analysis.get("min_rating", 4.0):
                    continue
                
                # 距离过滤
                if restaurant.get("distance", 0) > intent_analysis.get("distance_preference", 5000):
                    continue
                
                # 价格过滤
                if intent_analysis.get("price_preference") and restaurant.get("price_range") != intent_analysis["price_preference"]:
                    continue
                
                # 菜系过滤
                if intent_analysis.get("cuisine_preferences") and restaurant.get("cuisine_type") not in intent_analysis["cuisine_preferences"]:
                    continue
                
                # 具体餐厅名称过滤（最高优先级）
                specific_restaurant_names = intent_analysis.get("specific_restaurant_names", [])
                if specific_restaurant_names:
                    restaurant_name = restaurant.get("name", "")
                    has_name_match = False
                    for target_name in specific_restaurant_names:
                        if target_name in restaurant_name:
                            has_name_match = True
                            break
                    
                    # 如果指定了具体餐厅名称但没有匹配，跳过这个餐厅
                    if not has_name_match:
                        continue
                
                # 面食类餐厅过滤（高优先级）
                has_noodle_keywords = intent_analysis.get("has_noodle_keywords", False)
                special_requirements = intent_analysis.get("special_requirements", "")
                has_noodle_requirement = has_noodle_keywords or (special_requirements and "面食" in special_requirements)
                
                if has_noodle_requirement:
                    restaurant_tags = restaurant.get("tags", [])
                    restaurant_desc = restaurant.get("description", "").lower()
                    restaurant_name = restaurant.get("name", "").lower()
                    cuisine_type = restaurant.get("cuisine_type", "")
                    
                    # 检查餐厅是否提供面食
                    noodle_indicators = ["面", "拉面", "面条", "面食", "面馆", "面店"]
                    has_noodle_service = any(indicator in restaurant_name for indicator in noodle_indicators) or \
                                       any(indicator in restaurant_desc for indicator in noodle_indicators) or \
                                       any(indicator in restaurant_tags for indicator in noodle_indicators)
                    
                    # 如果用户想要面食但餐厅不提供面食，跳过这个餐厅
                    if not has_noodle_service:
                        continue
                    
                    # 如果用户要求中餐面食，优先考虑中餐餐厅
                    cuisine_preferences = intent_analysis.get("cuisine_preferences", [])
                    if cuisine_preferences and CuisineType.CHINESE in cuisine_preferences and cuisine_type != "中餐":
                        # 给非中餐餐厅添加标记，降低优先级但不完全排除
                        restaurant["cuisine_match"] = False
                    else:
                        restaurant["cuisine_match"] = True
                
                # 关键词过滤 - 如果有特定关键词，必须匹配标签或描述
                if keywords:
                    restaurant_tags = restaurant.get("tags", [])
                    restaurant_desc = restaurant.get("description", "").lower()
                    restaurant_name = restaurant.get("name", "").lower()
                    
                    # 检查是否有匹配的关键词
                    has_keyword_match = False
                    for keyword in keywords:
                        if (keyword in restaurant_tags or 
                            keyword in restaurant_desc or 
                            keyword in restaurant_name):
                            has_keyword_match = True
                            break
                    
                    # 如果没有关键词匹配，跳过这个餐厅
                    if not has_keyword_match:
                        continue
                
                # 口味偏好过滤 - 如果用户要求辣味，优先推荐有辣味特色的餐厅
                if intent_analysis.get("special_requirements") and "辣味" in intent_analysis["special_requirements"]:
                    restaurant_tags = restaurant.get("tags", [])
                    restaurant_desc = restaurant.get("description", "").lower()
                    restaurant_name = restaurant.get("name", "").lower()
                    
                    # 检查餐厅是否有辣味特色
                    spicy_indicators = ["辣", "麻辣", "川菜", "湘菜", "火锅", "重口味"]
                    has_spicy_feature = any(indicator in restaurant_name for indicator in spicy_indicators) or \
                                      any(indicator in restaurant_desc for indicator in spicy_indicators) or \
                                      any(indicator in restaurant_tags for indicator in spicy_indicators)
                    
                    # 如果用户要求辣味但餐厅没有辣味特色，降低优先级但不完全排除
                    if not has_spicy_feature:
                        # 给餐厅添加一个标记，表示口味匹配度较低
                        restaurant["spicy_match"] = False
                    else:
                        restaurant["spicy_match"] = True
                
                # 营业状态过滤
                if not restaurant.get("is_open", True):
                    continue
                
                filtered_restaurants.append(restaurant)
                
            except Exception as e:
                logger.warning(f"过滤餐厅时出错: {str(e)}, 餐厅: {restaurant.get('name', '未知')}")
                continue
        
        return filtered_restaurants
    
    def _calculate_recommendation_scores(self,
                                       restaurants: List[Dict[str, Any]],
                                       intent_analysis: Dict[str, Any],
                                       user_preferences: Dict[str, Any],
                                       location_info: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        计算推荐分数
        
        Args:
            restaurants: 餐厅列表
            intent_analysis: 意图分析结果
            user_preferences: 用户偏好
            location_info: 位置信息
            
        Returns:
            带分数的餐厅列表
        """
        scored_restaurants = []
        
        for restaurant in restaurants:
            try:
                score = 0.0
                
                # 获取餐厅基本信息（确保变量始终可用）
                restaurant_name = restaurant.get("name", "").lower()
                restaurant_tags = restaurant.get("tags", [])
                restaurant_desc = restaurant.get("description", "").lower()
                
                # 评分分数
                rating = restaurant.get("overall_rating", 0)
                rating_score = rating / 5.0
                score += rating_score * self.weights.get("rating", 0.25)
                
                # 距离分数（距离越近分数越高）
                distance = restaurant.get("distance", 5000)
                max_distance = intent_analysis.get("distance_preference", 5000)
                if max_distance > 0:
                    distance_score = 1.0 - (distance / max_distance)
                    score += distance_score * self.weights.get("distance", 0.2)
                
                # 价格匹配分数
                if intent_analysis.get("price_preference") and restaurant.get("price_range"):
                    price_match_score = 1.0 if restaurant["price_range"] == intent_analysis["price_preference"] else 0.0
                    score += price_match_score * self.weights.get("price_match", 0.15)
                
                # 菜系匹配分数
                if intent_analysis.get("cuisine_preferences") and restaurant.get("cuisine_type"):
                    cuisine_match_score = 1.0 if restaurant["cuisine_type"] in intent_analysis["cuisine_preferences"] else 0.0
                    score += cuisine_match_score * self.weights.get("cuisine_match", 0.25)
                
                # 人气分数（基于评分和评价数量）
                popularity_score = rating / 5.0
                score += popularity_score * self.weights.get("popularity", 0.1)
                
                # 场景适配分数
                scenario_bonus = self._calculate_scenario_bonus(restaurant, intent_analysis.get("dining_scenario", "general"))
                score += scenario_bonus
                
                # 具体餐厅名称匹配分数（最高优先级）
                specific_restaurant_names = intent_analysis.get("specific_restaurant_names", [])
                if specific_restaurant_names:
                    for target_name in specific_restaurant_names:
                        if target_name in restaurant.get("name", ""):
                            # 具体餐厅名称匹配给予很高的分数加成
                            score += 2.0  # 大幅提高分数
                            logger.info(f"餐厅名称匹配: {restaurant.get('name', '')} 匹配 {target_name}")
                            break
                
                # 面食类餐厅匹配分数（高优先级）
                has_noodle_keywords = intent_analysis.get("has_noodle_keywords", False)
                special_requirements = intent_analysis.get("special_requirements", "")
                has_noodle_requirement = has_noodle_keywords or (special_requirements and "面食" in special_requirements)
                
                if has_noodle_requirement:
                    # 检查餐厅是否提供面食
                    noodle_indicators = ["面", "拉面", "面条", "面食", "面馆", "面店"]
                    has_noodle_service = any(indicator in restaurant_name for indicator in noodle_indicators) or \
                                       any(indicator in restaurant_desc for indicator in noodle_indicators) or \
                                       any(indicator in restaurant_tags for indicator in noodle_indicators)
                    
                    if has_noodle_service:
                        # 面食类餐厅给予较高的分数加成
                        score += 1.5  # 提高分数
                        logger.info(f"面食类餐厅匹配: {restaurant.get('name', '')}")
                        
                        # 菜系匹配分数（中餐面食优先）
                        cuisine_match = restaurant.get("cuisine_match")
                        if cuisine_match is not None:  # 只有在过滤阶段设置了标记才考虑
                            if cuisine_match:
                                # 菜系匹配给予额外分数
                                score += 0.5
                                logger.info(f"菜系匹配: {restaurant.get('name', '')}")
                            else:
                                # 菜系不匹配给予减分
                                score -= 0.3
                                logger.info(f"菜系不匹配: {restaurant.get('name', '')}")
                
                # 质量要求匹配分数 - 新增
                quality_requirements = intent_analysis.get("quality_requirements", [])
                if quality_requirements:
                    quality_bonus = self._calculate_quality_bonus(restaurant, quality_requirements)
                    score += quality_bonus
                    logger.info(f"质量要求匹配: {restaurant.get('name', '')} - 加成: {quality_bonus}")
                
                # 关键词匹配分数
                keyword_bonus = self._calculate_keyword_bonus(restaurant, intent_analysis.get("keywords", []))
                score += keyword_bonus * self.weights.get("keyword_match", 0.05)
                
                scored_restaurants.append({
                    "restaurant": restaurant,
                    "score": score
                })
                
            except Exception as e:
                logger.warning(f"计算餐厅分数时出错: {str(e)}, 餐厅: {restaurant.get('name', '未知')}")
                # 给一个默认分数
                scored_restaurants.append({
                    "restaurant": restaurant,
                    "score": 0.5
                })
        
        return scored_restaurants
    
    def _calculate_scenario_bonus(self, restaurant: Dict[str, Any], scenario: str) -> float:
        """计算场景适配奖励分数"""
        bonus = 0.0
        
        # 获取餐厅信息
        restaurant_name = restaurant.get("name", "").lower()
        restaurant_desc = restaurant.get("description", "").lower()
        restaurant_tags = restaurant.get("tags", [])
        
        if scenario == "romantic":
            # 浪漫场景：环境优雅、有包间、服务好
            romantic_indicators = ["浪漫", "优雅", "精致", "包间", "包厢", "私密", "安静"]
            for indicator in romantic_indicators:
                if indicator in restaurant_name or indicator in restaurant_desc:
                    bonus += 0.3
            # 价格较高的餐厅更适合约会
            if restaurant.get("price_range") in ["100-200", "200以上"]:
                bonus += 0.2
                
        elif scenario == "business":
            # 商务场景：正式、安静、有包间
            business_indicators = ["商务", "正式", "安静", "包间", "包厢", "会议"]
            for indicator in business_indicators:
                if indicator in restaurant_name or indicator in restaurant_desc:
                    bonus += 0.3
            # 中高端价格更适合商务
            if restaurant.get("price_range") in ["100-200", "200以上"]:
                bonus += 0.2
                
        elif scenario == "group":
            # 聚会场景：热闹、有大桌、适合多人
            group_indicators = ["聚会", "热闹", "大桌", "多人", "包间", "包厢"]
            for indicator in group_indicators:
                if indicator in restaurant_name or indicator in restaurant_desc:
                    bonus += 0.3
                    
        elif scenario == "family":
            # 家庭场景：适合孩子、价格适中、环境温馨
            family_indicators = ["家庭", "亲子", "儿童", "温馨", "适合孩子"]
            for indicator in family_indicators:
                if indicator in restaurant_name or indicator in restaurant_desc:
                    bonus += 0.3
            # 价格适中的餐厅更适合家庭
            if restaurant.get("price_range") in ["50-100", "100-200"]:
                bonus += 0.2
        
        return bonus
    
    def _calculate_quality_bonus(self, restaurant: Dict[str, Any], quality_requirements: List[str]) -> float:
        """计算质量要求匹配奖励分数"""
        bonus = 0.0
        
        # 获取餐厅信息
        rating = restaurant.get("overall_rating", 0)
        review_count = restaurant.get("review_count", 0)
        restaurant_name = restaurant.get("name", "").lower()
        restaurant_desc = restaurant.get("description", "").lower()
        restaurant_tags = restaurant.get("tags", [])
        
        for requirement in quality_requirements:
            if requirement == "评分最高":
                # 评分最高的餐厅给予最高奖励
                if rating >= 4.8:
                    bonus += 2.0  # 极高评分
                elif rating >= 4.5:
                    bonus += 1.5  # 高评分
                elif rating >= 4.0:
                    bonus += 1.0  # 良好评分
                # 评价数量越多，可信度越高
                if review_count >= 100:
                    bonus += 0.5
                elif review_count >= 50:
                    bonus += 0.3
                    
            elif requirement == "高品质":
                # 高品质餐厅：高评分、好环境、好服务
                if rating >= 4.5:
                    bonus += 1.0
                quality_indicators = ["精品", "优质", "高端", "豪华", "精致", "一流"]
                for indicator in quality_indicators:
                    if indicator in restaurant_name or indicator in restaurant_desc:
                        bonus += 0.3
                        
            elif requirement == "人气餐厅":
                # 人气餐厅：评价数量多、评分高
                if review_count >= 200:
                    bonus += 1.0
                elif review_count >= 100:
                    bonus += 0.7
                elif review_count >= 50:
                    bonus += 0.5
                if rating >= 4.0:
                    bonus += 0.5
                    
            elif requirement == "正宗口味":
                # 正宗口味：传统、地道、原汁原味
                authentic_indicators = ["正宗", "地道", "传统", "原汁原味", "本味", "纯正", "老字号"]
                for indicator in authentic_indicators:
                    if indicator in restaurant_name or indicator in restaurant_desc:
                        bonus += 0.5
                        
            elif requirement == "新鲜食材":
                # 新鲜食材：现做、现烤、现煮
                fresh_indicators = ["新鲜", "现做", "现烤", "现煮", "现炒", "现杀"]
                for indicator in fresh_indicators:
                    if indicator in restaurant_name or indicator in restaurant_desc:
                        bonus += 0.5
                        
            elif requirement == "健康饮食":
                # 健康饮食：清淡、有机、绿色
                healthy_indicators = ["健康", "养生", "清淡", "低脂", "有机", "绿色", "素食"]
                for indicator in healthy_indicators:
                    if indicator in restaurant_name or indicator in restaurant_desc:
                        bonus += 0.5
        
        return bonus
    
    def _calculate_keyword_bonus(self, restaurant: Dict[str, Any], keywords: List[str]) -> float:
        """计算关键词匹配分数"""
        bonus = 0.0
        
        try:
            restaurant_tags = restaurant.get("tags", [])
            restaurant_desc = restaurant.get("description", "").lower()
            
            for keyword in keywords:
                # 检查标签匹配
                if any(keyword in tag for tag in restaurant_tags):
                    bonus += 0.2  # 提高标签匹配分数
                
                # 检查描述匹配
                if keyword in restaurant_desc:
                    bonus += 0.1  # 提高描述匹配分数
                    
        except Exception as e:
            logger.warning(f"计算关键词匹配分数时出错: {str(e)}")
        
        return bonus
    
    def _calculate_distance_to_location(self, restaurant: Dict[str, Any], location_info: Dict[str, Any]) -> float:
        """计算餐厅到指定位置的距离"""
        try:
            # 这里简化处理，实际应该使用地理坐标计算
            # 如果餐厅有预设距离，直接使用
            if "distance" in restaurant:
                return restaurant["distance"]
            
            # 否则根据区域估算距离
            district = location_info.get("district")
            if district and restaurant.get("address"):
                if district in restaurant["address"]:
                    return random.uniform(500, 2000)  # 同区域
                else:
                    return random.uniform(3000, 8000)  # 不同区域
            
            return 5000  # 默认距离
            
        except Exception as e:
            logger.warning(f"计算距离时出错: {str(e)}")
            return 5000  # 默认距离
    
    def _get_alternative_recommendations(self, 
                                       restaurants: List[Dict[str, Any]], 
                                       intent_analysis: Dict[str, Any],
                                       user_preferences: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """获取替代推荐 - 当没有找到完全匹配的餐厅时"""
        try:
            # 获取用户意图中的菜系信息
            cuisine_type = intent_analysis.get("cuisine_type")
            keywords = intent_analysis.get("keywords", [])
            
            # 策略1: 如果指定了菜系，尝试推荐同区域的其他菜系
            if cuisine_type:
                # 获取同区域的所有餐厅，不限制菜系
                alternative_restaurants = []
                for restaurant in restaurants:
                    # 排除已尝试的菜系
                    if restaurant.get("cuisine_type") != cuisine_type:
                        alternative_restaurants.append(restaurant)
                
                if alternative_restaurants:
                    logger.info(f"没有找到{cuisine_type}，推荐同区域其他菜系")
                    return alternative_restaurants[:10]  # 返回前10个
            
            # 策略2: 如果有关键词，尝试模糊匹配
            if keywords:
                keyword_restaurants = []
                for restaurant in restaurants:
                    restaurant_tags = restaurant.get("tags", [])
                    restaurant_name = restaurant.get("name", "")
                    restaurant_desc = restaurant.get("description", "")
                    
                    # 检查关键词是否在标签、名称或描述中
                    for keyword in keywords:
                        if (keyword in restaurant_name or 
                            keyword in restaurant_desc or 
                            any(keyword in tag for tag in restaurant_tags)):
                            keyword_restaurants.append(restaurant)
                            break
                
                if keyword_restaurants:
                    logger.info(f"基于关键词'{keywords}'提供替代推荐")
                    return keyword_restaurants[:10]
            
            # 策略3: 推荐评分高的餐厅
            high_rating_restaurants = [r for r in restaurants if r.get("overall_rating", 0) >= 4.0]
            if high_rating_restaurants:
                logger.info("推荐评分高的餐厅作为替代")
                return sorted(high_rating_restaurants, key=lambda x: x.get("overall_rating", 0), reverse=True)[:10]
            
            # 策略4: 推荐最近的餐厅
            nearby_restaurants = sorted(restaurants, key=lambda x: x.get("distance", 1000))[:10]
            if nearby_restaurants:
                logger.info("推荐最近的餐厅作为替代")
                return nearby_restaurants
            
            return []
            
        except Exception as e:
            logger.error(f"获取替代推荐时出错: {e}")
            return []
    
    def _generate_recommendation_reason(self, 
                                      scored_restaurant: Dict[str, Any],
                                      intent_analysis: Dict[str, Any],
                                      location_info: Dict[str, Any],
                                      rank: int,
                                      is_alternative: bool = False) -> str:
        """生成推荐理由"""
        try:
            restaurant = scored_restaurant["restaurant"]
            score = scored_restaurant["score"]
            
            reasons = []
            
            # 如果是替代推荐，添加说明
            if is_alternative:
                original_cuisine = intent_analysis.get("cuisine_type")
                if original_cuisine and restaurant.get("cuisine_type") != original_cuisine:
                    reasons.append(f"虽然您想找{original_cuisine.value}，但这家{restaurant['cuisine_type'].value}也很不错")
            
            # 评分理由
            rating = restaurant.get("overall_rating", 0)
            if rating >= 4.5:
                reasons.append(f"评分高达{rating}分")
            elif rating >= 4.0:
                reasons.append(f"评分{rating}分，口碑不错")
            
            # 距离理由
            distance = restaurant.get("distance", 5000)
            if distance <= 1000:
                reasons.append("距离很近，步行可达")
            elif distance <= 3000:
                reasons.append("距离适中，交通方便")
            
            # 价格理由
            if intent_analysis.get("price_preference") and restaurant.get("price_range"):
                if restaurant["price_range"] == intent_analysis["price_preference"]:
                    reasons.append("价格符合您的预算")
            
            # 菜系理由
            if intent_analysis.get("cuisine_preferences") and restaurant.get("cuisine_type"):
                if restaurant["cuisine_type"] in intent_analysis["cuisine_preferences"]:
                    reasons.append(f"正宗{restaurant['cuisine_type'].value}")
            
            # 特色理由
            tags = restaurant.get("tags", [])
            if tags:
                special_tags = [tag for tag in tags if tag in ["老字号", "网红", "特色", "人气"]]
                if special_tags:
                    reasons.append(f"{special_tags[0]}餐厅")
            
            # 场景理由
            scenario = intent_analysis.get("dining_scenario", "general")
            if scenario == "romantic":
                reasons.append("环境优雅，适合约会")
            elif scenario == "business":
                reasons.append("环境正式，适合商务")
            elif scenario == "group":
                reasons.append("空间宽敞，适合聚会")
            
            # 如果没有特定理由，使用通用理由
            if not reasons:
                reasons.append("综合评分优秀")
            
            return "，".join(reasons)
            
        except Exception as e:
            logger.warning(f"生成推荐理由时出错: {str(e)}")
            return "综合评分优秀"
    
    def get_personalized_recommendations(self, 
                                       user_id: str,
                                       location: str,
                                       limit: int = 10) -> List[Dict[str, Any]]:
        """
        获取个性化推荐（基于用户历史）
        
        Args:
            user_id: 用户ID
            location: 位置信息
            limit: 推荐数量
            
        Returns:
            个性化推荐列表
        """
        # 这里可以接入用户行为分析系统
        # 暂时返回智能推荐
        return self.get_smart_recommendations("推荐好吃的", location, limit=limit)
    
    def get_trending_restaurants(self, location: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        获取热门餐厅
        
        Args:
            location: 位置信息
            limit: 推荐数量
            
        Returns:
            热门餐厅列表
        """
        try:
            location_info = self.location_service.get_location_info(location)
            district = location_info.get("district", "朝阳区")
            
            # 获取区域餐厅
            restaurants = get_restaurants_by_district_with_extended(district)
            
            # 按评分和距离排序
            restaurants.sort(key=lambda x: (x["overall_rating"], -x["distance"]), reverse=True)
            
            # 添加热门标签
            trending_restaurants = []
            for i, restaurant in enumerate(restaurants[:limit]):
                trending_restaurant = restaurant.copy()
                trending_restaurant["trending_rank"] = i + 1
                trending_restaurant["trending_reason"] = self._get_trending_reason(restaurant, i + 1)
                trending_restaurants.append(trending_restaurant)
            
            return trending_restaurants
            
        except Exception as e:
            logger.error(f"获取热门餐厅失败: {str(e)}")
            return []
    
    def _get_trending_reason(self, restaurant: Dict[str, Any], rank: int) -> str:
        """获取热门理由"""
        if rank == 1:
            return "本区域最受欢迎餐厅"
        elif rank <= 3:
            return "区域热门餐厅"
        elif restaurant["overall_rating"] >= 4.5:
            return "高评分餐厅"
        else:
            return "人气餐厅" 