import requests
import json
import time
import random
from typing import Dict, Any, Optional, Tuple, List
from geopy.geocoders import Nominatim
from geopy.distance import geodesic
from config import Config
from utils.logger import logger

class LocationService:
    """定位服务"""
    
    def __init__(self):
        self.geocoder = Nominatim(user_agent="restaurant_assistant")
        self.api_key = Config.LOCATION_API_KEY
        
        # 北京各区域坐标中心点
        self.beijing_districts = {
            "朝阳区": {"lat": 39.9219, "lng": 116.4431, "center": "三里屯"},
            "海淀区": {"lat": 39.9604, "lng": 116.2984, "center": "中关村"},
            "西城区": {"lat": 39.9139, "lng": 116.3668, "center": "西单"},
            "东城区": {"lat": 39.9289, "lng": 116.4163, "center": "王府井"},
            "丰台区": {"lat": 39.8584, "lng": 116.2871, "center": "丰台科技园"},
            "石景山区": {"lat": 39.9061, "lng": 116.2229, "center": "石景山万达"},
            "顺义区": {"lat": 40.1289, "lng": 116.6547, "center": "顺义城区"},
            "通州区": {"lat": 39.9025, "lng": 116.6564, "center": "通州万达"},
            "昌平区": {"lat": 40.2208, "lng": 116.2312, "center": "昌平城区"},
            "大兴区": {"lat": 39.7269, "lng": 116.3414, "center": "大兴城区"},
            "房山区": {"lat": 39.7477, "lng": 116.1433, "center": "房山城区"},
            "门头沟区": {"lat": 39.9405, "lng": 116.1024, "center": "门头沟城区"},
            "平谷区": {"lat": 40.1408, "lng": 117.1214, "center": "平谷城区"},
            "怀柔区": {"lat": 40.3160, "lng": 116.6323, "center": "怀柔城区"},
            "密云区": {"lat": 40.3774, "lng": 116.8434, "center": "密云城区"},
            "延庆区": {"lat": 40.4568, "lng": 115.9744, "center": "延庆城区"}
        }
        
        # 区域别名映射
        self.district_aliases = {
            "朝阳": "朝阳区",
            "海淀": "海淀区", 
            "西城": "西城区",
            "东城": "东城区",
            "丰台": "丰台区",
            "石景山": "石景山区",
            "顺义": "顺义区",
            "通州": "通州区",
            "昌平": "昌平区",
            "大兴": "大兴区",
            "房山": "房山区",
            "门头沟": "门头沟区",
            "平谷": "平谷区",
            "怀柔": "怀柔区",
            "密云": "密云区",
            "延庆": "延庆区"
        }
    
    def get_location_by_ip(self) -> Optional[Dict[str, Any]]:
        """
        通过IP地址获取位置信息
        
        Returns:
            位置信息字典
        """
        try:
            # 使用免费的IP定位服务
            response = requests.get("http://ip-api.com/json/", timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success":
                    return {
                        "country": data.get("country"),
                        "region": data.get("regionName"),
                        "city": data.get("city"),
                        "district": data.get("district"),
                        "lat": data.get("lat"),
                        "lng": data.get("lon"),
                        "isp": data.get("isp")
                    }
        except Exception as e:
            logger.error(f"IP定位失败: {str(e)}")
        
        return None
    
    def geocode_address(self, address: str) -> Optional[Dict[str, Any]]:
        """
        地理编码地址
        
        Args:
            address: 地址字符串
            
        Returns:
            地理坐标信息
        """
        try:
            location = self.geocoder.geocode(address)
            if location:
                return {
                    "address": location.address,
                    "lat": location.latitude,
                    "lng": location.longitude
                }
        except Exception as e:
            logger.error(f"地理编码失败: {str(e)}")
        
        return None
    
    def reverse_geocode(self, lat: float, lng: float) -> Optional[Dict[str, Any]]:
        """
        反向地理编码
        
        Args:
            lat: 纬度
            lng: 经度
            
        Returns:
            地址信息
        """
        try:
            location = self.geocoder.reverse(f"{lat}, {lng}")
            if location:
                address_parts = location.address.split(", ")
                return {
                    "full_address": location.address,
                    "country": address_parts[-1] if len(address_parts) > 0 else "",
                    "province": address_parts[-2] if len(address_parts) > 1 else "",
                    "city": address_parts[-3] if len(address_parts) > 2 else "",
                    "district": address_parts[-4] if len(address_parts) > 3 else "",
                    "street": address_parts[-5] if len(address_parts) > 4 else ""
                }
        except Exception as e:
            logger.error(f"反向地理编码失败: {str(e)}")
        
        return None
    
    def identify_district(self, location_text: str) -> Optional[str]:
        """
        从位置文本中识别区域
        
        Args:
            location_text: 位置文本
            
        Returns:
            识别出的区域名称
        """
        location_text = location_text.lower()
        
        # 直接匹配完整区域名
        for district in self.beijing_districts.keys():
            if district in location_text:
                return district
        
        # 匹配区域别名
        for alias, district in self.district_aliases.items():
            if alias in location_text:
                return district
        
        # 匹配常见地标
        landmark_districts = {
            "三里屯": "朝阳区",
            "国贸": "朝阳区",
            "望京": "朝阳区",
            "中关村": "海淀区",
            "五道口": "海淀区",
            "西单": "西城区",
            "王府井": "东城区",
            "天安门": "东城区",
            "西直门": "西城区",
            "东直门": "东城区",
            "丰台科技园": "丰台区",
            "石景山万达": "石景山区",
            "顺义城区": "顺义区",
            "通州万达": "通州区",
            "昌平城区": "昌平区",
            "大兴城区": "大兴区"
        }
        
        for landmark, district in landmark_districts.items():
            if landmark in location_text:
                return district
        
        return None
    
    def get_district_center(self, district: str) -> Optional[Tuple[float, float]]:
        """
        获取区域中心坐标
        
        Args:
            district: 区域名称
            
        Returns:
            中心坐标 (纬度, 经度)
        """
        if district in self.beijing_districts:
            district_info = self.beijing_districts[district]
            return (district_info["lat"], district_info["lng"])
        return None
    
    def calculate_distance(self, lat1: float, lng1: float, lat2: float, lng2: float) -> float:
        """
        计算两点间距离
        
        Args:
            lat1, lng1: 第一个点的坐标
            lat2, lng2: 第二个点的坐标
            
        Returns:
            距离（米）
        """
        try:
            distance = geodesic((lat1, lng1), (lat2, lng2)).meters
            return distance
        except Exception as e:
            logger.error(f"距离计算失败: {str(e)}")
            return 0.0
    
    def get_nearby_districts(self, center_district: str, radius_km: float = 10.0) -> List[str]:
        """
        获取附近区域
        
        Args:
            center_district: 中心区域
            radius_km: 搜索半径（公里）
            
        Returns:
            附近区域列表
        """
        nearby_districts = []
        center_coords = self.get_district_center(center_district)
        
        if not center_coords:
            return [center_district]
        
        for district, info in self.beijing_districts.items():
            if district != center_district:
                district_coords = (info["lat"], info["lng"])
                distance = self.calculate_distance(
                    center_coords[0], center_coords[1],
                    district_coords[0], district_coords[1]
                ) / 1000  # 转换为公里
                
                if distance <= radius_km:
                    nearby_districts.append(district)
        
        return [center_district] + nearby_districts
    
    def parse_location_input(self, location_input: str) -> Dict[str, Any]:
        """
        解析位置输入
        
        Args:
            location_input: 位置输入文本
            
        Returns:
            解析结果
        """
        result = {
            "district": None,
            "address": None,
            "coordinates": None,
            "confidence": "low"
        }
        
        # 尝试识别区域
        district = self.identify_district(location_input)
        if district:
            result["district"] = district
            result["confidence"] = "high"
            
            # 获取区域中心坐标
            coords = self.get_district_center(district)
            if coords:
                result["coordinates"] = coords
        
        # 尝试地理编码
        if not result["coordinates"]:
            geocode_result = self.geocode_address(location_input)
            if geocode_result:
                result["coordinates"] = (geocode_result["lat"], geocode_result["lng"])
                result["address"] = geocode_result["address"]
                result["confidence"] = "medium"
        
        return result
    
    def get_location_info(self, location: str) -> Dict[str, Any]:
        """
        获取位置信息
        
        Args:
            location: 位置字符串
            
        Returns:
            位置信息
        """
        # 解析位置输入
        parsed = self.parse_location_input(location)
        
        # 如果是北京区域，添加详细信息
        if parsed["district"] and parsed["district"] in self.beijing_districts:
            district_info = self.beijing_districts[parsed["district"]]
            return {
                "district": parsed["district"],
                "center": district_info["center"],
                "coordinates": parsed["coordinates"],
                "confidence": parsed["confidence"],
                "nearby_districts": self.get_nearby_districts(parsed["district"])
            }
        
        return parsed 