"""
全面餐厅数据库 - 1000+家餐厅
按照新标准设计的完整餐厅数据，包含所有必要字段
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.data_models import CuisineType, PriceRange
from typing import List, Dict, Any, Optional
from datetime import datetime, time
import random
import json

class ComprehensiveRestaurant:
    """全面餐厅数据模型"""
    
    def __init__(self, **kwargs):
        # 1. 基础信息 - 餐厅标识
        self.id = kwargs.get('id', '')
        self.name = kwargs.get('name', '')
        self.unique_id = kwargs.get('unique_id', '')  # 商家编码
        self.brand_type = kwargs.get('brand_type', 'independent')  # 连锁/独立店
        self.brand_name = kwargs.get('brand_name', '')  # 品牌名称
        
        # 2. 地理位置
        self.address = kwargs.get('address', '')
        self.latitude = kwargs.get('latitude', 0.0)
        self.longitude = kwargs.get('longitude', 0.0)
        self.district = kwargs.get('district', '')  # 所属商圈/行政区
        self.landmarks = kwargs.get('landmarks', [])  # 附近地标
        self.subway_stations = kwargs.get('subway_stations', [])  # 附近地铁站
        self.transport_info = kwargs.get('transport_info', '')  # 交通提示
        
        # 3. 基础属性
        self.cuisine_type = kwargs.get('cuisine_type', CuisineType.CHINESE)
        self.cuisine_subtags = kwargs.get('cuisine_subtags', [])  # 细分标签
        self.price_range = kwargs.get('price_range', PriceRange.MODERATE)
        self.avg_price_per_person = kwargs.get('avg_price_per_person', 0)  # 人均价格
        self.level = kwargs.get('level', 'mid')  # 档次：经济型/中端/高端
        self.business_hours = kwargs.get('business_hours', {})  # 营业时长
        
        # 4. 服务与体验
        self.seating_types = kwargs.get('seating_types', [])  # 座位类型
        self.capacity = kwargs.get('capacity', 0)  # 容纳人数
        self.special_needs = kwargs.get('special_needs', [])  # 特殊需求支持
        self.service_types = kwargs.get('service_types', [])  # 服务类型
        self.additional_services = kwargs.get('additional_services', [])  # 附加服务
        self.signature_dishes = kwargs.get('signature_dishes', [])  # 招牌菜
        self.seasonal_dishes = kwargs.get('seasonal_dishes', [])  # 季节性菜品
        self.beverage_service = kwargs.get('beverage_service', False)  # 酒水供应
        self.customization_options = kwargs.get('customization_options', [])  # 定制化选项
        
        # 5. 运营与动态数据
        self.current_wait_time = kwargs.get('current_wait_time', 0)  # 当前等位时间
        self.table_availability = kwargs.get('table_availability', 0.0)  # 桌位空闲率
        self.delivery_range = kwargs.get('delivery_range', 0)  # 外卖配送范围
        self.delivery_time = kwargs.get('delivery_time', 0)  # 配送时效
        self.order_status = kwargs.get('order_status', 'normal')  # 接单状态
        self.promotions = kwargs.get('promotions', [])  # 促销活动
        self.partner_channels = kwargs.get('partner_channels', [])  # 合作渠道
        
        # 6. 用户反馈与口碑
        self.overall_rating = kwargs.get('overall_rating', 0.0)  # 综合评分
        self.rating_breakdown = kwargs.get('rating_breakdown', {})  # 细分评分
        self.honor_tags = kwargs.get('honor_tags', [])  # 荣誉标签
        self.user_reviews = kwargs.get('user_reviews', [])  # 用户评价
        self.user_photos = kwargs.get('user_photos', [])  # 用户图片
        self.negative_keywords = kwargs.get('negative_keywords', [])  # 差评高频词
        
        # 7. Agent专属优化字段
        self.recommendation_weight = kwargs.get('recommendation_weight', 1.0)  # 推荐权重
        self.click_rate = kwargs.get('click_rate', 0.0)  # 历史点击率
        self.conversion_rate = kwargs.get('conversion_rate', 0.0)  # 转化率
        self.user_preference_match = kwargs.get('user_preference_match', 0.0)  # 用户偏好匹配度
        self.seasonal_weight = kwargs.get('seasonal_weight', 1.0)  # 季节性权重
        self.district_popularity = kwargs.get('district_popularity', 0.0)  # 商圈热度
        self.ab_test_tags = kwargs.get('ab_test_tags', [])  # AB测试标签
        
        # 8. 其他基础字段
        self.phone = kwargs.get('phone', '')
        self.distance = kwargs.get('distance', 0)
        self.is_open = kwargs.get('is_open', True)
        self.delivery_fee = kwargs.get('delivery_fee', 0.0)
        self.min_order = kwargs.get('min_order', 0.0)
        self.tags = kwargs.get('tags', [])
        self.description = kwargs.get('description', '')
        self.image_url = kwargs.get('image_url', '')
        
    def to_dict(self):
        """转换为字典格式"""
        return {
            # 基础信息
            'id': self.id,
            'name': self.name,
            'unique_id': self.unique_id,
            'brand_type': self.brand_type,
            'brand_name': self.brand_name,
            
            # 地理位置
            'address': self.address,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'district': self.district,
            'landmarks': self.landmarks,
            'subway_stations': self.subway_stations,
            'transport_info': self.transport_info,
            
            # 基础属性
            'cuisine_type': self.cuisine_type,
            'cuisine_subtags': self.cuisine_subtags,
            'price_range': self.price_range,
            'avg_price_per_person': self.avg_price_per_person,
            'level': self.level,
            'business_hours': self.business_hours,
            
            # 服务与体验
            'seating_types': self.seating_types,
            'capacity': self.capacity,
            'special_needs': self.special_needs,
            'service_types': self.service_types,
            'additional_services': self.additional_services,
            'signature_dishes': self.signature_dishes,
            'seasonal_dishes': self.seasonal_dishes,
            'beverage_service': self.beverage_service,
            'customization_options': self.customization_options,
            
            # 运营与动态数据
            'current_wait_time': self.current_wait_time,
            'table_availability': self.table_availability,
            'delivery_range': self.delivery_range,
            'delivery_time': self.delivery_time,
            'order_status': self.order_status,
            'promotions': self.promotions,
            'partner_channels': self.partner_channels,
            
            # 用户反馈与口碑
            'overall_rating': self.overall_rating,
            'rating_breakdown': self.rating_breakdown,
            'honor_tags': self.honor_tags,
            'user_reviews': self.user_reviews,
            'user_photos': self.user_photos,
            'negative_keywords': self.negative_keywords,
            
            # Agent专属优化字段
            'recommendation_weight': self.recommendation_weight,
            'click_rate': self.click_rate,
            'conversion_rate': self.conversion_rate,
            'user_preference_match': self.user_preference_match,
            'seasonal_weight': self.seasonal_weight,
            'district_popularity': self.district_popularity,
            'ab_test_tags': self.ab_test_tags,
            
            # 其他基础字段
            'phone': self.phone,
            'distance': self.distance,
            'is_open': self.is_open,
            'delivery_fee': self.delivery_fee,
            'min_order': self.min_order,
            'tags': self.tags,
            'description': self.description,
            'image_url': self.image_url
        }

# 生成餐厅数据的辅助函数
def generate_coordinates(district: str) -> tuple:
    """根据区域生成坐标"""
    coordinates = {
        "朝阳区": (39.9219, 116.4551),
        "海淀区": (39.9600, 116.2980),
        "西城区": (39.9150, 116.3660),
        "东城区": (39.9280, 116.4160),
        "顺义区": (40.1300, 116.6540),
        "通州区": (39.9020, 116.6560),
        "昌平区": (40.2200, 116.2310),
        "大兴区": (39.7260, 116.3410),
        "丰台区": (39.8580, 116.2870),
        "石景山区": (39.9060, 116.2230)
    }
    base_lat, base_lng = coordinates.get(district, (39.9040, 116.4070))
    # 添加随机偏移
    lat_offset = random.uniform(-0.01, 0.01)
    lng_offset = random.uniform(-0.01, 0.01)
    return (base_lat + lat_offset, base_lng + lng_offset)

def generate_business_hours() -> dict:
    """生成营业时间"""
    return {
        "weekday": "10:00-22:00",
        "weekend": "10:00-22:30",
        "holiday": "10:00-22:00"
    }

def generate_rating_breakdown() -> dict:
    """生成细分评分"""
    return {
        "taste": round(random.uniform(4.0, 5.0), 1),
        "environment": round(random.uniform(3.8, 5.0), 1),
        "service": round(random.uniform(3.8, 5.0), 1),
        "value": round(random.uniform(3.5, 5.0), 1)
    }

def generate_user_reviews() -> list:
    """生成用户评价"""
    review_templates = [
        {"user": "用户A", "rating": 5, "comment": "菜品新鲜，服务很好", "keywords": ["新鲜", "服务好"]},
        {"user": "用户B", "rating": 4, "comment": "味道不错，环境干净", "keywords": ["味道好", "环境干净"]},
        {"user": "用户C", "rating": 4, "comment": "上菜速度快，分量足", "keywords": ["上菜快", "分量足"]},
        {"user": "用户D", "rating": 3, "comment": "价格稍贵，但味道可以", "keywords": ["价格贵", "味道可以"]},
        {"user": "用户E", "rating": 5, "comment": "必吃榜推荐，果然不错", "keywords": ["必吃榜", "推荐"]}
    ]
    return random.sample(review_templates, random.randint(3, 5))

def generate_promotions() -> list:
    """生成促销活动"""
    promotion_templates = [
        {"type": "discount", "description": "新客立减10元", "valid_until": "2024-12-31"},
        {"type": "full_reduction", "description": "满100减20", "valid_until": "2024-12-31"},
        {"type": "group_buy", "description": "团购套餐8折", "valid_until": "2024-12-31"},
        {"type": "member", "description": "会员专享价", "valid_until": "2024-12-31"}
    ]
    return random.sample(promotion_templates, random.randint(0, 2)) 

# 生成1000+家餐厅数据
def generate_comprehensive_restaurants() -> List[ComprehensiveRestaurant]:
    """生成全面的餐厅数据"""
    restaurants = []
    
    # 餐厅名称模板
    restaurant_names = {
        CuisineType.SICHUAN: ["川味轩", "蜀香园", "巴蜀人家", "川菜王", "麻辣香锅", "川味小厨", "蜀都风味", "川菜馆", "麻辣烫", "川味火锅"],
        CuisineType.CANTONESE: ["粤海轩", "广式茶餐厅", "港式茶餐厅", "粤菜馆", "早茶店", "广式烧腊", "港式奶茶", "粤式点心", "广式粥店", "港式餐厅"],
        CuisineType.HOTPOT: ["海底捞", "川式老火锅", "清汤火锅", "麻辣火锅", "小火锅", "火锅城", "火锅店", "火锅王", "火锅轩", "火锅坊"],
        CuisineType.JAPANESE: ["寿司の屋", "日式拉面", "刺身店", "日料店", "和牛烧肉", "日式料理", "寿司店", "拉面馆", "日式餐厅", "和食屋"],
        CuisineType.KOREAN: ["韩式烤肉", "韩国料理", "韩式炸鸡", "韩式火锅", "韩式拌饭", "韩式冷面", "韩式烤肉店", "韩国餐厅", "韩式料理", "韩式小馆"],
        CuisineType.THAI: ["泰式餐厅", "泰国料理", "泰式小厨", "泰味轩", "泰式火锅", "泰式烤肉", "泰国菜馆", "泰式料理店", "泰味坊", "泰式餐厅"],
        CuisineType.VIETNAMESE: ["越式餐厅", "越南料理", "越式小厨", "越味轩", "越南菜馆", "越式料理店", "越味坊", "越南餐厅", "越式小馆", "越南菜"],
        CuisineType.INDIAN: ["印度餐厅", "印度料理", "印式小厨", "印味轩", "印度菜馆", "印式料理店", "印味坊", "印度小馆", "印式餐厅", "印度菜"],
        CuisineType.ITALIAN: ["意式餐厅", "意大利料理", "意式小厨", "意味轩", "意大利菜馆", "意式料理店", "意味坊", "意式小馆", "意大利餐厅", "意式菜"],
        CuisineType.FRENCH: ["法式餐厅", "法国料理", "法式小厨", "法味轩", "法国菜馆", "法式料理店", "法味坊", "法式小馆", "法国餐厅", "法式菜"],
        CuisineType.AMERICAN: ["美式餐厅", "美国料理", "美式小厨", "美味轩", "美国菜馆", "美式料理店", "美味坊", "美式小馆", "美国餐厅", "美式菜"],
        CuisineType.MEXICAN: ["墨式餐厅", "墨西哥料理", "墨式小厨", "墨味轩", "墨西哥菜馆", "墨式料理店", "墨味坊", "墨式小馆", "墨西哥餐厅", "墨式菜"],
        CuisineType.RUSSIAN: ["俄式餐厅", "俄罗斯料理", "俄式小厨", "俄味轩", "俄罗斯菜馆", "俄式料理店", "俄味坊", "俄式小馆", "俄罗斯餐厅", "俄式菜"],
        CuisineType.TURKISH: ["土式餐厅", "土耳其料理", "土式小厨", "土味轩", "土耳其菜馆", "土式料理店", "土味坊", "土式小馆", "土耳其餐厅", "土式菜"],
        CuisineType.LEBANESE: ["黎式餐厅", "黎巴嫩料理", "黎式小厨", "黎味轩", "黎巴嫩菜馆", "黎式料理店", "黎味坊", "黎式小馆", "黎巴嫩餐厅", "黎式菜"],
        CuisineType.GREEK: ["希式餐厅", "希腊料理", "希式小厨", "希味轩", "希腊菜馆", "希式料理店", "希味坊", "希式小馆", "希腊餐厅", "希式菜"],
        CuisineType.SPANISH: ["西式餐厅", "西班牙料理", "西式小厨", "西味轩", "西班牙菜馆", "西式料理店", "西味坊", "西式小馆", "西班牙餐厅", "西式菜"],
        CuisineType.GERMAN: ["德式餐厅", "德国料理", "德式小厨", "德味轩", "德国菜馆", "德式料理店", "德味坊", "德式小馆", "德国餐厅", "德式菜"],
        CuisineType.SHANDONG: ["鲁菜馆", "山东菜馆", "鲁式小厨", "鲁味轩", "山东料理", "鲁式料理店", "鲁味坊", "鲁式小馆", "山东餐厅", "鲁式菜"],
        CuisineType.JIANGSU: ["苏菜馆", "江苏菜馆", "苏式小厨", "苏味轩", "江苏料理", "苏式料理店", "苏味坊", "苏式小馆", "江苏餐厅", "苏式菜"],
        CuisineType.ZHEJIANG: ["浙菜馆", "浙江菜馆", "浙式小厨", "浙味轩", "浙江料理", "浙式料理店", "浙味坊", "浙式小馆", "浙江餐厅", "浙式菜"],
        CuisineType.FUJIAN: ["闽菜馆", "福建菜馆", "闽式小厨", "闽味轩", "福建料理", "闽式料理店", "闽味坊", "闽式小馆", "福建餐厅", "闽式菜"],
        CuisineType.HUNAN: ["湘菜馆", "湖南菜馆", "湘式小厨", "湘味轩", "湖南料理", "湘式料理店", "湘味坊", "湘式小馆", "湖南餐厅", "湘式菜"],
        CuisineType.ANHUI: ["徽菜馆", "安徽菜馆", "徽式小厨", "徽味轩", "安徽料理", "徽式料理店", "徽味坊", "徽式小馆", "安徽餐厅", "徽式菜"],
        CuisineType.BEIJING: ["京菜馆", "北京菜馆", "京式小厨", "京味轩", "北京料理", "京式料理店", "京味坊", "京式小馆", "北京餐厅", "京式菜"],
        CuisineType.DONGBAI: ["东北菜馆", "东北料理", "东北小厨", "东北味轩", "东北菜", "东北料理店", "东北味坊", "东北小馆", "东北餐厅", "东北菜"],
        CuisineType.XINJIANG: ["新疆菜馆", "新疆料理", "新疆小厨", "新疆味轩", "新疆菜", "新疆料理店", "新疆味坊", "新疆小馆", "新疆餐厅", "新疆菜"],
        CuisineType.YUNNAN: ["云南菜馆", "云南料理", "云南小厨", "云南味轩", "云南菜", "云南料理店", "云南味坊", "云南小馆", "云南餐厅", "云南菜"],
        CuisineType.TIBETAN: ["藏餐", "西藏菜馆", "藏式小厨", "藏味轩", "西藏料理", "藏式料理店", "藏味坊", "藏式小馆", "西藏餐厅", "藏式菜"],
        CuisineType.WESTERN: ["西餐厅", "意式餐厅", "法式餐厅", "美式餐厅", "德式餐厅", "西班牙餐厅", "希腊餐厅", "俄式餐厅", "土耳其餐厅", "墨西哥餐厅"],
        CuisineType.CHINESE: ["中餐厅", "家常菜", "小炒店", "炒菜馆", "中餐店", "家常菜馆", "小炒王", "炒菜轩", "中餐轩", "家常菜店"]
    }
    
    # 区域和地址模板
    districts = ["朝阳区", "海淀区", "西城区", "东城区", "顺义区", "通州区", "昌平区", "大兴区", "丰台区", "石景山区"]
    address_templates = {
        "朝阳区": ["三里屯", "国贸", "望京", "建国门", "工体", "朝阳门", "双井", "劲松", "潘家园", "团结湖"],
        "海淀区": ["中关村", "五道口", "清华园", "北大", "西二旗", "上地", "学院路", "知春路", "魏公村", "万柳"],
        "西城区": ["西单", "金融街", "西直门", "宣武门", "复兴门", "德胜门", "什刹海", "后海", "南锣鼓巷", "天安门"],
        "东城区": ["王府井", "东直门", "东单", "崇文门", "前门", "天坛", "雍和宫", "景山", "地安门", "安定门"],
        "顺义区": ["顺义城区", "首都机场", "后沙峪", "天竺", "李桥", "南法信", "马坡", "牛栏山", "高丽营", "木林"],
        "通州区": ["通州城区", "万达广场", "运河公园", "梨园", "九棵树", "果园", "新华大街", "玉桥", "永顺", "宋庄"],
        "昌平区": ["昌平城区", "回龙观", "天通苑", "沙河", "南口", "十三陵", "阳坊", "小汤山", "北七家", "东小口"],
        "大兴区": ["大兴城区", "亦庄", "黄村", "西红门", "旧宫", "瀛海", "庞各庄", "榆垡", "礼贤", "安定"],
        "丰台区": ["丰台城区", "丽泽", "科技园", "花乡", "南苑", "大红门", "方庄", "右安门", "马家堡", "西罗园"],
        "石景山区": ["石景山城区", "万达广场", "首钢园区", "八角", "古城", "苹果园", "金顶街", "模式口", "八大处", "五里坨"]
    }
    
    restaurant_id = 1
    
    # 为每个区域和菜系生成餐厅
    for district in districts:
        for cuisine_type in CuisineType:
            # 根据菜系确定餐厅数量
            if cuisine_type in [CuisineType.CHINESE, CuisineType.SICHUAN, CuisineType.HOTPOT]:
                num_restaurants = random.randint(15, 25)  # 热门菜系
            elif cuisine_type in [CuisineType.JAPANESE, CuisineType.KOREAN, CuisineType.WESTERN]:
                num_restaurants = random.randint(10, 20)  # 中等热门
            else:
                num_restaurants = random.randint(5, 15)  # 其他菜系
            
            for i in range(num_restaurants):
                # 生成餐厅名称
                name_templates = restaurant_names.get(cuisine_type, ["餐厅"])
                name = random.choice(name_templates)
                if cuisine_type != CuisineType.CHINESE:
                    name = f"{name}{random.randint(1, 999)}"
                
                # 生成地址
                address_templates_district = address_templates.get(district, ["城区"])
                address_base = random.choice(address_templates_district)
                address = f"北京市{district}{address_base}{random.randint(1, 999)}号"
                
                # 生成坐标
                lat, lng = generate_coordinates(district)
                
                # 生成价格范围
                if cuisine_type in [CuisineType.FRENCH]:
                    price_range = PriceRange.LUXURY
                    avg_price = random.randint(200, 500)
                    level = "luxury"
                elif cuisine_type in [CuisineType.JAPANESE, CuisineType.WESTERN]:
                    price_range = PriceRange.EXPENSIVE
                    avg_price = random.randint(100, 200)
                    level = "high"
                else:
                    price_range = random.choice([PriceRange.BUDGET, PriceRange.MODERATE, PriceRange.EXPENSIVE])
                    if price_range == PriceRange.BUDGET:
                        avg_price = random.randint(30, 50)
                        level = "budget"
                    elif price_range == PriceRange.MODERATE:
                        avg_price = random.randint(50, 100)
                        level = "mid"
                    else:
                        avg_price = random.randint(100, 200)
                        level = "high"
                
                # 生成评分
                overall_rating = round(random.uniform(3.5, 5.0), 1)
                
                # 生成座位类型
                seating_types = random.sample(["包间", "露天座", "吧台", "卡座", "圆桌", "方桌"], random.randint(2, 4))
                
                # 生成特殊需求支持
                special_needs = random.sample(["儿童椅", "无障碍通道", "宠物友好", "WiFi", "充电宝"], random.randint(2, 4))
                
                # 生成服务类型
                service_types = random.sample(["到店就餐", "外卖", "自提", "预约制"], random.randint(2, 4))
                
                # 生成招牌菜
                signature_dishes = [
                    f"招牌{random.choice(['烤鸭', '水煮鱼', '宫保鸡丁', '麻婆豆腐', '回锅肉', '辣子鸡'])}",
                    f"特色{random.choice(['火锅', '烤肉', '寿司', '拉面', '披萨', '牛排'])}"
                ]
                
                # 创建餐厅对象
                restaurant = ComprehensiveRestaurant(
                    id=f"rest_{restaurant_id:04d}",
                    name=name,
                    unique_id=f"MERCHANT_{restaurant_id:06d}",
                    brand_type=random.choice(["chain", "independent"]),
                    brand_name=name if random.choice([True, False]) else "",
                    
                    address=address,
                    latitude=lat,
                    longitude=lng,
                    district=district,
                    landmarks=[f"附近{random.choice(['商场', '公园', '学校', '医院', '地铁站'])}"],
                    subway_stations=[f"{random.choice(['1号线', '2号线', '4号线', '5号线', '6号线', '10号线'])}{random.choice(['站', '地铁站'])}"],
                    transport_info=f"距离{random.choice(['地铁站', '公交站'])}{random.randint(100, 1000)}米",
                    
                    cuisine_type=cuisine_type,
                    cuisine_subtags=[f"{cuisine_type.value}-{random.choice(['传统', '创新', '精品', '家常'])}"],
                    price_range=price_range,
                    avg_price_per_person=avg_price,
                    level=level,
                    business_hours=generate_business_hours(),
                    
                    seating_types=seating_types,
                    capacity=random.randint(50, 200),
                    special_needs=special_needs,
                    service_types=service_types,
                    additional_services=random.sample(["WiFi", "充电宝", "停车券", "代驾", "寄存"], random.randint(1, 3)),
                    signature_dishes=signature_dishes,
                    seasonal_dishes=[f"季节性{random.choice(['菜品', '汤品', '甜点'])}"],
                    beverage_service=random.choice([True, False]),
                    customization_options=random.sample(["少辣", "素食替换", "无糖", "少盐"], random.randint(1, 3)),
                    
                    current_wait_time=random.randint(0, 60),
                    table_availability=round(random.uniform(0.1, 1.0), 2),
                    delivery_range=random.randint(1000, 5000),
                    delivery_time=random.randint(20, 60),
                    order_status=random.choice(["normal", "busy", "rest"]),
                    promotions=generate_promotions(),
                    partner_channels=random.sample(["美团", "饿了么", "到店核销", "联名卡"], random.randint(1, 3)),
                    
                    overall_rating=overall_rating,
                    rating_breakdown=generate_rating_breakdown(),
                    honor_tags=random.sample(["必吃榜", "黑珍珠", "网红打卡地", "米其林推荐"], random.randint(0, 2)),
                    user_reviews=generate_user_reviews(),
                    user_photos=[f"photo_{random.randint(1, 10)}.jpg"],
                    negative_keywords=random.sample(["排队久", "分量少", "价格贵", "服务慢"], random.randint(0, 2)),
                    
                    recommendation_weight=round(random.uniform(0.5, 2.0), 2),
                    click_rate=round(random.uniform(0.01, 0.1), 3),
                    conversion_rate=round(random.uniform(0.05, 0.3), 3),
                    user_preference_match=round(random.uniform(0.3, 1.0), 2),
                    seasonal_weight=round(random.uniform(0.8, 1.5), 2),
                    district_popularity=round(random.uniform(0.5, 1.0), 2),
                    ab_test_tags=random.sample(["低价优先", "评分优先", "距离优先"], random.randint(0, 1)),
                    
                    phone=f"010-{random.randint(10000000, 99999999)}",
                    distance=random.randint(100, 5000),
                    is_open=random.choice([True, False]),
                    delivery_fee=random.randint(0, 15),
                    min_order=random.randint(15, 100),
                    tags=[cuisine_type.value, level, district],
                    description=f"{name}是一家{cuisine_type.value}餐厅，提供{', '.join(signature_dishes)}等特色菜品。",
                    image_url=f"restaurant_{restaurant_id}.jpg"
                )
                
                restaurants.append(restaurant)
                restaurant_id += 1
    
    return restaurants

# 生成餐厅数据
COMPREHENSIVE_RESTAURANTS = generate_comprehensive_restaurants()

def get_comprehensive_restaurants() -> List[Dict[str, Any]]:
    """获取所有全面餐厅数据"""
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS]

def get_restaurants_by_district_comprehensive(district: str) -> List[Dict[str, Any]]:
    """根据区域获取全面餐厅数据"""
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS 
            if restaurant.district == district]

def get_restaurants_by_cuisine_comprehensive(cuisine_type: CuisineType) -> List[Dict[str, Any]]:
    """根据菜系获取全面餐厅数据"""
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS 
            if restaurant.cuisine_type == cuisine_type]

def get_restaurants_by_price_range_comprehensive(price_range: PriceRange) -> List[Dict[str, Any]]:
    """根据价格范围获取全面餐厅数据"""
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS 
            if restaurant.price_range == price_range]

def get_high_rating_restaurants_comprehensive(min_rating: float = 4.5) -> List[Dict[str, Any]]:
    """获取高评分全面餐厅数据"""
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS 
            if restaurant.overall_rating >= min_rating]

def get_restaurants_by_keyword_comprehensive(keyword: str) -> List[Dict[str, Any]]:
    """根据关键词获取全面餐厅数据"""
    keyword_lower = keyword.lower()
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS 
            if (keyword_lower in restaurant.name.lower() or 
                keyword_lower in " ".join(restaurant.tags).lower() or
                keyword_lower in restaurant.description.lower() or
                keyword_lower in " ".join(restaurant.cuisine_subtags).lower())]

def get_restaurants_by_level_comprehensive(level: str) -> List[Dict[str, Any]]:
    """根据档次获取全面餐厅数据"""
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS 
            if restaurant.level == level]

def get_restaurants_by_service_type_comprehensive(service_type: str) -> List[Dict[str, Any]]:
    """根据服务类型获取全面餐厅数据"""
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS 
            if service_type in restaurant.service_types]

def get_restaurants_by_special_need_comprehensive(special_need: str) -> List[Dict[str, Any]]:
    """根据特殊需求获取全面餐厅数据"""
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS 
            if special_need in restaurant.special_needs]

def get_restaurants_by_partner_channel_comprehensive(channel: str) -> List[Dict[str, Any]]:
    """根据合作渠道获取全面餐厅数据"""
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS 
            if channel in restaurant.partner_channels]

def get_restaurants_by_honor_tag_comprehensive(honor_tag: str) -> List[Dict[str, Any]]:
    """根据荣誉标签获取全面餐厅数据"""
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS 
            if honor_tag in restaurant.honor_tags]

def get_restaurants_by_ab_test_tag_comprehensive(ab_test_tag: str) -> List[Dict[str, Any]]:
    """根据AB测试标签获取全面餐厅数据"""
    return [restaurant.to_dict() for restaurant in COMPREHENSIVE_RESTAURANTS 
            if ab_test_tag in restaurant.ab_test_tags]

# 统计信息
def get_restaurant_statistics() -> Dict[str, Any]:
    """获取餐厅数据统计信息"""
    total_count = len(COMPREHENSIVE_RESTAURANTS)
    
    # 按区域统计
    district_stats = {}
    for restaurant in COMPREHENSIVE_RESTAURANTS:
        district = restaurant.district
        if district not in district_stats:
            district_stats[district] = 0
        district_stats[district] += 1
    
    # 按菜系统计
    cuisine_stats = {}
    for restaurant in COMPREHENSIVE_RESTAURANTS:
        cuisine = restaurant.cuisine_type.value
        if cuisine not in cuisine_stats:
            cuisine_stats[cuisine] = 0
        cuisine_stats[cuisine] += 1
    
    # 按价格范围统计
    price_stats = {}
    for restaurant in COMPREHENSIVE_RESTAURANTS:
        price_range = restaurant.price_range.value
        if price_range not in price_stats:
            price_stats[price_range] = 0
        price_stats[price_range] += 1
    
    # 按档次统计
    level_stats = {}
    for restaurant in COMPREHENSIVE_RESTAURANTS:
        level = restaurant.level
        if level not in level_stats:
            level_stats[level] = 0
        level_stats[level] += 1
    
    return {
        "total_restaurants": total_count,
        "district_distribution": district_stats,
        "cuisine_distribution": cuisine_stats,
        "price_range_distribution": price_stats,
        "level_distribution": level_stats,
        "average_rating": round(sum(r.overall_rating for r in COMPREHENSIVE_RESTAURANTS) / total_count, 2),
        "open_restaurants": sum(1 for r in COMPREHENSIVE_RESTAURANTS if r.is_open),
        "closed_restaurants": sum(1 for r in COMPREHENSIVE_RESTAURANTS if not r.is_open)
    }

# 导出数据到JSON文件
def export_to_json(filename: str = "comprehensive_restaurants.json"):
    """导出餐厅数据到JSON文件"""
    restaurants_data = get_comprehensive_restaurants()
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(restaurants_data, f, ensure_ascii=False, indent=2)
    print(f"餐厅数据已导出到 {filename}")

if __name__ == "__main__":
    # 打印统计信息
    stats = get_restaurant_statistics()
    print("餐厅数据库统计信息:")
    print(f"总餐厅数量: {stats['total_restaurants']}")
    print(f"平均评分: {stats['average_rating']}")
    print(f"营业中餐厅: {stats['open_restaurants']}")
    print(f"休息中餐厅: {stats['closed_restaurants']}")
    
    print("\n按区域分布:")
    for district, count in stats['district_distribution'].items():
        print(f"  {district}: {count}家")
    
    print("\n按菜系分布:")
    for cuisine, count in stats['cuisine_distribution'].items():
        print(f"  {cuisine}: {count}家")
    
    # 导出数据
    export_to_json() 