import requests
import json
import time
import random
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from config import Config
from utils.logger import logger
from models.data_models import (
    Restaurant, MenuItem, RestaurantDetail, SearchRequest, 
    SearchResponse, CuisineType, PriceRange
)
from services.location_service import LocationService
from services.recommendation_service import RecommendationService
from data.restaurant_database import get_restaurants_by_district, get_all_restaurants

class MeituanService:
    """美团数据服务"""
    
    def __init__(self):
        self.api_base_url = Config.MEITUAN_API_BASE_URL
        self.api_key = Config.MEITUAN_API_KEY
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # 初始化服务
        self.location_service = LocationService()
        self.recommendation_service = RecommendationService()
        
        # 模拟数据
        self._init_mock_data()
        
        # 加载通用词汇列表
        self.general_terms = self._load_general_terms()
    
    def _init_mock_data(self):
        """初始化模拟数据"""
        self.mock_restaurants = [
            {
                "id": "rest_001",
                "name": "川味小厨",
                "address": "北京市朝阳区三里屯SOHO 1号楼101",
                "phone": "010-12345678",
                "rating": 4.5,
                "price_range": PriceRange.MODERATE,
                "cuisine_type": CuisineType.CHINESE,
                "distance": 800,
                "business_hours": "10:00-22:00",
                "is_open": True,
                "delivery_fee": 5.0,
                "min_order": 20.0,
                "tags": ["川菜", "辣", "家常菜"],
                "image_url": "https://example.com/rest_001.jpg",
                "description": "正宗川菜，麻辣鲜香"
            },
            {
                "id": "rest_002",
                "name": "寿司の屋",
                "address": "北京市朝阳区三里屯太古里北区N3-B1-28",
                "phone": "010-87654321",
                "rating": 4.8,
                "price_range": PriceRange.EXPENSIVE,
                "cuisine_type": CuisineType.JAPANESE,
                "distance": 1200,
                "business_hours": "11:00-21:30",
                "is_open": True,
                "delivery_fee": 8.0,
                "min_order": 50.0,
                "tags": ["日料", "寿司", "刺身"],
                "image_url": "https://example.com/rest_002.jpg",
                "description": "新鲜日料，匠心制作"
            },
            {
                "id": "rest_003",
                "name": "意式餐厅",
                "address": "北京市朝阳区三里屯路19号",
                "phone": "010-11223344",
                "rating": 4.2,
                "price_range": PriceRange.EXPENSIVE,
                "cuisine_type": CuisineType.WESTERN,
                "distance": 1500,
                "business_hours": "11:30-22:30",
                "is_open": True,
                "delivery_fee": 10.0,
                "min_order": 80.0,
                "tags": ["西餐", "意面", "披萨"],
                "image_url": "https://example.com/rest_003.jpg",
                "description": "正宗意大利美食"
            },
            {
                "id": "rest_004",
                "name": "韩式烤肉",
                "address": "北京市朝阳区工体北路8号",
                "phone": "010-55667788",
                "rating": 4.6,
                "price_range": PriceRange.EXPENSIVE,
                "cuisine_type": CuisineType.KOREAN,
                "distance": 2000,
                "business_hours": "11:00-23:00",
                "is_open": True,
                "delivery_fee": 12.0,
                "min_order": 100.0,
                "tags": ["韩料", "烤肉", "泡菜"],
                "image_url": "https://example.com/rest_004.jpg",
                "description": "正宗韩式烤肉，肉质鲜美"
            },
            {
                "id": "rest_005",
                "name": "泰式小馆",
                "address": "北京市朝阳区建国门外大街1号",
                "phone": "010-99887766",
                "rating": 4.3,
                "price_range": PriceRange.MODERATE,
                "cuisine_type": CuisineType.THAI,
                "distance": 2500,
                "business_hours": "10:30-21:00",
                "is_open": True,
                "delivery_fee": 6.0,
                "min_order": 30.0,
                "tags": ["泰餐", "咖喱", "冬阴功"],
                "image_url": "https://example.com/rest_005.jpg",
                "description": "正宗泰式风味，酸辣开胃"
            }
        ]
        
        self.mock_menus = {
            "rest_001": [
                {"id": "menu_001_1", "name": "麻婆豆腐", "price": 28.0, "category": "热菜", "description": "麻辣鲜香"},
                {"id": "menu_001_2", "name": "宫保鸡丁", "price": 32.0, "category": "热菜", "description": "酸甜微辣"},
                {"id": "menu_001_3", "name": "水煮鱼", "price": 58.0, "category": "热菜", "description": "鲜嫩麻辣"},
                {"id": "menu_001_4", "name": "酸辣汤", "price": 18.0, "category": "汤类", "description": "开胃解腻"}
            ],
            "rest_002": [
                {"id": "menu_002_1", "name": "三文鱼刺身", "price": 88.0, "category": "刺身", "description": "新鲜三文鱼"},
                {"id": "menu_002_2", "name": "金枪鱼寿司", "price": 45.0, "category": "寿司", "description": "经典寿司"},
                {"id": "menu_002_3", "name": "天妇罗", "price": 68.0, "category": "炸物", "description": "酥脆可口"},
                {"id": "menu_002_4", "name": "味增汤", "price": 15.0, "category": "汤类", "description": "传统日式汤"}
            ],
            "rest_003": [
                {"id": "menu_003_1", "name": "意大利面", "price": 68.0, "category": "主食", "description": "经典意面"},
                {"id": "menu_003_2", "name": "玛格丽特披萨", "price": 88.0, "category": "披萨", "description": "传统意式披萨"},
                {"id": "menu_003_3", "name": "提拉米苏", "price": 38.0, "category": "甜点", "description": "经典意式甜点"},
                {"id": "menu_003_4", "name": "凯撒沙拉", "price": 45.0, "category": "沙拉", "description": "新鲜蔬菜"}
            ]
        }
    
    def _load_general_terms(self) -> List[str]:
        """加载通用词汇列表"""
        try:
            import json
            import os
            
            # 尝试从文件加载
            vocabulary_file = "data/eating_vocabulary.json"
            if os.path.exists(vocabulary_file):
                with open(vocabulary_file, 'r', encoding='utf-8') as f:
                    vocabulary = json.load(f)
                logger.info(f"从文件加载了 {len(vocabulary)} 个通用词汇")
                return vocabulary
            else:
                logger.warning(f"词汇文件不存在: {vocabulary_file}，使用默认词汇")
                return self._get_default_vocabulary()
        except Exception as e:
            logger.error(f"加载词汇文件失败: {str(e)}，使用默认词汇")
            return self._get_default_vocabulary()
    
    def _get_default_vocabulary(self) -> List[str]:
        """获取默认词汇列表"""
        return [
            # 基础用餐词汇
            "吃饭", "用餐", "就餐", "进餐", "用膳", "用饭", "进食", "填饱肚子", "解决温饱",
            
            # 餐厅相关
            "餐厅", "饭店", "餐馆", "饭馆", "食肆", "酒楼", "菜馆", "小馆", "食堂", "饭堂",
            
            # 美食相关
            "美食", "好吃的", "美味", "佳肴", "料理", "菜品", "菜肴", "食物", "餐食",
            
            # 外卖相关
            "外卖", "外送", "配送", "送餐", "外卖点餐", "外卖订餐", "外卖配送",
            
            # 订餐相关
            "订餐", "点餐", "下单", "点菜", "叫外卖", "叫餐", "点外卖", "订外卖",
            
            # 推荐相关
            "推荐", "介绍", "建议", "推荐一下", "有什么推荐", "推荐什么", "推荐餐厅", "推荐美食",
            
            # 位置相关
            "附近", "周边", "周围", "旁边", "就近", "不远", "附近有什么", "周边有什么", "周围有什么",
            
            # 饥饿相关
            "饿", "饿了", "肚子饿", "饥肠辘辘", "想吃饭", "想吃东西", "想用餐", "想就餐", "想进餐",
            
            # 时间相关
            "午餐", "晚餐", "早饭", "午饭", "晚饭", "夜宵", "宵夜", "早餐", "中餐",
            
            # 心情相关
            "想吃", "想尝", "想试试", "想体验", "想品尝", "想享用", "想品味", "想感受",
            
            # 其他常用表达
            "有什么好吃的", "哪里有好吃的", "有什么推荐", "推荐什么", "吃什么", "去哪吃", "怎么吃",
            "今天吃什么", "今晚吃什么", "明天吃什么", "周末吃什么", "节日吃什么",
            "聚会吃什么", "约会吃什么", "商务餐", "工作餐", "家庭聚餐", "朋友聚会"
        ]
    
    def search_restaurants(self, request: SearchRequest) -> SearchResponse:
        """
        搜索餐厅
        
        Args:
            request: 搜索请求
            
        Returns:
            搜索响应
        """
        start_time = time.time()
        
        try:
            # 模拟API调用延迟
            time.sleep(random.uniform(0.5, 1.5))
            
            # 过滤餐厅
            filtered_restaurants = []
            for restaurant in self.mock_restaurants:
                # 距离过滤
                if restaurant["distance"] > request.radius:
                    continue
                
                # 价格范围过滤
                if request.price_range and restaurant["price_range"] != request.price_range:
                    continue
                
                # 评分过滤
                if request.min_rating and restaurant["rating"] < request.min_rating:
                    continue
                
                # 菜系过滤
                if request.cuisine_type and restaurant["cuisine_type"] != request.cuisine_type:
                    continue
                
                # 关键词匹配 - 改进逻辑
                query_lower = request.query.lower()
                restaurant_name_lower = restaurant["name"].lower()
                restaurant_desc_lower = restaurant["description"].lower()
                
                # 使用加载的通用词汇列表
                general_terms = self.general_terms
                
                # 检查是否包含通用词汇
                is_general_query = any(term in query_lower for term in general_terms)
                
                if is_general_query:
                    pass  # 不进行关键词过滤
                # 否则进行关键词匹配
                elif query_lower not in restaurant_name_lower and query_lower not in restaurant_desc_lower:
                    continue
                
                filtered_restaurants.append(Restaurant(**restaurant))
            
            # 如果没有找到餐厅，且查询词是通用词汇，返回所有符合条件的餐厅
            if not filtered_restaurants:
                general_terms = self.general_terms
                is_general_query = any(term in request.query.lower() for term in general_terms)
                
                if is_general_query:
                    # 重新搜索，只应用基本过滤条件
                    for restaurant in self.mock_restaurants:
                        # 距离过滤
                        if restaurant["distance"] > request.radius:
                            continue
                        
                        # 价格范围过滤
                        if request.price_range and restaurant["price_range"] != request.price_range:
                            continue
                        
                        # 评分过滤
                        if request.min_rating and restaurant["rating"] < request.min_rating:
                            continue
                        
                        # 菜系过滤
                        if request.cuisine_type and restaurant["cuisine_type"] != request.cuisine_type:
                            continue
                        
                        filtered_restaurants.append(Restaurant(**restaurant))
            
            # 按评分和距离排序
            filtered_restaurants.sort(key=lambda x: (x.rating, -x.distance), reverse=True)
            
            # 限制返回数量
            filtered_restaurants = filtered_restaurants[:request.limit]
            
            search_time = time.time() - start_time
            
            logger.info(f"搜索餐厅完成，找到 {len(filtered_restaurants)} 家餐厅")
            
            return SearchResponse(
                restaurants=filtered_restaurants,
                total_count=len(filtered_restaurants),
                search_time=search_time,
                query=request.query
            )
            
        except Exception as e:
            logger.error(f"搜索餐厅失败: {str(e)}")
            return SearchResponse(
                restaurants=[],
                total_count=0,
                search_time=0,
                query=request.query
            )
    
    def get_restaurant_detail(self, restaurant_id: str) -> Optional[RestaurantDetail]:
        """
        获取餐厅详细信息
        
        Args:
            restaurant_id: 餐厅ID
            
        Returns:
            餐厅详细信息
        """
        try:
            # 查找餐厅
            restaurant_data = None
            for restaurant in self.mock_restaurants:
                if restaurant["id"] == restaurant_id:
                    restaurant_data = restaurant
                    break
            
            if not restaurant_data:
                logger.warning(f"未找到餐厅: {restaurant_id}")
                return None
            
            # 获取菜单
            menu_items = []
            if restaurant_id in self.mock_menus:
                for menu_item in self.mock_menus[restaurant_id]:
                    menu_items.append(MenuItem(**menu_item))
            
            # 模拟促销信息
            promotions = [
                {
                    "type": "discount",
                    "title": "新用户立减10元",
                    "description": "首次下单享受10元优惠",
                    "discount": 10.0
                },
                {
                    "type": "free_delivery",
                    "title": "满50免配送费",
                    "description": "订单满50元免配送费",
                    "min_amount": 50.0
                }
            ]
            
            # 模拟评价信息
            reviews = [
                {
                    "user": "用户A",
                    "rating": 5.0,
                    "comment": "菜品很好吃，服务也很好！",
                    "date": "2024-01-15"
                },
                {
                    "user": "用户B",
                    "rating": 4.0,
                    "comment": "味道不错，就是有点贵",
                    "date": "2024-01-14"
                }
            ]
            
            restaurant = Restaurant(**restaurant_data)
            
            logger.info(f"获取餐厅详情成功: {restaurant_id}")
            
            return RestaurantDetail(
                restaurant=restaurant,
                menu=menu_items,
                promotions=promotions,
                reviews=reviews,
                average_rating=restaurant.rating,
                total_reviews=len(reviews)
            )
            
        except Exception as e:
            logger.error(f"获取餐厅详情失败: {str(e)}")
            return None
    
    def get_recommendations(self, user_preferences: Dict[str, Any], 
                          limit: int = 5) -> List[Restaurant]:
        """
        获取个性化推荐
        
        Args:
            user_preferences: 用户偏好
            limit: 推荐数量
            
        Returns:
            推荐餐厅列表
        """
        try:
            # 根据用户偏好筛选餐厅
            recommendations = []
            
            for restaurant in self.mock_restaurants:
                score = 0
                
                # 价格偏好匹配
                if restaurant["price_range"] == user_preferences.get("price_range"):
                    score += 3
                
                # 菜系偏好匹配
                if restaurant["cuisine_type"] in user_preferences.get("cuisine_types", []):
                    score += 2
                
                # 评分匹配
                if restaurant["rating"] >= user_preferences.get("min_rating", 4.0):
                    score += 1
                
                # 距离匹配
                if restaurant["distance"] <= user_preferences.get("radius", 5000):
                    score += 1
                
                if score > 0:
                    recommendations.append((Restaurant(**restaurant), score))
            
            # 按评分排序
            recommendations.sort(key=lambda x: x[1], reverse=True)
            
            # 返回前N个推荐
            return [restaurant for restaurant, score in recommendations[:limit]]
            
        except Exception as e:
            logger.error(f"获取推荐失败: {str(e)}")
            return []
    
    def compare_restaurants(self, restaurant_ids: List[str]) -> Dict[str, Any]:
        """
        比较餐厅
        
        Args:
            restaurant_ids: 餐厅ID列表
            
        Returns:
            比较结果
        """
        try:
            comparison = {
                "restaurants": [],
                "comparison": {
                    "price_range": {},
                    "rating": {},
                    "distance": {},
                    "delivery_fee": {}
                }
            }
            
            for restaurant_id in restaurant_ids:
                restaurant_data = None
                for restaurant in self.mock_restaurants:
                    if restaurant["id"] == restaurant_id:
                        restaurant_data = restaurant
                        break
                
                if restaurant_data:
                    comparison["restaurants"].append(Restaurant(**restaurant_data))
            
            # 生成比较数据
            if comparison["restaurants"]:
                comparison["comparison"]["price_range"] = {
                    restaurant.name: restaurant.price_range 
                    for restaurant in comparison["restaurants"]
                }
                comparison["comparison"]["rating"] = {
                    restaurant.name: restaurant.rating 
                    for restaurant in comparison["restaurants"]
                }
                comparison["comparison"]["distance"] = {
                    restaurant.name: restaurant.distance 
                    for restaurant in comparison["restaurants"]
                }
                comparison["comparison"]["delivery_fee"] = {
                    restaurant.name: restaurant.delivery_fee 
                    for restaurant in comparison["restaurants"]
                }
            
            logger.info(f"餐厅比较完成，比较了 {len(restaurant_ids)} 家餐厅")
            return comparison
            
        except Exception as e:
            logger.error(f"餐厅比较失败: {str(e)}")
            return {"restaurants": [], "comparison": {}}
    
    def get_smart_recommendations(self, user_input: str, location: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        获取智能推荐
        
        Args:
            user_input: 用户输入
            location: 位置信息
            limit: 推荐数量
            
        Returns:
            智能推荐列表
        """
        return self.recommendation_service.get_smart_recommendations(user_input, location, limit=limit)
    
    def get_trending_restaurants(self, location: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        获取热门餐厅
        
        Args:
            location: 位置信息
            limit: 推荐数量
            
        Returns:
            热门餐厅列表
        """
        return self.recommendation_service.get_trending_restaurants(location, limit=limit)
    
    def get_restaurants_by_district(self, district: str) -> List[Dict[str, Any]]:
        """
        获取指定区域的餐厅
        
        Args:
            district: 区域名称
            
        Returns:
            餐厅列表
        """
        return get_restaurants_by_district(district)
    
    def _calculate_distance_to_location(self, restaurant: Dict[str, Any], location_info: Dict[str, Any]) -> float:
        """计算餐厅到指定位置的距离"""
        # 这里简化处理，实际应该使用地理坐标计算
        # 如果餐厅有预设距离，直接使用
        if "distance" in restaurant:
            return restaurant["distance"]
        
        # 否则根据区域估算距离
        district = location_info.get("district")
        if district and restaurant["address"]:
            if district in restaurant["address"]:
                return random.uniform(500, 2000)  # 同区域
            else:
                return random.uniform(3000, 8000)  # 不同区域
        
        return 5000  # 默认距离 