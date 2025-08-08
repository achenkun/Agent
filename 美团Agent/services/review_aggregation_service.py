import requests
import json
import time
import random
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from dataclasses import dataclass
from collections import defaultdict, Counter
from config import Config
from utils.logger import logger

@dataclass
class Review:
    """评价数据类"""
    review_id: str
    platform: str  # meituan, dianping, eleme, etc.
    restaurant_id: str
    user_id: str
    user_name: str
    rating: float
    content: str
    tags: List[str]
    photos: List[str]
    timestamp: datetime
    helpful_count: int
    reply_content: Optional[str] = None
    reply_timestamp: Optional[datetime] = None

@dataclass
class ReviewSummary:
    """评价摘要数据类"""
    restaurant_id: str
    total_reviews: int
    average_rating: float
    rating_distribution: Dict[str, int]  # 1-5星分布
    platform_breakdown: Dict[str, int]   # 各平台评价数量
    recent_trend: str  # 近期趋势
    top_keywords: List[str]
    sentiment_score: float  # 情感评分 (-1到1)
    last_updated: datetime

class ReviewAggregationService:
    """多平台评价聚合服务"""
    
    def __init__(self):
        self.api_keys = {
            "meituan": Config.MEITUAN_API_KEY,
            "dianping": Config.DIANPING_API_KEY,
            "eleme": Config.ELEME_API_KEY
        }
        
        self.base_urls = {
            "meituan": "https://api.meituan.com/reviews",
            "dianping": "https://api.dianping.com/reviews", 
            "eleme": "https://api.ele.me/reviews"
        }
        
        # 本地评价数据存储
        self.reviews: Dict[str, List[Review]] = defaultdict(list)
        self.summaries: Dict[str, ReviewSummary] = {}
        
        # 情感分析关键词
        self.positive_keywords = [
            "好吃", "美味", "新鲜", "服务好", "环境好", "推荐", "满意", "不错", "赞", "棒"
        ]
        self.negative_keywords = [
            "难吃", "不新鲜", "服务差", "环境差", "失望", "不好", "差", "坑", "贵", "慢"
        ]
        
        logger.info("评价聚合服务初始化成功")
    
    def fetch_reviews(self, restaurant_id: str, platform: str = "all", 
                     limit: int = 50) -> List[Review]:
        """
        获取餐厅评价
        
        Args:
            restaurant_id: 餐厅ID
            platform: 平台名称 (all表示所有平台)
            limit: 获取数量限制
            
        Returns:
            评价列表
        """
        all_reviews = []
        
        if platform == "all":
            platforms = list(self.api_keys.keys())
        else:
            platforms = [platform]
        
        for platform_name in platforms:
            try:
                platform_reviews = self._fetch_platform_reviews(
                    restaurant_id, platform_name, limit
                )
                all_reviews.extend(platform_reviews)
                
            except Exception as e:
                logger.error(f"获取{platform_name}评价失败: {str(e)}")
                # 使用本地数据作为备选
                local_reviews = self._get_local_reviews(restaurant_id, platform_name)
                all_reviews.extend(local_reviews)
        
        # 按时间排序
        all_reviews.sort(key=lambda x: x.timestamp, reverse=True)
        
        # 更新本地存储
        self.reviews[restaurant_id] = all_reviews
        
        return all_reviews[:limit]
    
    def get_review_summary(self, restaurant_id: str) -> Optional[ReviewSummary]:
        """
        获取评价摘要
        
        Args:
            restaurant_id: 餐厅ID
            
        Returns:
            评价摘要
        """
        if restaurant_id in self.summaries:
            return self.summaries[restaurant_id]
        
        reviews = self.fetch_reviews(restaurant_id)
        if not reviews:
            return None
        
        summary = self._calculate_review_summary(restaurant_id, reviews)
        self.summaries[restaurant_id] = summary
        
        return summary
    
    def analyze_sentiment(self, reviews: List[Review]) -> Dict[str, Any]:
        """
        分析评价情感
        
        Args:
            reviews: 评价列表
            
        Returns:
            情感分析结果
        """
        total_reviews = len(reviews)
        if total_reviews == 0:
            return {"sentiment_score": 0, "positive_ratio": 0, "negative_ratio": 0}
        
        positive_count = 0
        negative_count = 0
        neutral_count = 0
        
        for review in reviews:
            sentiment = self._analyze_single_sentiment(review.content)
            if sentiment > 0.1:
                positive_count += 1
            elif sentiment < -0.1:
                negative_count += 1
            else:
                neutral_count += 1
        
        return {
            "sentiment_score": (positive_count - negative_count) / total_reviews,
            "positive_ratio": positive_count / total_reviews,
            "negative_ratio": negative_count / total_reviews,
            "neutral_ratio": neutral_count / total_reviews,
            "total_reviews": total_reviews
        }
    
    def get_keyword_analysis(self, reviews: List[Review]) -> Dict[str, Any]:
        """
        关键词分析
        
        Args:
            reviews: 评价列表
            
        Returns:
            关键词分析结果
        """
        keyword_counter = Counter()
        tag_counter = Counter()
        
        for review in reviews:
            # 提取关键词
            keywords = self._extract_keywords(review.content)
            keyword_counter.update(keywords)
            
            # 统计标签
            tag_counter.update(review.tags)
        
        return {
            "top_keywords": keyword_counter.most_common(10),
            "top_tags": tag_counter.most_common(10),
            "keyword_frequency": dict(keyword_counter),
            "tag_frequency": dict(tag_counter)
        }
    
    def get_platform_comparison(self, restaurant_id: str) -> Dict[str, Any]:
        """
        平台对比分析
        
        Args:
            restaurant_id: 餐厅ID
            
        Returns:
            平台对比结果
        """
        reviews = self.fetch_reviews(restaurant_id)
        if not reviews:
            return {}
        
        platform_stats = defaultdict(lambda: {
            "count": 0,
            "total_rating": 0,
            "avg_rating": 0,
            "recent_count": 0
        })
        
        cutoff_time = datetime.now() - timedelta(days=30)
        
        for review in reviews:
            platform = review.platform
            platform_stats[platform]["count"] += 1
            platform_stats[platform]["total_rating"] += review.rating
            
            if review.timestamp >= cutoff_time:
                platform_stats[platform]["recent_count"] += 1
        
        # 计算平均评分
        for platform in platform_stats:
            count = platform_stats[platform]["count"]
            if count > 0:
                platform_stats[platform]["avg_rating"] = \
                    platform_stats[platform]["total_rating"] / count
        
        return dict(platform_stats)
    
    def get_recent_trend(self, restaurant_id: str, days: int = 30) -> Dict[str, Any]:
        """
        获取近期趋势
        
        Args:
            restaurant_id: 餐厅ID
            days: 分析天数
            
        Returns:
            趋势分析结果
        """
        reviews = self.fetch_reviews(restaurant_id)
        if not reviews:
            return {}
        
        cutoff_time = datetime.now() - timedelta(days=days)
        recent_reviews = [r for r in reviews if r.timestamp >= cutoff_time]
        
        if not recent_reviews:
            return {"message": "近期无评价数据"}
        
        # 按周分组
        weekly_stats = defaultdict(lambda: {"count": 0, "total_rating": 0})
        
        for review in recent_reviews:
            week_start = review.timestamp - timedelta(days=review.timestamp.weekday())
            week_key = week_start.strftime("%Y-%m-%d")
            weekly_stats[week_key]["count"] += 1
            weekly_stats[week_key]["total_rating"] += review.rating
        
        # 计算每周平均评分
        for week in weekly_stats:
            count = weekly_stats[week]["count"]
            if count > 0:
                weekly_stats[week]["avg_rating"] = weekly_stats[week]["total_rating"] / count
        
        # 判断趋势
        weeks = sorted(weekly_stats.keys())
        if len(weeks) >= 2:
            first_week_avg = weekly_stats[weeks[0]]["avg_rating"]
            last_week_avg = weekly_stats[weeks[-1]]["avg_rating"]
            
            if last_week_avg > first_week_avg + 0.5:
                trend = "上升"
            elif last_week_avg < first_week_avg - 0.5:
                trend = "下降"
            else:
                trend = "稳定"
        else:
            trend = "数据不足"
        
        return {
            "trend": trend,
            "weekly_stats": dict(weekly_stats),
            "recent_count": len(recent_reviews),
            "recent_avg_rating": sum(r.rating for r in recent_reviews) / len(recent_reviews)
        }
    
    def _fetch_platform_reviews(self, restaurant_id: str, platform: str, 
                               limit: int) -> List[Review]:
        """获取指定平台的评价"""
        if platform not in self.api_keys:
            return []
        
        try:
            params = {
                "restaurant_id": restaurant_id,
                "limit": limit,
                "api_key": self.api_keys[platform]
            }
            
            response = requests.get(
                f"{self.base_urls[platform]}/list",
                params=params,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                return self._parse_platform_reviews(data, platform)
            else:
                logger.warning(f"{platform} API调用失败: {response.status_code}")
                return []
                
        except Exception as e:
            logger.error(f"获取{platform}评价失败: {str(e)}")
            return []
    
    def _parse_platform_reviews(self, data: Dict[str, Any], platform: str) -> List[Review]:
        """解析平台评价数据"""
        reviews = []
        
        for item in data.get("reviews", []):
            try:
                review = Review(
                    review_id=item.get("id", ""),
                    platform=platform,
                    restaurant_id=item.get("restaurant_id", ""),
                    user_id=item.get("user_id", ""),
                    user_name=item.get("user_name", "匿名用户"),
                    rating=float(item.get("rating", 0)),
                    content=item.get("content", ""),
                    tags=item.get("tags", []),
                    photos=item.get("photos", []),
                    timestamp=datetime.fromisoformat(item.get("timestamp", "")),
                    helpful_count=int(item.get("helpful_count", 0)),
                    reply_content=item.get("reply_content"),
                    reply_timestamp=datetime.fromisoformat(item.get("reply_timestamp", "")) if item.get("reply_timestamp") else None
                )
                reviews.append(review)
            except Exception as e:
                logger.error(f"解析评价数据失败: {str(e)}")
                continue
        
        return reviews
    
    def _get_local_reviews(self, restaurant_id: str, platform: str) -> List[Review]:
        """获取本地评价数据"""
        # 模拟本地评价数据
        mock_reviews = [
            {
                "id": f"review_001_{platform}",
                "user_id": "user_001",
                "user_name": "美食达人",
                "rating": 4.5,
                "content": "菜品很新鲜，味道不错，服务态度也很好！",
                "tags": ["服务好", "味道好", "环境好"],
                "photos": [],
                "timestamp": datetime.now() - timedelta(days=2),
                "helpful_count": 5
            },
            {
                "id": f"review_002_{platform}",
                "user_id": "user_002", 
                "user_name": "吃货小王",
                "rating": 4.0,
                "content": "价格合理，分量足，就是等位时间有点长。",
                "tags": ["价格合理", "分量足", "等位时间长"],
                "photos": [],
                "timestamp": datetime.now() - timedelta(days=5),
                "helpful_count": 3
            },
            {
                "id": f"review_003_{platform}",
                "user_id": "user_003",
                "user_name": "匿名用户",
                "rating": 3.5,
                "content": "一般般吧，没有特别惊艳的地方。",
                "tags": ["一般", "普通"],
                "photos": [],
                "timestamp": datetime.now() - timedelta(days=10),
                "helpful_count": 1
            }
        ]
        
        reviews = []
        for item in mock_reviews:
            review = Review(
                review_id=item["id"],
                platform=platform,
                restaurant_id=restaurant_id,
                user_id=item["user_id"],
                user_name=item["user_name"],
                rating=item["rating"],
                content=item["content"],
                tags=item["tags"],
                photos=item["photos"],
                timestamp=item["timestamp"],
                helpful_count=item["helpful_count"]
            )
            reviews.append(review)
        
        return reviews
    
    def _calculate_review_summary(self, restaurant_id: str, reviews: List[Review]) -> ReviewSummary:
        """计算评价摘要"""
        if not reviews:
            return None
        
        total_reviews = len(reviews)
        total_rating = sum(r.rating for r in reviews)
        average_rating = total_rating / total_reviews
        
        # 评分分布
        rating_distribution = Counter()
        for review in reviews:
            rating_distribution[int(review.rating)] += 1
        
        # 平台分布
        platform_breakdown = Counter()
        for review in reviews:
            platform_breakdown[review.platform] += 1
        
        # 关键词分析
        keyword_analysis = self.get_keyword_analysis(reviews)
        top_keywords = [kw for kw, _ in keyword_analysis["top_keywords"][:5]]
        
        # 情感分析
        sentiment_analysis = self.analyze_sentiment(reviews)
        sentiment_score = sentiment_analysis["sentiment_score"]
        
        # 近期趋势
        trend_analysis = self.get_recent_trend(restaurant_id)
        recent_trend = trend_analysis.get("trend", "数据不足")
        
        return ReviewSummary(
            restaurant_id=restaurant_id,
            total_reviews=total_reviews,
            average_rating=average_rating,
            rating_distribution=dict(rating_distribution),
            platform_breakdown=dict(platform_breakdown),
            recent_trend=recent_trend,
            top_keywords=top_keywords,
            sentiment_score=sentiment_score,
            last_updated=datetime.now()
        )
    
    def _analyze_single_sentiment(self, text: str) -> float:
        """分析单个评价的情感"""
        if not text:
            return 0.0
        
        positive_count = sum(1 for keyword in self.positive_keywords if keyword in text)
        negative_count = sum(1 for keyword in self.negative_keywords if keyword in text)
        
        total_keywords = positive_count + negative_count
        if total_keywords == 0:
            return 0.0
        
        return (positive_count - negative_count) / total_keywords
    
    def _extract_keywords(self, text: str) -> List[str]:
        """提取关键词"""
        # 简单的关键词提取，实际应用中可以使用更复杂的NLP技术
        keywords = []
        
        # 常见餐饮关键词
        food_keywords = ["好吃", "美味", "新鲜", "辣", "甜", "酸", "咸", "香", "嫩", "脆"]
        service_keywords = ["服务", "态度", "速度", "热情", "专业"]
        environment_keywords = ["环境", "装修", "干净", "舒适", "氛围"]
        price_keywords = ["价格", "便宜", "贵", "实惠", "性价比"]
        
        all_keywords = food_keywords + service_keywords + environment_keywords + price_keywords
        
        for keyword in all_keywords:
            if keyword in text:
                keywords.append(keyword)
        
        return keywords
    
    def get_review_summary_text(self, summary: ReviewSummary) -> str:
        """获取评价摘要文本"""
        text = f"📊 评价摘要：\n"
        text += f"⭐ 总评价数: {summary.total_reviews}\n"
        text += f"🌟 平均评分: {summary.average_rating:.1f}/5.0\n"
        text += f"📈 近期趋势: {summary.recent_trend}\n"
        text += f"😊 情感评分: {summary.sentiment_score:.2f}\n"
        
        # 评分分布
        text += f"\n📊 评分分布：\n"
        for rating in sorted(summary.rating_distribution.keys()):
            count = summary.rating_distribution[rating]
            percentage = count / summary.total_reviews * 100
            text += f"  {rating}星: {count}条 ({percentage:.1f}%)\n"
        
        # 平台分布
        text += f"\n📱 平台分布：\n"
        for platform, count in summary.platform_breakdown.items():
            percentage = count / summary.total_reviews * 100
            text += f"  {platform}: {count}条 ({percentage:.1f}%)\n"
        
        # 热门关键词
        if summary.top_keywords:
            text += f"\n🔥 热门关键词：{', '.join(summary.top_keywords)}\n"
        
        return text 