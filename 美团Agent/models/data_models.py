from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

class CuisineType(str, Enum):
    """菜系类型枚举"""
    # 中国菜系
    CHINESE = "中餐"
    HOTPOT = "火锅"
    SICHUAN = "川菜"
    CANTONESE = "粤菜"
    SHANDONG = "鲁菜"
    JIANGSU = "苏菜"
    ZHEJIANG = "浙菜"
    FUJIAN = "闽菜"
    HUNAN = "湘菜"
    ANHUI = "徽菜"
    BEIJING = "京菜"
    DONGBAI = "东北菜"
    XINJIANG = "新疆菜"
    YUNNAN = "云南菜"
    TIBETAN = "藏餐"
    
    # 国际菜系
    WESTERN = "西餐"
    JAPANESE = "日料"
    KOREAN = "韩料"
    THAI = "泰餐"
    VIETNAMESE = "越餐"
    INDIAN = "印度餐"
    ITALIAN = "意餐"
    FRENCH = "法餐"
    AMERICAN = "美餐"
    MEXICAN = "墨餐"
    RUSSIAN = "俄餐"
    TURKISH = "土耳其餐"
    LEBANESE = "黎巴嫩餐"
    GREEK = "希腊餐"
    SPANISH = "西班牙餐"
    GERMAN = "德餐"
    OTHER = "其他"

class PriceRange(str, Enum):
    """价格范围枚举"""
    BUDGET = "50以下"
    MODERATE = "50-100"
    EXPENSIVE = "100-200"
    LUXURY = "200以上"

class Restaurant(BaseModel):
    """餐厅信息模型"""
    id: str
    name: str
    address: str
    phone: Optional[str] = None
    rating: float = Field(ge=0, le=5)
    price_range: PriceRange
    cuisine_type: CuisineType
    distance: float  # 距离用户位置的距离（米）
    business_hours: str
    is_open: bool
    delivery_fee: float = 0.0
    min_order: float = 0.0
    tags: List[str] = []
    image_url: Optional[str] = None
    description: Optional[str] = None

class MenuItem(BaseModel):
    """菜品信息模型"""
    id: str
    name: str
    price: float
    original_price: Optional[float] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    category: str
    tags: List[str] = []
    is_available: bool = True

class RestaurantDetail(BaseModel):
    """餐厅详细信息模型"""
    restaurant: Restaurant
    menu: List[MenuItem] = []
    promotions: List[Dict[str, Any]] = []
    reviews: List[Dict[str, Any]] = []
    average_rating: float
    total_reviews: int

class UserPreference(BaseModel):
    """用户偏好模型"""
    location: str
    radius: int = 5000  # 搜索半径（米）
    price_range: PriceRange
    min_rating: float = 4.0
    cuisine_types: List[CuisineType] = []
    dietary_restrictions: List[str] = []
    delivery_preference: bool = True

class SearchRequest(BaseModel):
    """搜索请求模型"""
    query: str
    location: str
    radius: Optional[int] = None
    price_range: Optional[PriceRange] = None
    min_rating: Optional[float] = None
    cuisine_type: Optional[CuisineType] = None
    limit: int = 20

class SearchResponse(BaseModel):
    """搜索响应模型"""
    restaurants: List[Restaurant]
    total_count: int
    search_time: float
    query: str

class OrderItem(BaseModel):
    """订单项模型"""
    menu_item: MenuItem
    quantity: int
    special_requests: Optional[str] = None

class Order(BaseModel):
    """订单模型"""
    id: str
    restaurant_id: str
    items: List[OrderItem]
    total_amount: float
    delivery_fee: float
    discount_amount: float = 0.0
    final_amount: float
    delivery_address: str
    contact_phone: str
    estimated_delivery_time: Optional[str] = None
    status: str = "pending"
    created_at: datetime 