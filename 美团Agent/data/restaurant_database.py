"""
北京各区域餐厅数据库
按区域分类的丰富餐厅数据
"""

from models.data_models import CuisineType, PriceRange

# 朝阳区餐厅数据
CHAOYANG_RESTAURANTS = [
    {
        "id": "cy_001",
        "name": "川味小厨",
        "address": "北京市朝阳区三里屯SOHO 1号楼101",
        "phone": "010-12345678",
        "rating": 4.5,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.SICHUAN,
        "distance": 800,
        "business_hours": "10:00-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 20.0,
        "tags": ["川菜", "辣", "家常菜"],
        "description": "正宗川菜，麻辣鲜香"
    },
    {
        "id": "cy_002",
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
        "description": "新鲜日料，匠心制作"
    },
    {
        "id": "cy_003",
        "name": "国贸烤鸭店",
        "address": "北京市朝阳区建国门外大街1号国贸商城",
        "phone": "010-11223344",
        "rating": 4.6,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 2500,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 10.0,
        "min_order": 80.0,
        "tags": ["烤鸭", "京菜", "传统"],
        "description": "正宗北京烤鸭，皮酥肉嫩"
    },
    {
        "id": "cy_004",
        "name": "望京韩式烤肉",
        "address": "北京市朝阳区望京SOHO T1座",
        "phone": "010-55667788",
        "rating": 4.4,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.KOREAN,
        "distance": 3500,
        "business_hours": "11:00-23:00",
        "is_open": True,
        "delivery_fee": 12.0,
        "min_order": 100.0,
        "tags": ["韩料", "烤肉", "泡菜"],
        "description": "正宗韩式烤肉，肉质鲜美"
    },
    {
        "id": "cy_005",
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
        "description": "正宗泰式风味，酸辣开胃"
    },
    {
        "id": "cy_006",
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
        "description": "正宗意大利美食"
    },
    {
        "id": "cy_007",
        "name": "粤式茶餐厅",
        "address": "北京市朝阳区工体北路8号",
        "phone": "010-55667788",
        "rating": 4.1,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 2000,
        "business_hours": "07:00-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 25.0,
        "tags": ["粤菜", "早茶", "点心"],
        "description": "正宗粤式早茶，点心精致"
    },
    {
        "id": "cy_008",
        "name": "印度咖喱屋",
        "address": "北京市朝阳区建国门外大街1号",
        "phone": "010-99887766",
        "rating": 4.0,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.INDIAN,
        "distance": 2500,
        "business_hours": "11:00-21:30",
        "is_open": True,
        "delivery_fee": 7.0,
        "min_order": 35.0,
        "tags": ["印度餐", "咖喱", "烤饼"],
        "description": "正宗印度咖喱，香料浓郁"
    },
    {
        "id": "cy_009",
        "name": "三里屯海底捞",
        "address": "北京市朝阳区三里屯太古里南区S3-11",
        "phone": "010-11112222",
        "rating": 4.7,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 1000,
        "business_hours": "10:00-23:00",
        "is_open": True,
        "delivery_fee": 12.0,
        "min_order": 100.0,
        "tags": ["火锅", "海底捞", "服务好"],
        "description": "海底捞火锅，服务一流，环境优雅"
    },
    {
        "id": "cy_010",
        "name": "望京川式火锅",
        "address": "北京市朝阳区望京SOHO T2座",
        "phone": "010-22223333",
        "rating": 4.4,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 3200,
        "business_hours": "11:00-22:30",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 50.0,
        "tags": ["火锅", "川菜", "麻辣"],
        "description": "正宗川式火锅，麻辣鲜香"
    },
    {
        "id": "cy_011",
        "name": "国贸小火锅",
        "address": "北京市朝阳区建国门外大街1号国贸商城B1",
        "phone": "010-33334444",
        "rating": 4.2,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 2400,
        "business_hours": "11:30-21:30",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 30.0,
        "tags": ["火锅", "小火锅", "经济"],
        "description": "经济实惠的小火锅，适合一人食"
    },
    {
        "id": "cy_012",
        "name": "朝阳区经济火锅",
        "address": "北京市朝阳区朝阳门外大街",
        "phone": "010-44445555",
        "rating": 4.0,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 1800,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 25.0,
        "tags": ["火锅", "经济", "实惠"],
        "description": "朝阳区经济实惠火锅店，性价比高"
    },
    {
        "id": "cy_013",
        "name": "工体附近小火锅",
        "address": "北京市朝阳区工人体育场附近",
        "phone": "010-55556666",
        "rating": 4.1,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 2200,
        "business_hours": "11:30-21:30",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["火锅", "小火锅", "工体", "经济"],
        "description": "工体附近经济小火锅，适合年轻人"
    }
]

# 海淀区餐厅数据
HAIDIAN_RESTAURANTS = [
    {
        "id": "hd_001",
        "name": "中关村科技餐厅",
        "address": "北京市海淀区中关村大街1号",
        "phone": "010-12345678",
        "rating": 4.3,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 500,
        "business_hours": "10:00-21:00",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["快餐", "科技", "便捷"],
        "description": "科技园区便捷餐厅"
    },
    {
        "id": "hd_002",
        "name": "五道口日料",
        "address": "北京市海淀区五道口购物中心",
        "phone": "010-87654321",
        "rating": 4.6,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.JAPANESE,
        "distance": 1200,
        "business_hours": "11:00-21:30",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 50.0,
        "tags": ["日料", "寿司", "拉面"],
        "description": "正宗日式料理"
    },
    {
        "id": "hd_003",
        "name": "清华园食堂",
        "address": "北京市海淀区清华大学",
        "phone": "010-11223344",
        "rating": 4.0,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 800,
        "business_hours": "06:30-22:00",
        "is_open": True,
        "delivery_fee": 3.0,
        "min_order": 15.0,
        "tags": ["食堂", "学生", "经济"],
        "description": "清华大学食堂，经济实惠"
    },
    {
        "id": "hd_004",
        "name": "北大燕园餐厅",
        "address": "北京市海淀区北京大学",
        "phone": "010-55667788",
        "rating": 4.1,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 1000,
        "business_hours": "06:30-22:00",
        "is_open": True,
        "delivery_fee": 3.0,
        "min_order": 15.0,
        "tags": ["食堂", "学生", "经济"],
        "description": "北京大学食堂，品种丰富"
    },
    {
        "id": "hd_005",
        "name": "西二旗程序员餐厅",
        "address": "北京市海淀区西二旗大街",
        "phone": "010-99887766",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 1500,
        "business_hours": "10:00-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 25.0,
        "tags": ["程序员", "科技", "便捷"],
        "description": "程序员聚集地，快速便捷"
    },
    {
        "id": "hd_006",
        "name": "中关村火锅城",
        "address": "北京市海淀区中关村大街15号",
        "phone": "010-11112222",
        "rating": 4.4,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 600,
        "business_hours": "11:00-22:30",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 30.0,
        "tags": ["火锅", "川菜", "麻辣"],
        "description": "正宗川式火锅，麻辣鲜香"
    },
    {
        "id": "hd_007",
        "name": "五道口海底捞",
        "address": "北京市海淀区五道口购物中心5楼",
        "phone": "010-22223333",
        "rating": 4.7,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 1300,
        "business_hours": "10:00-23:00",
        "is_open": True,
        "delivery_fee": 10.0,
        "min_order": 80.0,
        "tags": ["火锅", "海底捞", "服务好"],
        "description": "海底捞火锅，服务一流"
    },
    {
        "id": "hd_008",
        "name": "清华园小火锅",
        "address": "北京市海淀区清华大学东门",
        "phone": "010-33334444",
        "rating": 4.1,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 900,
        "business_hours": "11:30-21:30",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["火锅", "学生", "经济"],
        "description": "学生党最爱的小火锅"
    },
    {
        "id": "hd_009",
        "name": "中关村面馆",
        "address": "北京市海淀区中关村大街25号",
        "phone": "010-44445555",
        "rating": 4.3,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 700,
        "business_hours": "07:00-22:00",
        "is_open": True,
        "delivery_fee": 3.0,
        "min_order": 15.0,
        "tags": ["面食", "面条", "油泼面", "炸酱面", "经济"],
        "description": "正宗陕西面食，油泼面、炸酱面"
    },
    {
        "id": "hd_010",
        "name": "五道口拉面馆",
        "address": "北京市海淀区五道口购物中心2楼",
        "phone": "010-55556666",
        "rating": 4.5,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 1100,
        "business_hours": "10:00-21:30",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 25.0,
        "tags": ["拉面", "面条", "牛肉面", "羊肉面", "面食"],
        "description": "正宗兰州拉面，汤鲜面劲道"
    },
    {
        "id": "hd_011",
        "name": "清华园面食店",
        "address": "北京市海淀区清华大学南门",
        "phone": "010-66667777",
        "rating": 4.2,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 850,
        "business_hours": "06:30-21:00",
        "is_open": True,
        "delivery_fee": 3.0,
        "min_order": 12.0,
        "tags": ["面食", "学生", "经济", "刀削面", "阳春面"],
        "description": "学生党最爱的面食店，刀削面、阳春面"
    }
]

# 西城区餐厅数据
XICHENG_RESTAURANTS = [
    {
        "id": "xc_001",
        "name": "西单烤鸭店",
        "address": "北京市西城区西单北大街120号",
        "phone": "010-12345678",
        "rating": 4.7,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 300,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 60.0,
        "tags": ["烤鸭", "京菜", "传统"],
        "description": "西单老字号烤鸭店"
    },
    {
        "id": "xc_002",
        "name": "西直门火锅",
        "address": "北京市西城区西直门外大街",
        "phone": "010-87654321",
        "rating": 4.4,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 800,
        "business_hours": "11:00-23:00",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 30.0,
        "tags": ["火锅", "川菜", "麻辣"],
        "description": "正宗川式火锅"
    },
    {
        "id": "xc_004",
        "name": "西城区经济火锅",
        "address": "北京市西城区西单北大街",
        "phone": "010-66667777",
        "rating": 4.0,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 600,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 25.0,
        "tags": ["火锅", "经济", "实惠"],
        "description": "西城区经济实惠火锅店"
    },
    {
        "id": "xc_003",
        "name": "金融街西餐厅",
        "address": "北京市西城区金融街购物中心",
        "phone": "010-11223344",
        "rating": 4.5,
        "price_range": PriceRange.LUXURY,
        "cuisine_type": CuisineType.WESTERN,
        "distance": 1200,
        "business_hours": "11:30-22:30",
        "is_open": True,
        "delivery_fee": 15.0,
        "min_order": 150.0,
        "tags": ["西餐", "商务", "高端"],
        "description": "金融街高端西餐厅"
    }
]

# 东城区餐厅数据
DONGCHENG_RESTAURANTS = [
    {
        "id": "dc_001",
        "name": "王府井全聚德",
        "address": "北京市东城区王府井大街30号",
        "phone": "010-12345678",
        "rating": 4.8,
        "price_range": PriceRange.LUXURY,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 200,
        "business_hours": "10:30-22:00",
        "is_open": True,
        "delivery_fee": 12.0,
        "min_order": 100.0,
        "tags": ["烤鸭", "老字号", "传统"],
        "description": "王府井全聚德烤鸭店"
    },
    {
        "id": "dc_002",
        "name": "天安门附近餐厅",
        "address": "北京市东城区天安门广场附近",
        "phone": "010-87654321",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 500,
        "business_hours": "10:00-21:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 25.0,
        "tags": ["景点", "游客", "便捷"],
        "description": "天安门附近便捷餐厅"
    },
    {
        "id": "dc_003",
        "name": "东直门日料",
        "address": "北京市东城区东直门内大街",
        "phone": "010-11223344",
        "rating": 4.4,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.JAPANESE,
        "distance": 800,
        "business_hours": "11:00-21:30",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 50.0,
        "tags": ["日料", "寿司", "刺身"],
        "description": "东直门正宗日料"
    },
    {
        "id": "dc_004",
        "name": "王府井火锅店",
        "address": "北京市东城区王府井大街",
        "phone": "010-77778888",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 400,
        "business_hours": "11:00-22:30",
        "is_open": True,
        "delivery_fee": 7.0,
        "min_order": 40.0,
        "tags": ["火锅", "王府井", "游客"],
        "description": "王府井附近火锅店，适合游客"
    },
    {
        "id": "dc_005",
        "name": "东城区小火锅",
        "address": "北京市东城区东直门南小街",
        "phone": "010-88889999",
        "rating": 4.0,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 1000,
        "business_hours": "11:30-21:30",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["火锅", "小火锅", "经济"],
        "description": "东城区经济小火锅"
    }
]

# 顺义区餐厅数据
SHUNYI_RESTAURANTS = [
    {
        "id": "sy_001",
        "name": "顺义城区川菜馆",
        "address": "北京市顺义区顺义城区中心",
        "phone": "010-12345678",
        "rating": 4.3,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 300,
        "business_hours": "10:00-22:00",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["川菜", "家常", "实惠"],
        "description": "顺义城区正宗川菜"
    },
    {
        "id": "sy_002",
        "name": "顺义机场附近餐厅",
        "address": "北京市顺义区首都机场附近",
        "phone": "010-87654321",
        "rating": 4.1,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 1500,
        "business_hours": "06:00-24:00",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 30.0,
        "tags": ["机场", "24小时", "便捷"],
        "description": "首都机场附近24小时餐厅"
    },
    {
        "id": "sy_003",
        "name": "顺义别墅区西餐厅",
        "address": "北京市顺义区别墅区",
        "phone": "010-11223344",
        "rating": 4.6,
        "price_range": PriceRange.LUXURY,
        "cuisine_type": CuisineType.WESTERN,
        "distance": 2000,
        "business_hours": "11:30-22:30",
        "is_open": True,
        "delivery_fee": 15.0,
        "min_order": 150.0,
        "tags": ["西餐", "高端", "别墅区"],
        "description": "顺义别墅区高端西餐厅"
    },
    {
        "id": "sy_004",
        "name": "顺义农家乐",
        "address": "北京市顺义区农村地区",
        "phone": "010-55667788",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 3000,
        "business_hours": "10:00-21:00",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 40.0,
        "tags": ["农家乐", "土菜", "生态"],
        "description": "顺义农村生态农家乐"
    },
    {
        "id": "sy_005",
        "name": "顺义机场火锅",
        "address": "北京市顺义区首都机场附近",
        "phone": "010-11112222",
        "rating": 4.0,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 1800,
        "business_hours": "06:00-24:00",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 45.0,
        "tags": ["火锅", "机场", "24小时"],
        "description": "首都机场附近24小时火锅店"
    },
    {
        "id": "sy_006",
        "name": "顺义城区小火锅",
        "address": "北京市顺义区顺义城区中心",
        "phone": "010-22223333",
        "rating": 4.1,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 400,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["火锅", "小火锅", "经济"],
        "description": "顺义城区经济小火锅"
    }
]

# 通州区餐厅数据
TONGZHOU_RESTAURANTS = [
    {
        "id": "tz_001",
        "name": "通州万达美食广场",
        "address": "北京市通州区万达广场",
        "phone": "010-12345678",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 500,
        "business_hours": "10:00-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 25.0,
        "tags": ["美食广场", "多样", "便捷"],
        "description": "通州万达美食广场"
    },
    {
        "id": "tz_002",
        "name": "通州运河边餐厅",
        "address": "北京市通州区运河公园附近",
        "phone": "010-87654321",
        "rating": 4.4,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 800,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 50.0,
        "tags": ["运河", "景观", "特色"],
        "description": "通州运河边景观餐厅"
    },
    {
        "id": "tz_003",
        "name": "通州万达火锅",
        "address": "北京市通州区万达广场",
        "phone": "010-33334444",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 600,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 35.0,
        "tags": ["火锅", "万达", "购物"],
        "description": "通州万达广场火锅店"
    },
    {
        "id": "tz_004",
        "name": "通州经济火锅",
        "address": "北京市通州区通州城区",
        "phone": "010-44445555",
        "rating": 4.0,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 300,
        "business_hours": "11:30-21:30",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["火锅", "经济", "实惠"],
        "description": "通州城区经济实惠火锅店"
    }
]

# 昌平区餐厅数据
CHANGPING_RESTAURANTS = [
    {
        "id": "cp_001",
        "name": "昌平城区家常菜",
        "address": "北京市昌平区昌平城区",
        "phone": "010-12345678",
        "rating": 4.1,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 400,
        "business_hours": "10:00-21:00",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["家常菜", "实惠", "本地"],
        "description": "昌平城区家常菜馆"
    },
    {
        "id": "cp_002",
        "name": "十三陵农家乐",
        "address": "北京市昌平区十三陵附近",
        "phone": "010-87654321",
        "rating": 4.3,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 2000,
        "business_hours": "10:00-21:00",
        "is_open": True,
        "delivery_fee": 10.0,
        "min_order": 50.0,
        "tags": ["农家乐", "十三陵", "生态"],
        "description": "十三陵附近生态农家乐"
    },
    {
        "id": "cp_003",
        "name": "昌平城区火锅",
        "address": "北京市昌平区昌平城区",
        "phone": "010-55556666",
        "rating": 4.1,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 500,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 30.0,
        "tags": ["火锅", "城区", "家常"],
        "description": "昌平城区火锅店"
    },
    {
        "id": "cp_004",
        "name": "昌平经济小火锅",
        "address": "北京市昌平区回龙观",
        "phone": "010-66667777",
        "rating": 4.0,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 1500,
        "business_hours": "11:30-21:30",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["火锅", "小火锅", "经济"],
        "description": "昌平回龙观经济小火锅"
    }
]

# 大兴区餐厅数据
DAXING_RESTAURANTS = [
    {
        "id": "dx_001",
        "name": "大兴机场美食",
        "address": "北京市大兴区大兴机场",
        "phone": "010-12345678",
        "rating": 4.0,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 1000,
        "business_hours": "06:00-24:00",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 40.0,
        "tags": ["机场", "24小时", "便捷"],
        "description": "大兴机场美食广场"
    },
    {
        "id": "dx_002",
        "name": "大兴城区火锅",
        "address": "北京市大兴区大兴城区",
        "phone": "010-87654321",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 600,
        "business_hours": "11:00-23:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 30.0,
        "tags": ["火锅", "川菜", "麻辣"],
        "description": "大兴城区正宗火锅"
    },
    {
        "id": "dx_003",
        "name": "大兴机场火锅",
        "address": "北京市大兴区大兴机场",
        "phone": "010-77778888",
        "rating": 4.0,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 1200,
        "business_hours": "06:00-24:00",
        "is_open": True,
        "delivery_fee": 8.0,
        "min_order": 45.0,
        "tags": ["火锅", "机场", "24小时"],
        "description": "大兴机场24小时火锅店"
    },
    {
        "id": "dx_004",
        "name": "大兴经济小火锅",
        "address": "北京市大兴区亦庄",
        "phone": "010-88889999",
        "rating": 4.1,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 2000,
        "business_hours": "11:30-21:30",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["火锅", "小火锅", "经济"],
        "description": "大兴亦庄经济小火锅"
    }
]

# 丰台区餐厅数据
FENGTAI_RESTAURANTS = [
    {
        "id": "ft_001",
        "name": "丰台科技园餐厅",
        "address": "北京市丰台区丰台科技园",
        "phone": "010-12345678",
        "rating": 4.1,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 300,
        "business_hours": "10:00-21:00",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["科技园", "工作餐", "便捷"],
        "description": "丰台科技园工作餐厅"
    },
    {
        "id": "ft_002",
        "name": "丽泽商务区西餐",
        "address": "北京市丰台区丽泽商务区",
        "phone": "010-87654321",
        "rating": 4.4,
        "price_range": PriceRange.EXPENSIVE,
        "cuisine_type": CuisineType.WESTERN,
        "distance": 800,
        "business_hours": "11:30-22:30",
        "is_open": True,
        "delivery_fee": 10.0,
        "min_order": 80.0,
        "tags": ["商务", "西餐", "高端"],
        "description": "丽泽商务区高端西餐厅"
    },
    {
        "id": "ft_003",
        "name": "丰台区火锅店",
        "address": "北京市丰台区丰台科技园",
        "phone": "010-99990000",
        "rating": 4.1,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 500,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 35.0,
        "tags": ["火锅", "科技园", "工作餐"],
        "description": "丰台科技园附近火锅店"
    },
    {
        "id": "ft_004",
        "name": "丰台经济火锅",
        "address": "北京市丰台区丽泽路",
        "phone": "010-00001111",
        "rating": 4.0,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 1200,
        "business_hours": "11:30-21:30",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["火锅", "经济", "实惠"],
        "description": "丰台区经济实惠火锅店"
    }
]

# 石景山区餐厅数据
SHIJINGSHAN_RESTAURANTS = [
    {
        "id": "sjs_001",
        "name": "石景山万达美食",
        "address": "北京市石景山区石景山万达广场",
        "phone": "010-12345678",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 500,
        "business_hours": "10:00-22:00",
        "is_open": True,
        "delivery_fee": 5.0,
        "min_order": 25.0,
        "tags": ["万达", "美食广场", "多样"],
        "description": "石景山万达美食广场"
    },
    {
        "id": "sjs_002",
        "name": "首钢园区餐厅",
        "address": "北京市石景山区首钢园区",
        "phone": "010-87654321",
        "rating": 4.0,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.CHINESE,
        "distance": 1000,
        "business_hours": "10:00-21:00",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 30.0,
        "tags": ["首钢", "工业风", "特色"],
        "description": "首钢园区工业风餐厅"
    },
    {
        "id": "sjs_003",
        "name": "石景山万达火锅",
        "address": "北京市石景山区石景山万达广场",
        "phone": "010-99990000",
        "rating": 4.2,
        "price_range": PriceRange.MODERATE,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 600,
        "business_hours": "11:00-22:00",
        "is_open": True,
        "delivery_fee": 6.0,
        "min_order": 35.0,
        "tags": ["火锅", "万达", "购物"],
        "description": "石景山万达广场火锅店"
    },
    {
        "id": "sjs_004",
        "name": "石景山经济火锅",
        "address": "北京市石景山区石景山城区",
        "phone": "010-00001111",
        "rating": 4.0,
        "price_range": PriceRange.BUDGET,
        "cuisine_type": CuisineType.HOTPOT,
        "distance": 800,
        "business_hours": "11:30-21:30",
        "is_open": True,
        "delivery_fee": 4.0,
        "min_order": 20.0,
        "tags": ["火锅", "经济", "实惠"],
        "description": "石景山城区经济实惠火锅店"
    }
]

# 按区域组织的餐厅数据库
RESTAURANT_DATABASE = {
    "朝阳区": CHAOYANG_RESTAURANTS,
    "海淀区": HAIDIAN_RESTAURANTS,
    "西城区": XICHENG_RESTAURANTS,
    "东城区": DONGCHENG_RESTAURANTS,
    "顺义区": SHUNYI_RESTAURANTS,
    "通州区": TONGZHOU_RESTAURANTS,
    "昌平区": CHANGPING_RESTAURANTS,
    "大兴区": DAXING_RESTAURANTS,
    "丰台区": FENGTAI_RESTAURANTS,
    "石景山区": SHIJINGSHAN_RESTAURANTS
}

# 获取指定区域的餐厅数据
def get_restaurants_by_district(district: str) -> list:
    """获取指定区域的餐厅数据"""
    return RESTAURANT_DATABASE.get(district, [])

# 获取所有餐厅数据
def get_all_restaurants() -> list:
    """获取所有餐厅数据"""
    all_restaurants = []
    for district_restaurants in RESTAURANT_DATABASE.values():
        all_restaurants.extend(district_restaurants)
    return all_restaurants

# 按菜系获取餐厅
def get_restaurants_by_cuisine(cuisine_type: CuisineType) -> list:
    """按菜系获取餐厅"""
    restaurants = []
    for district_restaurants in RESTAURANT_DATABASE.values():
        for restaurant in district_restaurants:
            if restaurant["cuisine_type"] == cuisine_type:
                restaurants.append(restaurant)
    return restaurants

# 按价格范围获取餐厅
def get_restaurants_by_price_range(price_range: PriceRange) -> list:
    """按价格范围获取餐厅"""
    restaurants = []
    for district_restaurants in RESTAURANT_DATABASE.values():
        for restaurant in district_restaurants:
            if restaurant["price_range"] == price_range:
                restaurants.append(restaurant)
    return restaurants

# 获取高评分餐厅
def get_high_rating_restaurants(min_rating: float = 4.5) -> list:
    """获取高评分餐厅"""
    restaurants = []
    for district_restaurants in RESTAURANT_DATABASE.values():
        for restaurant in district_restaurants:
            if restaurant["rating"] >= min_rating:
                restaurants.append(restaurant)
    return restaurants 

# 导入扩展餐厅数据
from .extended_restaurants import get_extended_restaurants, get_restaurants_by_cuisine_extended, get_restaurants_by_keyword_extended

# 获取所有扩展餐厅数据
EXTENDED_RESTAURANTS = get_extended_restaurants()

# 将扩展餐厅数据添加到各区域餐厅列表中
def get_all_restaurants_with_extended() -> list:
    """获取所有餐厅数据（包括扩展数据）"""
    all_restaurants = []
    
    # 添加原有餐厅数据
    all_restaurants.extend(CHAOYANG_RESTAURANTS)
    all_restaurants.extend(HAIDIAN_RESTAURANTS)
    all_restaurants.extend(DONGCHENG_RESTAURANTS)
    all_restaurants.extend(XICHENG_RESTAURANTS)
    all_restaurants.extend(FENGTAI_RESTAURANTS)
    all_restaurants.extend(SHUNYI_RESTAURANTS)
    all_restaurants.extend(TONGZHOU_RESTAURANTS)
    all_restaurants.extend(CHANGPING_RESTAURANTS)
    all_restaurants.extend(DAXING_RESTAURANTS)
    
    # 添加扩展餐厅数据
    all_restaurants.extend(EXTENDED_RESTAURANTS)
    
    return all_restaurants

def get_restaurants_by_district_with_extended(district: str) -> list:
    """根据区域获取餐厅（包括扩展数据）"""
    district_restaurants = get_restaurants_by_district(district)
    
    # 添加扩展餐厅数据（假设都在朝阳区）
    if district == "朝阳区":
        # 去重：只添加不在原有数据中的扩展餐厅
        existing_ids = {restaurant["id"] for restaurant in district_restaurants}
        for extended_restaurant in EXTENDED_RESTAURANTS:
            if extended_restaurant["id"] not in existing_ids:
                district_restaurants.append(extended_restaurant)
    
    return district_restaurants

def get_restaurants_by_cuisine_with_extended(cuisine_type: CuisineType) -> list:
    """根据菜系获取餐厅（包括扩展数据）"""
    # 获取原有餐厅数据
    original_restaurants = get_restaurants_by_cuisine(cuisine_type)
    
    # 获取扩展餐厅数据
    extended_restaurants = get_restaurants_by_cuisine_extended(cuisine_type)
    
    # 合并数据并去重
    all_restaurants = original_restaurants.copy()
    existing_ids = {restaurant["id"] for restaurant in original_restaurants}
    
    for extended_restaurant in extended_restaurants:
        if extended_restaurant["id"] not in existing_ids:
            all_restaurants.append(extended_restaurant)
    
    return all_restaurants

def get_restaurants_by_keyword_with_extended(keyword: str) -> list:
    """根据关键词获取餐厅（包括扩展数据）"""
    # 获取原有餐厅数据
    original_restaurants = []
    all_original = get_all_restaurants()
    keyword_lower = keyword.lower()
    
    for restaurant in all_original:
        if (keyword_lower in restaurant["name"].lower() or 
            keyword_lower in " ".join(restaurant["tags"]).lower() or
            keyword_lower in restaurant.get("description", "").lower()):
            original_restaurants.append(restaurant)
    
    # 获取扩展餐厅数据
    extended_restaurants = get_restaurants_by_keyword_extended(keyword)
    
    # 合并数据并去重
    all_restaurants = original_restaurants.copy()
    existing_ids = {restaurant["id"] for restaurant in original_restaurants}
    
    for extended_restaurant in extended_restaurants:
        if extended_restaurant["id"] not in existing_ids:
            all_restaurants.append(extended_restaurant)
    
    return all_restaurants 

# 导入全面餐厅数据库
try:
    from .comprehensive_restaurant_database import (
        get_comprehensive_restaurants,
        get_restaurants_by_district_comprehensive,
        get_restaurants_by_cuisine_comprehensive,
        get_restaurants_by_price_range_comprehensive,
        get_high_rating_restaurants_comprehensive,
        get_restaurants_by_keyword_comprehensive,
        get_restaurants_by_level_comprehensive,
        get_restaurants_by_service_type_comprehensive,
        get_restaurants_by_special_need_comprehensive,
        get_restaurants_by_partner_channel_comprehensive,
        get_restaurants_by_honor_tag_comprehensive,
        get_restaurants_by_ab_test_tag_comprehensive,
        get_restaurant_statistics
    )
    
    # 获取全面餐厅数据
    COMPREHENSIVE_RESTAURANTS_DATA = get_comprehensive_restaurants()
    
    def get_all_restaurants_comprehensive() -> list:
        """获取所有全面餐厅数据（新标准）"""
        return COMPREHENSIVE_RESTAURANTS_DATA
    
    def get_restaurants_by_district_comprehensive_wrapper(district: str) -> list:
        """根据区域获取全面餐厅数据（新标准）"""
        return get_restaurants_by_district_comprehensive(district)
    
    def get_restaurants_by_cuisine_comprehensive_wrapper(cuisine_type: CuisineType) -> list:
        """根据菜系获取全面餐厅数据（新标准）"""
        return get_restaurants_by_cuisine_comprehensive(cuisine_type)
    
    def get_restaurants_by_price_range_comprehensive_wrapper(price_range: PriceRange) -> list:
        """根据价格范围获取全面餐厅数据（新标准）"""
        return get_restaurants_by_price_range_comprehensive(price_range)
    
    def get_high_rating_restaurants_comprehensive_wrapper(min_rating: float = 4.5) -> list:
        """获取高评分全面餐厅数据（新标准）"""
        return get_high_rating_restaurants_comprehensive(min_rating)
    
    def get_restaurants_by_keyword_comprehensive_wrapper(keyword: str) -> list:
        """根据关键词获取全面餐厅数据（新标准）"""
        return get_restaurants_by_keyword_comprehensive(keyword)
    
    def get_restaurants_by_level_comprehensive_wrapper(level: str) -> list:
        """根据档次获取全面餐厅数据（新标准）"""
        return get_restaurants_by_level_comprehensive(level)
    
    def get_restaurants_by_service_type_comprehensive_wrapper(service_type: str) -> list:
        """根据服务类型获取全面餐厅数据（新标准）"""
        return get_restaurants_by_service_type_comprehensive(service_type)
    
    def get_restaurants_by_special_need_comprehensive_wrapper(special_need: str) -> list:
        """根据特殊需求获取全面餐厅数据（新标准）"""
        return get_restaurants_by_special_need_comprehensive(special_need)
    
    def get_restaurants_by_partner_channel_comprehensive_wrapper(channel: str) -> list:
        """根据合作渠道获取全面餐厅数据（新标准）"""
        return get_restaurants_by_partner_channel_comprehensive(channel)
    
    def get_restaurants_by_honor_tag_comprehensive_wrapper(honor_tag: str) -> list:
        """根据荣誉标签获取全面餐厅数据（新标准）"""
        return get_restaurants_by_honor_tag_comprehensive(honor_tag)
    
    def get_restaurants_by_ab_test_tag_comprehensive_wrapper(ab_test_tag: str) -> list:
        """根据AB测试标签获取全面餐厅数据（新标准）"""
        return get_restaurants_by_ab_test_tag_comprehensive(ab_test_tag)
    
    def get_restaurant_statistics_comprehensive() -> dict:
        """获取全面餐厅数据统计信息（新标准）"""
        return get_restaurant_statistics()
    
    # 标记全面数据库可用
    COMPREHENSIVE_DATABASE_AVAILABLE = True
    
except ImportError as e:
    print(f"警告：无法导入全面餐厅数据库: {e}")
    COMPREHENSIVE_DATABASE_AVAILABLE = False
    
    # 提供空的替代函数
    def get_all_restaurants_comprehensive() -> list:
        """获取所有全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_restaurants_by_district_comprehensive_wrapper(district: str) -> list:
        """根据区域获取全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_restaurants_by_cuisine_comprehensive_wrapper(cuisine_type: CuisineType) -> list:
        """根据菜系获取全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_restaurants_by_price_range_comprehensive_wrapper(price_range: PriceRange) -> list:
        """根据价格范围获取全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_high_rating_restaurants_comprehensive_wrapper(min_rating: float = 4.5) -> list:
        """获取高评分全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_restaurants_by_keyword_comprehensive_wrapper(keyword: str) -> list:
        """根据关键词获取全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_restaurants_by_level_comprehensive_wrapper(level: str) -> list:
        """根据档次获取全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_restaurants_by_service_type_comprehensive_wrapper(service_type: str) -> list:
        """根据服务类型获取全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_restaurants_by_special_need_comprehensive_wrapper(special_need: str) -> list:
        """根据特殊需求获取全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_restaurants_by_partner_channel_comprehensive_wrapper(channel: str) -> list:
        """根据合作渠道获取全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_restaurants_by_honor_tag_comprehensive_wrapper(honor_tag: str) -> list:
        """根据荣誉标签获取全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_restaurants_by_ab_test_tag_comprehensive_wrapper(ab_test_tag: str) -> list:
        """根据AB测试标签获取全面餐厅数据（新标准）- 不可用"""
        return []
    
    def get_restaurant_statistics_comprehensive() -> dict:
        """获取全面餐厅数据统计信息（新标准）- 不可用"""
        return {"error": "全面数据库不可用"}

# 提供统一的接口函数
def get_all_restaurants_unified(use_comprehensive: bool = True) -> list:
    """获取所有餐厅数据（统一接口）"""
    if use_comprehensive and COMPREHENSIVE_DATABASE_AVAILABLE:
        return get_all_restaurants_comprehensive()
    else:
        return get_all_restaurants_with_extended()

def get_restaurants_by_district_unified(district: str, use_comprehensive: bool = True) -> list:
    """根据区域获取餐厅数据（统一接口）"""
    if use_comprehensive and COMPREHENSIVE_DATABASE_AVAILABLE:
        return get_restaurants_by_district_comprehensive_wrapper(district)
    else:
        return get_restaurants_by_district_with_extended(district)

def get_restaurants_by_cuisine_unified(cuisine_type: CuisineType, use_comprehensive: bool = True) -> list:
    """根据菜系获取餐厅数据（统一接口）"""
    if use_comprehensive and COMPREHENSIVE_DATABASE_AVAILABLE:
        return get_restaurants_by_cuisine_comprehensive_wrapper(cuisine_type)
    else:
        return get_restaurants_by_cuisine_with_extended(cuisine_type)

def get_restaurants_by_keyword_unified(keyword: str, use_comprehensive: bool = True) -> list:
    """根据关键词获取餐厅数据（统一接口）"""
    if use_comprehensive and COMPREHENSIVE_DATABASE_AVAILABLE:
        return get_restaurants_by_keyword_comprehensive_wrapper(keyword)
    else:
        return get_restaurants_by_keyword_with_extended(keyword)

def get_restaurant_statistics_unified(use_comprehensive: bool = True) -> dict:
    """获取餐厅数据统计信息（统一接口）"""
    if use_comprehensive and COMPREHENSIVE_DATABASE_AVAILABLE:
        return get_restaurant_statistics_comprehensive()
    else:
        # 返回原有数据的统计信息
        all_restaurants = get_all_restaurants_with_extended()
        return {
            "total_restaurants": len(all_restaurants),
            "database_type": "legacy",
            "note": "使用原有数据库，建议升级到全面数据库"
        } 