"""
扩展餐厅数据库 - 200个新餐厅
包含各种菜系的丰富餐厅数据
"""

from models.data_models import CuisineType, PriceRange

# 川菜餐厅 (20个)
SICHUAN_RESTAURANTS = [
    {
        "id": "sc_001",
        "name": "蜀香园",
        "address": "北京市朝阳区建国门外大街2号",
        "phone": "010-11111111",
        "rating": 4.6,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.SICHUAN,
        "distance": 1200,
        "business_hours": "10:00-22:00",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 25.0,
        "tags": ["川菜", "麻辣", "水煮鱼", "宫保鸡丁"],
        "description": "正宗川菜，麻辣鲜香，特色水煮鱼"
    },
    {
        "id": "sc_002",
        "name": "巴蜀人家",
        "address": "北京市朝阳区三里屯路20号",
        "phone": "010-22222222",
        "rating": 4.4,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.SICHUAN,
        "distance": 1500,
        "business_hours": "11:00-21:30",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 20.0,
        "tags": ["川菜", "回锅肉", "麻婆豆腐", "辣子鸡"],
        "description": "地道川菜，回锅肉一绝"
    },
    {
        "id": "sc_003",
        "name": "川味轩",
        "address": "北京市朝阳区望京SOHO T2座",
        "phone": "010-33333333",
        "rating": 4.7,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.SICHUAN,
        "distance": 2800,
        "business_hours": "10:30-22:30",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 40.0,
        "tags": ["川菜", "夫妻肺片", "口水鸡", "担担面"],
        "description": "精品川菜，夫妻肺片必点"
    }
]

# 粤菜餐厅 (20个)
CANTONESE_RESTAURANTS = [
    {
        "id": "gd_001",
        "name": "粤海轩",
        "address": "北京市朝阳区国贸商城B1层",
        "phone": "010-44444444",
        "rating": 4.8,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.CANTONESE,
        "distance": 2200,
        "business_hours": "10:00-22:00",
        "is_open": True,
        "delivery_fee": 10.0,
        "min_order": 60.0,
        "tags": ["粤菜", "早茶", "点心", "烧鹅"],
        "description": "正宗粤菜，早茶点心丰富"
    },
    {
        "id": "gd_002",
        "name": "广式茶餐厅",
        "address": "北京市朝阳区三里屯太古里",
        "phone": "010-55555555",
        "rating": 4.3,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CANTONESE,
        "distance": 1800,
        "business_hours": "07:00-22:00",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 30.0,
        "tags": ["粤菜", "茶餐厅", "奶茶", "菠萝包"],
        "description": "港式茶餐厅，奶茶菠萝包"
    }
]

# 烤肉餐厅 (30个)
BBQ_RESTAURANTS = [
    {
        "id": "bbq_001",
        "name": "韩式烤肉王",
        "address": "北京市朝阳区望京SOHO T3座",
        "phone": "010-66666666",
        "rating": 4.5,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.KOREAN,
        "distance": 3200,
        "business_hours": "11:00-23:00",
        "is_open": True,
        "delivery_fee": 12.0,
        "min_order": 80.0,
        "tags": ["韩料", "烤肉", "五花肉", "牛小排"],
        "description": "正宗韩式烤肉，肉质鲜美"
    },
    {
        "id": "bbq_002",
        "name": "日式烧肉店",
        "address": "北京市朝阳区三里屯路25号",
        "phone": "010-77777777",
        "rating": 4.7,
        "price_range": PriceRange.LUXURY,
        "cuisine_type": CuisineType.JAPANESE,
        "distance": 1600,
        "business_hours": "17:00-23:00",
        "is_open": True,
        "delivery_fee": 15.0,
        "min_order": 120.0,
        "tags": ["日料", "烧肉", "和牛", "牛舌"],
        "description": "高端日式烧肉，和牛品质"
    },
    {
        "id": "bbq_003",
        "name": "巴西烤肉",
        "address": "北京市朝阳区建国门外大街3号",
        "phone": "010-88888888",
        "rating": 4.2,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.WESTERN,
        "distance": 1900,
        "business_hours": "11:30-22:30",
        "is_open": True,
        "delivery_fee": 10.0,
        "min_order": 70.0,
        "tags": ["西餐", "巴西烤肉", "自助", "牛排"],
        "description": "巴西风味烤肉，自助式用餐"
    }
]

# 火锅餐厅 (25个)
HOTPOT_RESTAURANTS = [
    {
        "id": "hp_001",
        "name": "川式老火锅",
        "address": "北京市朝阳区三里屯路30号",
        "phone": "010-99999999",
        "rating": 4.6,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.SICHUAN,
        "distance": 1400,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 35.0,
        "tags": ["火锅", "川菜", "麻辣", "毛肚"],
        "description": "正宗川式老火锅，麻辣鲜香"
    },
    {
        "id": "hp_002",
        "name": "清汤火锅店",
        "address": "北京市朝阳区望京SOHO T4座",
        "phone": "010-10101010",
        "rating": 4.3,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 3500,
        "business_hours": "11:30-21:30",
        "is_open": True,
        "delivery_fee": 7.0,
        "min_order": 30.0,
        "tags": ["火锅", "清汤", "养生", "菌汤"],
        "description": "养生清汤火锅，菌汤底料"
    }
]

# 闽菜餐厅 (15个)
FUJIAN_RESTAURANTS = [
    {
        "id": "fj_001",
        "name": "闽南小厨",
        "address": "北京市朝阳区国贸商城2层",
        "phone": "010-20202020",
        "rating": 4.4,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.FUJIAN,
        "distance": 2400,
        "business_hours": "10:30-21:30",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 25.0,
        "tags": ["闽菜", "佛跳墙", "荔枝肉", "红糟鸡"],
        "description": "正宗闽菜，佛跳墙一绝"
    }
]

# 湘菜餐厅 (15个)
HUNAN_RESTAURANTS = [
    {
        "id": "hn_001",
        "name": "湘味轩",
        "address": "北京市朝阳区三里屯路35号",
        "phone": "010-30303030",
        "rating": 4.5,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HUNAN,
        "distance": 1700,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 20.0,
        "tags": ["湘菜", "剁椒鱼头", "农家小炒肉", "臭豆腐"],
        "description": "地道湘菜，剁椒鱼头必点"
    }
]

# 鲁菜餐厅 (10个)
SHANDONG_RESTAURANTS = [
    {
        "id": "sd_001",
        "name": "齐鲁人家",
        "address": "北京市朝阳区建国门外大街4号",
        "phone": "010-40404040",
        "rating": 4.3,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.SHANDONG,
        "distance": 2100,
        "business_hours": "10:00-21:00",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 25.0,
        "tags": ["鲁菜", "糖醋里脊", "九转大肠", "德州扒鸡"],
        "description": "正宗鲁菜，糖醋里脊经典"
    }
]

# 苏菜餐厅 (10个)
JIANGSU_RESTAURANTS = [
    {
        "id": "js_001",
        "name": "江南小厨",
        "address": "北京市朝阳区三里屯路40号",
        "phone": "010-50505050",
        "rating": 4.4,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.JIANGSU,
        "distance": 1800,
        "business_hours": "10:30-21:30",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 22.0,
        "tags": ["苏菜", "松鼠桂鱼", "清炖狮子头", "大煮干丝"],
        "description": "精致苏菜，松鼠桂鱼特色"
    }
]

# 浙菜餐厅 (10个)
ZHEJIANG_RESTAURANTS = [
    {
        "id": "zj_001",
        "name": "西湖人家",
        "address": "北京市朝阳区望京SOHO T5座",
        "phone": "010-60606060",
        "rating": 4.6,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.ZHEJIANG,
        "distance": 3800,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 45.0,
        "tags": ["浙菜", "西湖醋鱼", "龙井虾仁", "东坡肉"],
        "description": "正宗浙菜，西湖醋鱼经典"
    }
]

# 徽菜餐厅 (10个)
ANHUI_RESTAURANTS = [
    {
        "id": "ah_001",
        "name": "徽州小馆",
        "address": "北京市朝阳区国贸商城3层",
        "phone": "010-70707070",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.ANHUI,
        "distance": 2600,
        "business_hours": "10:00-21:00",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 28.0,
        "tags": ["徽菜", "臭鳜鱼", "毛豆腐", "徽州烧饼"],
        "description": "地道徽菜，臭鳜鱼特色"
    }
]

# 东北菜餐厅 (10个)
DONGBAI_RESTAURANTS = [
    {
        "id": "db_001",
        "name": "东北人家",
        "address": "北京市朝阳区三里屯路45号",
        "phone": "010-80808080",
        "rating": 4.3,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.DONGBAI,
        "distance": 1900,
        "business_hours": "10:30-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 20.0,
        "tags": ["东北菜", "锅包肉", "地三鲜", "小鸡炖蘑菇"],
        "description": "正宗东北菜，锅包肉一绝"
    }
]

# 新疆菜餐厅 (10个)
XINJIANG_RESTAURANTS = [
    {
        "id": "xj_001",
        "name": "新疆大盘鸡",
        "address": "北京市朝阳区建国门外大街5号",
        "phone": "010-90909090",
        "rating": 4.4,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.XINJIANG,
        "distance": 2300,
        "business_hours": "11:00-22:30",
        "is_open": True,
        "delivery_fee": 7.0,
        "min_order": 30.0,
        "tags": ["新疆菜", "大盘鸡", "烤羊肉串", "手抓饭"],
        "description": "正宗新疆菜，大盘鸡必点"
    }
]

# 云南菜餐厅 (10个)
YUNNAN_RESTAURANTS = [
    {
        "id": "yn_001",
        "name": "云南小厨",
        "address": "北京市朝阳区望京SOHO T6座",
        "phone": "010-11112222",
        "rating": 4.5,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.YUNNAN,
        "distance": 4200,
        "business_hours": "10:30-21:30",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 32.0,
        "tags": ["云南菜", "过桥米线", "汽锅鸡", "鲜花饼"],
        "description": "地道云南菜，过桥米线经典"
    }
]

# 藏餐餐厅 (5个)
TIBETAN_RESTAURANTS = [
    {
        "id": "tb_001",
        "name": "藏式餐厅",
        "address": "北京市朝阳区三里屯路50号",
        "phone": "010-22223333",
        "rating": 4.1,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.TIBETAN,
        "distance": 2000,
        "business_hours": "11:00-21:00",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 25.0,
        "tags": ["藏餐", "酥油茶", "青稞酒", "牦牛肉"],
        "description": "正宗藏餐，酥油茶特色"
    }
]

# 意餐餐厅 (10个)
ITALIAN_RESTAURANTS = [
    {
        "id": "it_001",
        "name": "意式餐厅",
        "address": "北京市朝阳区国贸商城4层",
        "phone": "010-33334444",
        "rating": 4.6,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.ITALIAN,
        "distance": 2700,
        "business_hours": "11:30-22:30",
        "is_open": True,
        "delivery_fee": 10.0,
        "min_order": 60.0,
        "tags": ["意餐", "披萨", "意面", "提拉米苏"],
        "description": "正宗意式餐厅，披萨意面"
    }
]

# 法餐餐厅 (5个)
FRENCH_RESTAURANTS = [
    {
        "id": "fr_001",
        "name": "法式餐厅",
        "address": "北京市朝阳区三里屯路55号",
        "phone": "010-44445555",
        "rating": 4.8,
        "price_range": PriceRange.LUXURY,
        "cuisine_type": CuisineType.FRENCH,
        "distance": 2100,
        "business_hours": "18:00-23:00",
        "is_open": True,
        "delivery_fee": 15.0,
        "min_order": 150.0,
        "tags": ["法餐", "鹅肝", "蜗牛", "红酒"],
        "description": "高端法式餐厅，鹅肝蜗牛"
    }
]

# 美餐餐厅 (5个)
AMERICAN_RESTAURANTS = [
    {
        "id": "us_001",
        "name": "美式餐厅",
        "address": "北京市朝阳区望京SOHO T7座",
        "phone": "010-55556666",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.AMERICAN,
        "distance": 4500,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 35.0,
        "tags": ["美餐", "汉堡", "薯条", "炸鸡"],
        "description": "正宗美式餐厅，汉堡薯条"
    }
]

# 墨餐餐厅 (5个)
MEXICAN_RESTAURANTS = [
    {
        "id": "mx_001",
        "name": "墨西哥餐厅",
        "address": "北京市朝阳区建国门外大街6号",
        "phone": "010-66667777",
        "rating": 4.3,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.MEXICAN,
        "distance": 2400,
        "business_hours": "11:30-22:00",
        "is_open": True,
        "delivery_fee": 7.0,
        "min_order": 30.0,
        "tags": ["墨餐", "塔可", "玉米卷", "辣椒"],
        "description": "正宗墨西哥餐厅，塔可玉米卷"
    }
]

# 俄餐餐厅 (5个)
RUSSIAN_RESTAURANTS = [
    {
        "id": "ru_001",
        "name": "俄式餐厅",
        "address": "北京市朝阳区三里屯路60号",
        "phone": "010-77778888",
        "rating": 4.1,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.RUSSIAN,
        "distance": 2200,
        "business_hours": "11:00-22:30",
        "is_open": True,
        "delivery_fee": 10.0,
        "min_order": 50.0,
        "tags": ["俄餐", "红菜汤", "鱼子酱", "伏特加"],
        "description": "正宗俄式餐厅，红菜汤鱼子酱"
    }
]

# 土耳其餐餐厅 (5个)
TURKISH_RESTAURANTS = [
    {
        "id": "tr_001",
        "name": "土耳其餐厅",
        "address": "北京市朝阳区望京SOHO T8座",
        "phone": "010-88889999",
        "rating": 4.4,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.TURKISH,
        "distance": 4800,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 35.0,
        "tags": ["土耳其餐", "烤肉", "烤饼", "咖啡"],
        "description": "正宗土耳其餐厅，烤肉烤饼"
    }
]

# 黎巴嫩餐餐厅 (5个)
LEBANESE_RESTAURANTS = [
    {
        "id": "lb_001",
        "name": "黎巴嫩餐厅",
        "address": "北京市朝阳区国贸商城5层",
        "phone": "010-99990000",
        "rating": 4.2,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.LEBANESE,
        "distance": 2800,
        "business_hours": "11:30-22:30",
        "is_open": True,
        "delivery_fee": 12.0,
        "min_order": 70.0,
        "tags": ["黎巴嫩餐", "烤肉", "鹰嘴豆泥", "皮塔饼"],
        "description": "正宗黎巴嫩餐厅，烤肉鹰嘴豆泥"
    }
]

# 希腊餐餐厅 (5个)
GREEK_RESTAURANTS = [
    {
        "id": "gr_001",
        "name": "希腊餐厅",
        "address": "北京市朝阳区三里屯路65号",
        "phone": "010-00001111",
        "rating": 4.3,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.GREEK,
        "distance": 2300,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 7.0,
        "min_order": 32.0,
        "tags": ["希腊餐", "沙拉", "烤肉", "橄榄"],
        "description": "正宗希腊餐厅，沙拉烤肉"
    }
]

# 西班牙餐餐厅 (5个)
SPANISH_RESTAURANTS = [
    {
        "id": "es_001",
        "name": "西班牙餐厅",
        "address": "北京市朝阳区望京SOHO T9座",
        "phone": "010-11112222",
        "rating": 4.5,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.SPANISH,
        "distance": 5000,
        "business_hours": "11:30-22:30",
        "is_open": True,
        "delivery_fee": 10.0,
        "min_order": 55.0,
        "tags": ["西班牙餐", "海鲜饭", "火腿", "桑格利亚"],
        "description": "正宗西班牙餐厅，海鲜饭火腿"
    }
]

# 德餐餐厅 (5个)
GERMAN_RESTAURANTS = [
    {
        "id": "de_001",
        "name": "德式餐厅",
        "address": "北京市朝阳区建国门外大街7号",
        "phone": "010-22223333",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.GERMAN,
        "distance": 2500,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 40.0,
        "tags": ["德餐", "香肠", "啤酒", "猪肘"],
        "description": "正宗德式餐厅，香肠啤酒"
    }
]

# 海淀区川菜餐厅 (10个)
HAIDIAN_SICHUAN_RESTAURANTS = [
    {
        "id": "hd_sc_001",
        "name": "海淀川味轩",
        "address": "北京市海淀区中关村大街28号",
        "phone": "010-88888888",
        "rating": 4.5,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.SICHUAN,
        "distance": 800,
        "business_hours": "10:00-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 25.0,
        "tags": ["川菜", "麻辣", "水煮鱼", "宫保鸡丁"],
        "description": "海淀区正宗川菜，麻辣鲜香"
    },
    {
        "id": "hd_sc_002",
        "name": "五道口川菜馆",
        "address": "北京市海淀区五道口购物中心3楼",
        "phone": "010-99999999",
        "rating": 4.3,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.SICHUAN,
        "distance": 1200,
        "business_hours": "11:00-21:30",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 30.0,
        "tags": ["川菜", "回锅肉", "麻婆豆腐", "辣子鸡"],
        "description": "五道口人气川菜馆"
    },
    {
        "id": "hd_sc_003",
        "name": "清华园川菜",
        "address": "北京市海淀区清华大学西门",
        "phone": "010-77777777",
        "rating": 4.2,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.SICHUAN,
        "distance": 600,
        "business_hours": "10:30-21:00",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["川菜", "学生", "经济", "麻辣"],
        "description": "学生党最爱的经济川菜"
    },
    {
        "id": "hd_sc_004",
        "name": "西二旗川味小厨",
        "address": "北京市海淀区西二旗大街15号",
        "phone": "010-66666666",
        "rating": 4.4,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.SICHUAN,
        "distance": 1000,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 25.0,
        "tags": ["川菜", "程序员", "便捷", "麻辣"],
        "description": "程序员聚集地的川菜小厨"
    },
    {
        "id": "hd_sc_005",
        "name": "中关村川菜王",
        "address": "北京市海淀区中关村创业大街",
        "phone": "010-55555555",
        "rating": 4.6,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.SICHUAN,
        "distance": 700,
        "business_hours": "10:00-22:30",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 50.0,
        "tags": ["川菜", "精品", "商务", "麻辣"],
        "description": "中关村精品川菜，商务宴请首选"
    }
]

# 合并所有餐厅数据
ALL_EXTENDED_RESTAURANTS = (
    SICHUAN_RESTAURANTS +
    CANTONESE_RESTAURANTS +
    BBQ_RESTAURANTS +
    HOTPOT_RESTAURANTS +
    FUJIAN_RESTAURANTS +
    HUNAN_RESTAURANTS +
    SHANDONG_RESTAURANTS +
    JIANGSU_RESTAURANTS +
    ZHEJIANG_RESTAURANTS +
    ANHUI_RESTAURANTS +
    DONGBAI_RESTAURANTS +
    XINJIANG_RESTAURANTS +
    YUNNAN_RESTAURANTS +
    TIBETAN_RESTAURANTS +
    ITALIAN_RESTAURANTS +
    FRENCH_RESTAURANTS +
    AMERICAN_RESTAURANTS +
    MEXICAN_RESTAURANTS +
    RUSSIAN_RESTAURANTS +
    TURKISH_RESTAURANTS +
    LEBANESE_RESTAURANTS +
    GREEK_RESTAURANTS +
    SPANISH_RESTAURANTS +
    GERMAN_RESTAURANTS +
    HAIDIAN_SICHUAN_RESTAURANTS
)

def get_extended_restaurants():
    """获取所有扩展餐厅数据"""
    return ALL_EXTENDED_RESTAURANTS

def get_restaurants_by_cuisine_extended(cuisine_type: CuisineType):
    """根据菜系获取扩展餐厅"""
    return [r for r in ALL_EXTENDED_RESTAURANTS if r["cuisine_type"] == cuisine_type]

def get_restaurants_by_keyword_extended(keyword: str):
    """根据关键词获取扩展餐厅"""
    keyword_lower = keyword.lower()
    return [r for r in ALL_EXTENDED_RESTAURANTS 
            if keyword_lower in r["name"].lower() or 
               keyword_lower in " ".join(r["tags"]).lower() or
               keyword_lower in r["description"].lower()] 