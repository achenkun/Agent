import json
import time
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from collections import defaultdict, Counter
from config import Config
from utils.logger import logger
from models.data_models import CuisineType, PriceRange

@dataclass
class UserPreference:
    """用户偏好数据类"""
    user_id: str
    cuisine_preferences: Dict[str, float]  # 菜系偏好权重
    price_preferences: Dict[str, float]    # 价格偏好权重
    location_preferences: Dict[str, float] # 位置偏好权重
    dietary_restrictions: List[str]        # 饮食限制
    health_goals: List[str]                # 健康目标
    dining_occasions: Dict[str, float]     # 用餐场合偏好
    last_updated: datetime

@dataclass
class UserBehavior:
    """用户行为数据类"""
    user_id: str
    action_type: str  # search, view, favorite, order
    restaurant_id: str
    cuisine_type: str
    price_range: str
    location: str
    timestamp: datetime
    session_id: str

class UserProfileService:
    """用户画像服务"""
    
    def __init__(self):
        self.profiles_file = "data/user_profiles.json"
        self.behaviors_file = "data/user_behaviors.json"
        self.profiles: Dict[str, UserPreference] = {}
        self.behaviors: List[UserBehavior] = []
        
        # 加载现有数据
        self._load_data()
        
        # 偏好学习权重
        self.learning_weights = {
            "search": 0.1,
            "view": 0.3,
            "favorite": 0.5,
            "order": 1.0
        }
        
        logger.info("用户画像服务初始化成功")
    
    def record_user_behavior(self, user_id: str, action_type: str, 
                           restaurant_data: Dict[str, Any], session_id: str = None):
        """
        记录用户行为
        
        Args:
            user_id: 用户ID
            action_type: 行为类型
            restaurant_data: 餐厅数据
            session_id: 会话ID
        """
        behavior = UserBehavior(
            user_id=user_id,
            action_type=action_type,
            restaurant_id=restaurant_data.get("id", ""),
            cuisine_type=restaurant_data.get("cuisine_type", ""),
            price_range=restaurant_data.get("price_range", ""),
            location=restaurant_data.get("address", ""),
            timestamp=datetime.now(),
            session_id=session_id or f"session_{int(time.time())}"
        )
        
        self.behaviors.append(behavior)
        self._update_user_preferences(user_id, behavior)
        self._save_data()
        
        logger.info(f"记录用户行为: {user_id} - {action_type}")
    
    def get_user_profile(self, user_id: str) -> Optional[UserPreference]:
        """
        获取用户画像
        
        Args:
            user_id: 用户ID
            
        Returns:
            用户偏好信息
        """
        return self.profiles.get(user_id)
    
    def update_user_preferences(self, user_id: str, preferences: Dict[str, Any]):
        """
        更新用户偏好
        
        Args:
            user_id: 用户ID
            preferences: 偏好数据
        """
        if user_id not in self.profiles:
            self.profiles[user_id] = UserPreference(
                user_id=user_id,
                cuisine_preferences={},
                price_preferences={},
                location_preferences={},
                dietary_restrictions=[],
                health_goals=[],
                dining_occasions={},
                last_updated=datetime.now()
            )
        
        profile = self.profiles[user_id]
        
        # 更新菜系偏好
        if "cuisine_types" in preferences:
            for cuisine in preferences["cuisine_types"]:
                profile.cuisine_preferences[cuisine] = profile.cuisine_preferences.get(cuisine, 0) + 1
        
        # 更新价格偏好
        if "price_range" in preferences:
            price_range = preferences["price_range"]
            profile.price_preferences[price_range] = profile.price_preferences.get(price_range, 0) + 1
        
        # 更新位置偏好
        if "location" in preferences:
            location = preferences["location"]
            profile.location_preferences[location] = profile.location_preferences.get(location, 0) + 1
        
        # 更新饮食限制
        if "dietary_restrictions" in preferences:
            profile.dietary_restrictions = preferences["dietary_restrictions"]
        
        # 更新健康目标
        if "health_goals" in preferences:
            profile.health_goals = preferences["health_goals"]
        
        # 更新用餐场合偏好
        if "dining_occasion" in preferences:
            occasion = preferences["dining_occasion"]
            profile.dining_occasions[occasion] = profile.dining_occasions.get(occasion, 0) + 1
        
        profile.last_updated = datetime.now()
        self._save_data()
        
        logger.info(f"更新用户偏好: {user_id}")
    
    def analyze_user_patterns(self, user_id: str, days: int = 30) -> Dict[str, Any]:
        """
        分析用户行为模式
        
        Args:
            user_id: 用户ID
            days: 分析天数
            
        Returns:
            行为模式分析结果
        """
        cutoff_time = datetime.now() - timedelta(days=days)
        user_behaviors = [
            b for b in self.behaviors 
            if b.user_id == user_id and b.timestamp >= cutoff_time
        ]
        
        if not user_behaviors:
            return {"message": "暂无行为数据"}
        
        # 分析菜系偏好
        cuisine_counter = Counter(b.cuisine_type for b in user_behaviors)
        top_cuisines = cuisine_counter.most_common(5)
        
        # 分析价格偏好
        price_counter = Counter(b.price_range for b in user_behaviors)
        top_prices = price_counter.most_common(3)
        
        # 分析位置偏好
        location_counter = Counter(b.location for b in user_behaviors)
        top_locations = location_counter.most_common(5)
        
        # 分析行为模式
        action_counter = Counter(b.action_type for b in user_behaviors)
        
        # 分析时间模式
        hour_counter = Counter(b.timestamp.hour for b in user_behaviors)
        peak_hours = hour_counter.most_common(3)
        
        return {
            "total_actions": len(user_behaviors),
            "top_cuisines": top_cuisines,
            "top_price_ranges": top_prices,
            "top_locations": top_locations,
            "action_distribution": dict(action_counter),
            "peak_hours": peak_hours,
            "analysis_period": f"最近{days}天"
        }
    
    def get_personalized_recommendations(self, user_id: str, 
                                       available_restaurants: List[Dict[str, Any]],
                                       limit: int = 10) -> List[Dict[str, Any]]:
        """
        获取个性化推荐
        
        Args:
            user_id: 用户ID
            available_restaurants: 可用餐厅列表
            limit: 推荐数量
            
        Returns:
            个性化推荐餐厅列表
        """
        profile = self.get_user_profile(user_id)
        if not profile:
            return available_restaurants[:limit]
        
        # 计算个性化评分
        scored_restaurants = []
        for restaurant in available_restaurants:
            score = self._calculate_personalization_score(restaurant, profile)
            scored_restaurants.append({
                **restaurant,
                "personalization_score": score,
                "recommendation_reason": self._get_recommendation_reason(restaurant, profile)
            })
        
        # 按个性化评分排序
        scored_restaurants.sort(key=lambda x: x["personalization_score"], reverse=True)
        
        return scored_restaurants[:limit]
    
    def get_user_insights(self, user_id: str) -> Dict[str, Any]:
        """
        获取用户洞察
        
        Args:
            user_id: 用户ID
            
        Returns:
            用户洞察信息
        """
        profile = self.get_user_profile(user_id)
        patterns = self.analyze_user_patterns(user_id)
        
        insights = {
            "user_id": user_id,
            "profile_exists": profile is not None,
            "behavior_patterns": patterns,
            "preferences_summary": {}
        }
        
        if profile:
            insights["preferences_summary"] = {
                "top_cuisines": sorted(profile.cuisine_preferences.items(), 
                                     key=lambda x: x[1], reverse=True)[:3],
                "top_price_ranges": sorted(profile.price_preferences.items(), 
                                         key=lambda x: x[1], reverse=True)[:3],
                "dietary_restrictions": profile.dietary_restrictions,
                "health_goals": profile.health_goals,
                "last_updated": profile.last_updated.isoformat()
            }
        
        return insights
    
    def _update_user_preferences(self, user_id: str, behavior: UserBehavior):
        """根据行为更新用户偏好"""
        if user_id not in self.profiles:
            self.profiles[user_id] = UserPreference(
                user_id=user_id,
                cuisine_preferences={},
                price_preferences={},
                location_preferences={},
                dietary_restrictions=[],
                health_goals=[],
                dining_occasions={},
                last_updated=datetime.now()
            )
        
        profile = self.profiles[user_id]
        weight = self.learning_weights.get(behavior.action_type, 0.1)
        
        # 更新菜系偏好
        if behavior.cuisine_type:
            profile.cuisine_preferences[behavior.cuisine_type] = \
                profile.cuisine_preferences.get(behavior.cuisine_type, 0) + weight
        
        # 更新价格偏好
        if behavior.price_range:
            profile.price_preferences[behavior.price_range] = \
                profile.price_preferences.get(behavior.price_range, 0) + weight
        
        # 更新位置偏好
        if behavior.location:
            profile.location_preferences[behavior.location] = \
                profile.location_preferences.get(behavior.location, 0) + weight
        
        profile.last_updated = datetime.now()
    
    def _calculate_personalization_score(self, restaurant: Dict[str, Any], 
                                       profile: UserPreference) -> float:
        """计算个性化评分"""
        score = 0.0
        
        # 菜系匹配评分
        cuisine_type = restaurant.get("cuisine_type", "")
        if cuisine_type in profile.cuisine_preferences:
            score += profile.cuisine_preferences[cuisine_type] * 0.4
        
        # 价格匹配评分
        price_range = restaurant.get("price_range", "")
        if price_range in profile.price_preferences:
            score += profile.price_preferences[price_range] * 0.3
        
        # 位置匹配评分
        location = restaurant.get("address", "")
        for pref_location, weight in profile.location_preferences.items():
            if pref_location in location:
                score += weight * 0.3
                break
        
        return score
    
    def _get_recommendation_reason(self, restaurant: Dict[str, Any], 
                                 profile: UserPreference) -> str:
        """获取推荐理由"""
        reasons = []
        
        cuisine_type = restaurant.get("cuisine_type", "")
        if cuisine_type in profile.cuisine_preferences:
            reasons.append(f"您喜欢{cuisine_type}菜系")
        
        price_range = restaurant.get("price_range", "")
        if price_range in profile.price_preferences:
            reasons.append(f"符合您的价格偏好")
        
        location = restaurant.get("address", "")
        for pref_location in profile.location_preferences:
            if pref_location in location:
                reasons.append(f"位于您常去的{pref_location}区域")
                break
        
        return "，".join(reasons) if reasons else "基于您的偏好推荐"
    
    def _load_data(self):
        """加载数据"""
        try:
            # 加载用户画像
            if os.path.exists(self.profiles_file):
                with open(self.profiles_file, 'r', encoding='utf-8') as f:
                    profiles_data = json.load(f)
                    for user_id, data in profiles_data.items():
                        data['last_updated'] = datetime.fromisoformat(data['last_updated'])
                        self.profiles[user_id] = UserPreference(**data)
            
            # 加载用户行为
            if os.path.exists(self.behaviors_file):
                with open(self.behaviors_file, 'r', encoding='utf-8') as f:
                    behaviors_data = json.load(f)
                    for data in behaviors_data:
                        data['timestamp'] = datetime.fromisoformat(data['timestamp'])
                        self.behaviors.append(UserBehavior(**data))
                        
        except Exception as e:
            logger.error(f"加载用户数据失败: {str(e)}")
    
    def _save_data(self):
        """保存数据"""
        try:
            # 保存用户画像
            profiles_data = {}
            for user_id, profile in self.profiles.items():
                profiles_data[user_id] = asdict(profile)
                profiles_data[user_id]['last_updated'] = profile.last_updated.isoformat()
            
            with open(self.profiles_file, 'w', encoding='utf-8') as f:
                json.dump(profiles_data, f, ensure_ascii=False, indent=2)
            
            # 保存用户行为
            behaviors_data = []
            for behavior in self.behaviors:
                behavior_dict = asdict(behavior)
                behavior_dict['timestamp'] = behavior.timestamp.isoformat()
                behaviors_data.append(behavior_dict)
            
            with open(self.behaviors_file, 'w', encoding='utf-8') as f:
                json.dump(behaviors_data, f, ensure_ascii=False, indent=2)
                
        except Exception as e:
            logger.error(f"保存用户数据失败: {str(e)}")

import os 