import requests
import json
import time
import random
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from dataclasses import dataclass
from enum import Enum
from config import Config
from utils.logger import logger

class BookingStatus(Enum):
    """预订状态枚举"""
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

class PaymentStatus(Enum):
    """支付状态枚举"""
    PENDING = "pending"
    PAID = "paid"
    FAILED = "failed"
    REFUNDED = "refunded"

class DeliveryStatus(Enum):
    """配送状态枚举"""
    PENDING = "pending"
    PREPARING = "preparing"
    ON_THE_WAY = "on_the_way"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

@dataclass
class BookingRequest:
    """预订请求数据类"""
    user_id: str
    restaurant_id: str
    table_size: int
    booking_time: datetime
    contact_name: str
    contact_phone: str
    special_requests: str = ""
    payment_method: str = "online"

@dataclass
class BookingRecord:
    """预订记录数据类"""
    booking_id: str
    user_id: str
    restaurant_id: str
    table_size: int
    booking_time: datetime
    contact_name: str
    contact_phone: str
    special_requests: str
    status: BookingStatus
    payment_status: PaymentStatus
    created_at: datetime
    updated_at: datetime

@dataclass
class DeliveryOrder:
    """外卖订单数据类"""
    order_id: str
    user_id: str
    restaurant_id: str
    items: List[Dict[str, Any]]
    total_amount: float
    delivery_address: str
    contact_name: str
    contact_phone: str
    delivery_time: datetime
    status: DeliveryStatus
    estimated_delivery_time: datetime
    actual_delivery_time: Optional[datetime] = None
    driver_info: Optional[Dict[str, Any]] = None

class BookingService:
    """预订服务"""
    
    def __init__(self):
        self.api_key = Config.BOOKING_API_KEY
        self.base_url = Config.BOOKING_API_URL
        
        # 本地数据存储
        self.bookings: Dict[str, BookingRecord] = {}
        self.delivery_orders: Dict[str, DeliveryOrder] = {}
        
        # 模拟餐厅可用时间
        self.restaurant_schedules = {
            "rest_001": {
                "open_time": "10:00",
                "close_time": "22:00",
                "table_capacity": 20,
                "booking_interval": 30  # 分钟
            },
            "rest_002": {
                "open_time": "11:00", 
                "close_time": "21:30",
                "table_capacity": 15,
                "booking_interval": 30
            }
        }
        
        logger.info("预订服务初始化成功")
    
    def check_table_availability(self, restaurant_id: str, 
                               booking_time: datetime, 
                               table_size: int) -> Dict[str, Any]:
        """
        检查餐桌可用性
        
        Args:
            restaurant_id: 餐厅ID
            booking_time: 预订时间
            table_size: 餐桌大小
            
        Returns:
            可用性信息
        """
        try:
            # 构建查询参数
            params = {
                "restaurant_id": restaurant_id,
                "booking_time": booking_time.isoformat(),
                "table_size": table_size,
                "api_key": self.api_key
            }
            
            # 调用预订API
            response = requests.get(
                f"{self.base_url}/availability",
                params=params,
                timeout=10
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.warning(f"可用性查询失败，使用本地数据: {response.status_code}")
                return self._get_local_availability(restaurant_id, booking_time, table_size)
                
        except Exception as e:
            logger.error(f"可用性查询失败: {str(e)}")
            return self._get_local_availability(restaurant_id, booking_time, table_size)
    
    def create_booking(self, booking_request: BookingRequest) -> Optional[BookingRecord]:
        """
        创建预订
        
        Args:
            booking_request: 预订请求
            
        Returns:
            预订记录
        """
        try:
            # 检查可用性
            availability = self.check_table_availability(
                booking_request.restaurant_id,
                booking_request.booking_time,
                booking_request.table_size
            )
            
            if not availability.get("available", False):
                return None
            
            # 生成预订ID
            booking_id = f"booking_{int(time.time())}_{random.randint(1000, 9999)}"
            
            # 创建预订记录
            booking = BookingRecord(
                booking_id=booking_id,
                user_id=booking_request.user_id,
                restaurant_id=booking_request.restaurant_id,
                table_size=booking_request.table_size,
                booking_time=booking_request.booking_time,
                contact_name=booking_request.contact_name,
                contact_phone=booking_request.contact_phone,
                special_requests=booking_request.special_requests,
                status=BookingStatus.PENDING,
                payment_status=PaymentStatus.PENDING,
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            
            # 保存预订记录
            self.bookings[booking_id] = booking
            
            # 处理支付
            if booking_request.payment_method == "online":
                payment_result = self._process_payment(booking_id, availability.get("price", 0))
                if payment_result:
                    booking.payment_status = PaymentStatus.PAID
                    booking.status = BookingStatus.CONFIRMED
                    booking.updated_at = datetime.now()
            
            logger.info(f"创建预订成功: {booking_id}")
            return booking
            
        except Exception as e:
            logger.error(f"创建预订失败: {str(e)}")
            return None
    
    def cancel_booking(self, booking_id: str, user_id: str) -> bool:
        """
        取消预订
        
        Args:
            booking_id: 预订ID
            user_id: 用户ID
            
        Returns:
            是否成功取消
        """
        if booking_id not in self.bookings:
            return False
        
        booking = self.bookings[booking_id]
        if booking.user_id != user_id:
            return False
        
        booking.status = BookingStatus.CANCELLED
        booking.updated_at = datetime.now()
        
        # 处理退款
        if booking.payment_status == PaymentStatus.PAID:
            refund_result = self._process_refund(booking_id)
            if refund_result:
                booking.payment_status = PaymentStatus.REFUNDED
        
        logger.info(f"取消预订成功: {booking_id}")
        return True
    
    def get_user_bookings(self, user_id: str) -> List[BookingRecord]:
        """
        获取用户预订记录
        
        Args:
            user_id: 用户ID
            
        Returns:
            预订记录列表
        """
        return [
            booking for booking in self.bookings.values()
            if booking.user_id == user_id
        ]
    
    def create_delivery_order(self, user_id: str, restaurant_id: str,
                            items: List[Dict[str, Any]], delivery_address: str,
                            contact_name: str, contact_phone: str,
                            delivery_time: datetime) -> Optional[DeliveryOrder]:
        """
        创建外卖订单
        
        Args:
            user_id: 用户ID
            restaurant_id: 餐厅ID
            items: 订单项目
            delivery_address: 配送地址
            contact_name: 联系人姓名
            contact_phone: 联系人电话
            delivery_time: 配送时间
            
        Returns:
            外卖订单
        """
        try:
            # 计算订单总额
            total_amount = sum(item.get("price", 0) * item.get("quantity", 1) for item in items)
            
            # 生成订单ID
            order_id = f"delivery_{int(time.time())}_{random.randint(1000, 9999)}"
            
            # 估算配送时间
            estimated_delivery_time = delivery_time + timedelta(minutes=30)
            
            # 创建订单
            order = DeliveryOrder(
                order_id=order_id,
                user_id=user_id,
                restaurant_id=restaurant_id,
                items=items,
                total_amount=total_amount,
                delivery_address=delivery_address,
                contact_name=contact_name,
                contact_phone=contact_phone,
                delivery_time=delivery_time,
                status=DeliveryStatus.PENDING,
                estimated_delivery_time=estimated_delivery_time
            )
            
            # 保存订单
            self.delivery_orders[order_id] = order
            
            logger.info(f"创建外卖订单成功: {order_id}")
            return order
            
        except Exception as e:
            logger.error(f"创建外卖订单失败: {str(e)}")
            return None
    
    def track_delivery(self, order_id: str) -> Optional[Dict[str, Any]]:
        """
        跟踪配送状态
        
        Args:
            order_id: 订单ID
            
        Returns:
            配送状态信息
        """
        if order_id not in self.delivery_orders:
            return None
        
        order = self.delivery_orders[order_id]
        
        # 模拟配送状态更新
        current_time = datetime.now()
        if order.status == DeliveryStatus.PENDING and current_time > order.delivery_time:
            order.status = DeliveryStatus.PREPARING
        
        if order.status == DeliveryStatus.PREPARING and current_time > order.delivery_time + timedelta(minutes=10):
            order.status = DeliveryStatus.ON_THE_WAY
            order.driver_info = {
                "driver_name": "张师傅",
                "driver_phone": "138****1234",
                "vehicle_number": "京A12345"
            }
        
        if order.status == DeliveryStatus.ON_THE_WAY and current_time > order.estimated_delivery_time:
            order.status = DeliveryStatus.DELIVERED
            order.actual_delivery_time = current_time
        
        return {
            "order_id": order.order_id,
            "status": order.status.value,
            "estimated_delivery_time": order.estimated_delivery_time.isoformat(),
            "actual_delivery_time": order.actual_delivery_time.isoformat() if order.actual_delivery_time else None,
            "driver_info": order.driver_info,
            "items": order.items,
            "total_amount": order.total_amount
        }
    
    def get_delivery_orders(self, user_id: str) -> List[DeliveryOrder]:
        """
        获取用户外卖订单
        
        Args:
            user_id: 用户ID
            
        Returns:
            外卖订单列表
        """
        return [
            order for order in self.delivery_orders.values()
            if order.user_id == user_id
        ]
    
    def _get_local_availability(self, restaurant_id: str, 
                               booking_time: datetime, 
                               table_size: int) -> Dict[str, Any]:
        """获取本地可用性数据"""
        if restaurant_id not in self.restaurant_schedules:
            return {"available": False, "reason": "餐厅不存在"}
        
        schedule = self.restaurant_schedules[restaurant_id]
        
        # 检查营业时间
        booking_hour = booking_time.hour
        open_hour = int(schedule["open_time"].split(":")[0])
        close_hour = int(schedule["close_time"].split(":")[0])
        
        if booking_hour < open_hour or booking_hour >= close_hour:
            return {"available": False, "reason": "非营业时间"}
        
        # 模拟可用性检查
        available_tables = max(0, schedule["table_capacity"] - random.randint(0, 5))
        
        return {
            "available": available_tables >= table_size,
            "available_tables": available_tables,
            "price": random.randint(50, 200),
            "reason": "有可用餐桌" if available_tables >= table_size else "餐桌不足"
        }
    
    def _process_payment(self, booking_id: str, amount: float) -> bool:
        """处理支付"""
        try:
            # 模拟支付处理
            payment_data = {
                "booking_id": booking_id,
                "amount": amount,
                "payment_method": "online",
                "timestamp": datetime.now().isoformat()
            }
            
            # 这里应该调用实际的支付API
            logger.info(f"处理支付: {payment_data}")
            
            # 模拟支付成功
            return random.random() > 0.1  # 90%成功率
            
        except Exception as e:
            logger.error(f"支付处理失败: {str(e)}")
            return False
    
    def _process_refund(self, booking_id: str) -> bool:
        """处理退款"""
        try:
            # 模拟退款处理
            refund_data = {
                "booking_id": booking_id,
                "timestamp": datetime.now().isoformat()
            }
            
            logger.info(f"处理退款: {refund_data}")
            
            # 模拟退款成功
            return random.random() > 0.05  # 95%成功率
            
        except Exception as e:
            logger.error(f"退款处理失败: {str(e)}")
            return False
    
    def get_booking_summary(self, booking: BookingRecord) -> str:
        """获取预订摘要"""
        summary = f"📅 预订信息：\n"
        summary += f"🆔 预订号: {booking.booking_id}\n"
        summary += f"🏪 餐厅ID: {booking.restaurant_id}\n"
        summary += f"👥 餐桌大小: {booking.table_size}人\n"
        summary += f"🕐 预订时间: {booking.booking_time.strftime('%Y-%m-%d %H:%M')}\n"
        summary += f"📞 联系人: {booking.contact_name} ({booking.contact_phone})\n"
        summary += f"📋 状态: {booking.status.value}\n"
        summary += f"💳 支付状态: {booking.payment_status.value}\n"
        
        if booking.special_requests:
            summary += f"📝 特殊要求: {booking.special_requests}\n"
        
        return summary
    
    def get_delivery_summary(self, order: DeliveryOrder) -> str:
        """获取配送摘要"""
        summary = f"🚚 外卖订单：\n"
        summary += f"🆔 订单号: {order.order_id}\n"
        summary += f"🏪 餐厅ID: {order.restaurant_id}\n"
        summary += f"📦 配送状态: {order.status.value}\n"
        summary += f"💰 订单金额: ¥{order.total_amount:.2f}\n"
        summary += f"📍 配送地址: {order.delivery_address}\n"
        summary += f"📞 联系人: {order.contact_name} ({order.contact_phone})\n"
        summary += f"🕐 预计送达: {order.estimated_delivery_time.strftime('%H:%M')}\n"
        
        if order.driver_info:
            summary += f"🚗 配送员: {order.driver_info['driver_name']} ({order.driver_info['driver_phone']})\n"
        
        return summary 