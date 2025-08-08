import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    """配置类"""
    
    # 豆包API配置 (火山引擎)
    DOUBAO_API_KEY = "de50fc66-395e-4072-bfa5-629c8ed25490"
    DOUBAO_API_URL = "https://ark.cn-beijing.volces.com/api/v3"
    DOUBAO_MODEL = "doubao-seed-1-6-250615"
    
    # 美团API配置（模拟）
    MEITUAN_API_BASE_URL = "https://api.meituan.com"
    MEITUAN_API_KEY = os.getenv("MEITUAN_API_KEY", "")
    
    # 应用配置
    APP_NAME = "美团餐饮服务小助手"
    APP_VERSION = "1.0.0"
    
    # 日志配置
    LOG_LEVEL = "INFO"
    LOG_FILE = "logs/app.log"
    
    # 数据存储配置
    DATA_DIR = "data"
    CACHE_DIR = "cache"
    
    # 用户偏好默认值
    DEFAULT_LOCATION = "北京市朝阳区"
    DEFAULT_RADIUS = 5000  # 米
    DEFAULT_PRICE_RANGE = "50-200"
    DEFAULT_RATING = 4.0
    
    # 定位服务配置
    LOCATION_API_KEY = os.getenv("LOCATION_API_KEY", "")
    LOCATION_SERVICE_URL = "https://api.location.com"
    
    # 推荐系统配置
    RECOMMENDATION_WEIGHTS = {
        "rating": 0.25,
        "distance": 0.2,
        "price_match": 0.15,
        "cuisine_match": 0.25,
        "popularity": 0.1,
        "keyword_match": 0.05
    }
    
    # 区域配置
    SUPPORTED_DISTRICTS = [
        "朝阳区", "海淀区", "西城区", "东城区", "丰台区", "石景山区",
        "顺义区", "通州区", "昌平区", "大兴区", "房山区", "门头沟区",
        "平谷区", "怀柔区", "密云区", "延庆区"
    ]
    
    # 营养分析API配置
    NUTRITION_API_KEY = os.getenv("NUTRITION_API_KEY", "")
    NUTRITION_API_URL = "https://api.nutrition.com"
    
    # 预订服务API配置
    BOOKING_API_KEY = os.getenv("BOOKING_API_KEY", "")
    BOOKING_API_URL = "https://api.booking.com"
    
    # 评价聚合API配置
    DIANPING_API_KEY = os.getenv("DIANPING_API_KEY", "")
    ELEME_API_KEY = os.getenv("ELEME_API_KEY", "") 