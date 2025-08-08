import json
import time
from typing import List, Dict, Any, Optional
from datetime import datetime

from services.doubao_service import DoubaoService
from services.meituan_service import MeituanService
from services.recommendation_service import RecommendationService
from services.location_service import LocationService
from services.enhanced_context_manager import EnhancedContextManager
from services.nutrition_service import NutritionService
from services.user_profile_service import UserProfileService
from services.booking_service import BookingService, BookingRequest
from services.review_aggregation_service import ReviewAggregationService
from agent.tool_manager import ToolManager, Tool
from utils.tool_monitor import ToolMonitor
from models.data_models import (
    SearchRequest, SearchResponse, RestaurantDetail, 
    UserPreference, CuisineType, PriceRange
)
from utils.logger import logger

class RestaurantAgent:
    """餐厅服务Agent"""
    
    def __init__(self):
        self.doubao_service = DoubaoService()
        self.meituan_service = MeituanService()
        self.recommendation_service = RecommendationService()
        self.location_service = LocationService()
        self.nutrition_service = NutritionService()
        self.user_profile_service = UserProfileService()
        self.booking_service = BookingService()
        self.review_aggregation_service = ReviewAggregationService()
        self.tool_manager = ToolManager()
        self.tool_monitor = ToolMonitor()
        
        # 初始化增强上下文管理器
        self.context_manager = EnhancedContextManager(max_history=30, max_memory=150)
        
        # 初始化用户偏好
        self.user_preferences = UserPreference(
            location="北京市朝阳区",
            radius=5000,
            price_range=PriceRange.MODERATE,
            min_rating=4.0,
            cuisine_types=[],
            dietary_restrictions=[],
            delivery_preference=True
        )
        
        # 兼容旧的对话历史（逐步迁移）
        self.conversation_history = []
        
        # 当前用户ID（简化处理）
        self.current_user_id = "default_user"
        
        # 注册工具
        self._register_tools()
    
    def _register_tools(self):
        """注册所有工具"""
        # 搜索餐厅工具
        search_tool = Tool(
            name="search_restaurants",
            description="搜索餐厅，支持按位置、菜系、价格等条件筛选",
            function=self._monitored_tool_search_restaurants
        )
        self.tool_manager.register_tool(search_tool)
        
        # 获取餐厅详情工具
        detail_tool = Tool(
            name="get_restaurant_detail",
            description="获取餐厅详细信息，包括菜单、评分、地址等",
            function=self._monitored_tool_get_restaurant_detail
        )
        self.tool_manager.register_tool(detail_tool)
        
        # 比较餐厅工具
        compare_tool = Tool(
            name="compare_restaurants",
            description="比较多个餐厅的评分、价格、距离等指标",
            function=self._monitored_tool_compare_restaurants
        )
        self.tool_manager.register_tool(compare_tool)
        
        # 获取位置信息工具
        location_tool = Tool(
            name="get_location_info",
            description="获取位置信息，包括区域、坐标等",
            function=self._monitored_tool_get_location_info
        )
        self.tool_manager.register_tool(location_tool)
        
        # 获取菜单工具
        menu_tool = Tool(
            name="get_menu",
            description="获取餐厅菜单信息",
            function=self._monitored_tool_get_menu
        )
        self.tool_manager.register_tool(menu_tool)
        
        # 智能推荐工具
        recommend_tool = Tool(
            name="get_smart_recommendations",
            description="基于用户偏好和场景的智能推荐",
            function=self._monitored_tool_get_smart_recommendations
        )
        self.tool_manager.register_tool(recommend_tool)
        
        # 营养分析工具
        nutrition_tool = Tool(
            name="analyze_nutrition",
            description="分析菜品营养信息和健康评分",
            function=self._monitored_tool_analyze_nutrition
        )
        self.tool_manager.register_tool(nutrition_tool)
        
        # 用户画像工具
        profile_tool = Tool(
            name="get_user_profile",
            description="获取用户画像和个性化推荐",
            function=self._monitored_tool_get_user_profile
        )
        self.tool_manager.register_tool(profile_tool)
        
        # 预订服务工具
        booking_tool = Tool(
            name="create_booking",
            description="创建餐厅预订",
            function=self._monitored_tool_create_booking
        )
        self.tool_manager.register_tool(booking_tool)
        
        # 评价聚合工具
        review_tool = Tool(
            name="get_review_summary",
            description="获取多平台评价摘要",
            function=self._monitored_tool_get_review_summary
        )
        self.tool_manager.register_tool(review_tool)
        
        logger.info("所有工具注册完成")
    
    def process_user_input(self, user_input: str) -> str:
        """
        处理用户输入（智能版，使用豆包大模型的自然对话能力）
        
        Args:
            user_input: 用户输入
            
        Returns:
            Agent响应
        """
        try:
            logger.info(f"处理用户输入: {user_input}")
            
            # 获取上下文信息
            context_info = self.context_manager.get_relevant_context(user_input)
            context_messages = self.context_manager.get_context_for_llm()
            
            # 记录用户输入到上下文管理器
            self.context_manager.add_conversation_turn(
                role="user",
                content=user_input,
                context_keywords=self._extract_keywords(user_input)
            )
            
            # 使用智能对话方法（更接近豆包网页版）
            response = self.doubao_service.smart_chat(user_input, context_messages)
            
            # 如果智能对话返回的是通用回复，尝试使用工具增强
            if self._is_generic_response(response):
                logger.info("智能对话返回通用回复，尝试使用工具增强")
                enhanced_response = self._enhance_with_tools(user_input, response, context_messages)
                if enhanced_response:
                    response = enhanced_response
            
            # 记录Agent响应到上下文管理器
            self.context_manager.add_conversation_turn(
                role="assistant",
                content=response,
                intent="smart_chat",
                confidence=0.9,
                tools_used=[]
            )
            
            # 兼容旧的对话历史
            self.conversation_history.append({
                "role": "user",
                "content": user_input,
                "timestamp": datetime.now().isoformat()
            })
            self.conversation_history.append({
                "role": "assistant",
                "content": response,
                "timestamp": datetime.now().isoformat()
            })
            
            return response
            
        except Exception as e:
            logger.error(f"处理用户输入失败: {str(e)}")
            return "抱歉，我遇到了一些问题，请稍后再试。"
    
    def _execute_intent_with_context(self, intent_result: Dict[str, Any], user_input: str, context_info: Dict[str, Any]) -> str:
        """
        使用工具执行用户意图（增强版，支持上下文）
        
        Args:
            intent_result: 意图解析结果
            user_input: 用户原始输入
            context_info: 上下文信息
            
        Returns:
            执行结果
        """
        intent = intent_result.get("intent", "search_restaurant")
        confidence = intent_result.get("confidence", 0.8)
        context_aware = intent_result.get("context_aware", False)
        
        # 如果置信度较低，使用工具建议
        if confidence < 0.7:
            suggested_tools = self.tool_manager.get_tool_suggestions(user_input)
            if suggested_tools:
                intent = suggested_tools[0]  # 使用第一个建议的工具
                logger.info(f"置信度较低，使用建议工具: {intent}")
        
        # 合并上下文信息到意图结果
        enhanced_intent = self._enhance_intent_with_context(intent_result, context_info)
        
        try:
            if intent == "search_restaurant":
                return self._execute_search_restaurants(enhanced_intent, user_input)
            elif intent == "get_restaurant_detail":
                return self._execute_get_restaurant_detail(enhanced_intent, user_input)
            elif intent == "get_recommendations":
                return self._execute_get_recommendations(enhanced_intent, user_input)
            elif intent == "compare_restaurants":
                return self._execute_compare_restaurants(enhanced_intent, user_input)
            elif intent == "update_preferences":
                return self._execute_update_preferences(enhanced_intent, user_input)
            elif intent == "get_menu":
                return self._execute_get_menu(enhanced_intent, user_input)
            elif intent == "follow_up":
                return self._execute_follow_up(enhanced_intent, user_input, context_info)
            elif intent == "clarification":
                return self._execute_clarification(enhanced_intent, user_input, context_info)
            elif intent == "conversation_memory":
                return self._execute_conversation_memory(enhanced_intent, user_input, context_info)
            else:
                # 默认执行搜索
                return self._execute_search_restaurants(enhanced_intent, user_input)
                
        except Exception as e:
            logger.error(f"执行意图 {intent} 失败: {str(e)}")
            return f"执行操作时遇到问题: {str(e)}"
    
    def _execute_intent_with_tools(self, intent_result: Dict[str, Any], user_input: str) -> str:
        """
        使用工具执行用户意图（兼容旧版本）
        
        Args:
            intent_result: 意图解析结果
            user_input: 用户原始输入
            
        Returns:
            执行结果
        """
        return self._execute_intent_with_context(intent_result, user_input, {})
    
    def _execute_search_restaurants(self, intent_result: Dict[str, Any], user_input: str) -> str:
        """执行餐厅搜索"""
        # 验证参数
        validation = self.tool_manager.validate_tool_parameters(
            "search_restaurants",
            location=intent_result.get("location", self.user_preferences.location),
            cuisine_type=intent_result.get("cuisine_type"),
            price_range=intent_result.get("price_range"),
            min_rating=intent_result.get("min_rating"),
            query=user_input,  # 传递用户的原始输入
            limit=10
        )
        
        if not validation["valid"]:
            return f"参数验证失败: {validation['error']}"
        
        # 执行工具
        result = self.tool_manager.execute_tool("search_restaurants", **validation["params"])
        return result
    
    def _execute_get_restaurant_detail(self, intent_result: Dict[str, Any], user_input: str) -> str:
        """执行获取餐厅详情"""
        restaurant_id = intent_result.get("restaurant_id")
        restaurant_name = intent_result.get("restaurant_name")
        
        if not restaurant_id and restaurant_name:
            # 先搜索获取餐厅ID
            search_result = self.tool_manager.execute_tool(
                "search_restaurants",
                location=self.user_preferences.location,
                query=restaurant_name,
                limit=1
            )
            if search_result and "restaurants" in search_result:
                restaurant_id = search_result["restaurants"][0]["id"]
        
        if not restaurant_id:
            return "请指定要查看的餐厅。"
        
        validation = self.tool_manager.validate_tool_parameters(
            "get_restaurant_detail",
            restaurant_id=restaurant_id
        )
        
        if not validation["valid"]:
            return f"参数验证失败: {validation['error']}"
        
        result = self.tool_manager.execute_tool("get_restaurant_detail", **validation["params"])
        return result
    
    def _execute_get_recommendations(self, intent_result: Dict[str, Any], user_input: str) -> str:
        """执行获取推荐"""
        validation = self.tool_manager.validate_tool_parameters(
            "get_smart_recommendations",
            location=intent_result.get("location", self.user_preferences.location),
            user_preferences=intent_result,
            limit=5
        )
        
        if not validation["valid"]:
            return f"参数验证失败: {validation['error']}"
        
        result = self.tool_manager.execute_tool("get_smart_recommendations", **validation["params"])
        return result
    
    def _execute_compare_restaurants(self, intent_result: Dict[str, Any], user_input: str) -> str:
        """执行餐厅比较"""
        restaurant_ids = intent_result.get("restaurant_ids", [])
        restaurant_names = intent_result.get("restaurant_names", [])
        
        if not restaurant_ids and restaurant_names:
            # 根据名称获取ID
            restaurant_ids = []
            for name in restaurant_names:
                search_result = self.tool_manager.execute_tool(
                    "search_restaurants",
                    location=self.user_preferences.location,
                    query=name,
                    limit=1
                )
                if search_result and "restaurants" in search_result:
                    restaurant_ids.append(search_result["restaurants"][0]["id"])
        
        if not restaurant_ids:
            return "请指定要比较的餐厅。"
        
        validation = self.tool_manager.validate_tool_parameters(
            "compare_restaurants",
            restaurant_ids=restaurant_ids
        )
        
        if not validation["valid"]:
            return f"参数验证失败: {validation['error']}"
        
        result = self.tool_manager.execute_tool("compare_restaurants", **validation["params"])
        return result
    
    def _execute_update_preferences(self, intent_result: Dict[str, Any], user_input: str) -> str:
        """执行更新偏好"""
        # 更新用户偏好
        if "location" in intent_result:
            self.user_preferences.location = intent_result["location"]
        if "radius" in intent_result:
            self.user_preferences.radius = intent_result["radius"]
        if "price_range" in intent_result:
            self.user_preferences.price_range = intent_result["price_range"]
        if "min_rating" in intent_result:
            self.user_preferences.min_rating = intent_result["min_rating"]
        if "cuisine_types" in intent_result:
            self.user_preferences.cuisine_types = intent_result["cuisine_types"]
        
        return "用户偏好已更新！"
    
    def _execute_get_menu(self, intent_result: Dict[str, Any], user_input: str) -> str:
        """执行获取菜单"""
        restaurant_id = intent_result.get("restaurant_id")
        restaurant_name = intent_result.get("restaurant_name")
        
        if not restaurant_id and restaurant_name:
            # 先搜索获取餐厅ID
            search_result = self.tool_manager.execute_tool(
                "search_restaurants",
                location=self.user_preferences.location,
                query=restaurant_name,
                limit=1
            )
            if search_result and "restaurants" in search_result:
                restaurant_id = search_result["restaurants"][0]["id"]
        
        if not restaurant_id:
            return "请指定要查看菜单的餐厅。"
        
        validation = self.tool_manager.validate_tool_parameters(
            "get_menu",
            restaurant_id=restaurant_id,
            category=intent_result.get("category")
        )
        
        if not validation["valid"]:
            return f"参数验证失败: {validation['error']}"
        
        result = self.tool_manager.execute_tool("get_menu", **validation["params"])
        return result
    
    # 监控包装的工具函数
    def _monitored_tool_search_restaurants(self, **kwargs) -> str:
        """带监控的搜索餐厅工具"""
        start_time = time.time()
        success = False
        result = None
        error_message = None
        
        try:
            result = self._tool_search_restaurants(**kwargs)
            success = True
        except Exception as e:
            error_message = str(e)
            result = f"搜索餐厅时遇到问题: {str(e)}"
        
        execution_time = time.time() - start_time
        
        # 记录监控数据
        self.tool_monitor.record_tool_call(
            tool_name="search_restaurants",
            parameters=kwargs,
            result=result,
            execution_time=execution_time,
            success=success,
            error_message=error_message,
            user_input=kwargs.get("user_input"),
            intent_confidence=kwargs.get("intent_confidence")
        )
        
        return result
    
    def _monitored_tool_get_restaurant_detail(self, **kwargs) -> str:
        """带监控的获取餐厅详情工具"""
        start_time = time.time()
        success = False
        result = None
        error_message = None
        
        try:
            result = self._tool_get_restaurant_detail(**kwargs)
            success = True
        except Exception as e:
            error_message = str(e)
            result = f"获取餐厅详情时遇到问题: {str(e)}"
        
        execution_time = time.time() - start_time
        
        # 记录监控数据
        self.tool_monitor.record_tool_call(
            tool_name="get_restaurant_detail",
            parameters=kwargs,
            result=result,
            execution_time=execution_time,
            success=success,
            error_message=error_message,
            user_input=kwargs.get("user_input"),
            intent_confidence=kwargs.get("intent_confidence")
        )
        
        return result
    
    def _monitored_tool_compare_restaurants(self, **kwargs) -> str:
        """带监控的比较餐厅工具"""
        start_time = time.time()
        success = False
        result = None
        error_message = None
        
        try:
            result = self._tool_compare_restaurants(**kwargs)
            success = True
        except Exception as e:
            error_message = str(e)
            result = f"比较餐厅时遇到问题: {str(e)}"
        
        execution_time = time.time() - start_time
        
        # 记录监控数据
        self.tool_monitor.record_tool_call(
            tool_name="compare_restaurants",
            parameters=kwargs,
            result=result,
            execution_time=execution_time,
            success=success,
            error_message=error_message,
            user_input=kwargs.get("user_input"),
            intent_confidence=kwargs.get("intent_confidence")
        )
        
        return result
    
    def _monitored_tool_get_location_info(self, **kwargs) -> str:
        """带监控的获取位置信息工具"""
        start_time = time.time()
        success = False
        result = None
        error_message = None
        
        try:
            result = self._tool_get_location_info(**kwargs)
            success = True
        except Exception as e:
            error_message = str(e)
            result = f"获取位置信息时遇到问题: {str(e)}"
        
        execution_time = time.time() - start_time
        
        # 记录监控数据
        self.tool_monitor.record_tool_call(
            tool_name="get_location_info",
            parameters=kwargs,
            result=result,
            execution_time=execution_time,
            success=success,
            error_message=error_message,
            user_input=kwargs.get("user_input"),
            intent_confidence=kwargs.get("intent_confidence")
        )
        
        return result
    
    def _monitored_tool_get_menu(self, **kwargs) -> str:
        """带监控的获取菜单工具"""
        start_time = time.time()
        success = False
        result = None
        error_message = None
        
        try:
            result = self._tool_get_menu(**kwargs)
            success = True
        except Exception as e:
            error_message = str(e)
            result = f"获取菜单时遇到问题: {str(e)}"
        
        execution_time = time.time() - start_time
        
        # 记录监控数据
        self.tool_monitor.record_tool_call(
            tool_name="get_menu",
            parameters=kwargs,
            result=result,
            execution_time=execution_time,
            success=success,
            error_message=error_message,
            user_input=kwargs.get("user_input"),
            intent_confidence=kwargs.get("intent_confidence")
        )
        
        return result
    
    def _monitored_tool_get_smart_recommendations(self, **kwargs) -> str:
        """带监控的智能推荐工具"""
        start_time = time.time()
        success = False
        result = None
        error_message = None
        
        try:
            result = self._tool_get_smart_recommendations(**kwargs)
            success = True
        except Exception as e:
            error_message = str(e)
            result = f"获取推荐时遇到问题: {str(e)}"
        
        execution_time = time.time() - start_time
        
        # 记录监控数据
        self.tool_monitor.record_tool_call(
            tool_name="get_smart_recommendations",
            parameters=kwargs,
            result=result,
            execution_time=execution_time,
            success=success,
            error_message=error_message,
            user_input=kwargs.get("user_input"),
            intent_confidence=kwargs.get("intent_confidence")
        )
        
        return result
    
    # 原始工具函数实现
    def _tool_search_restaurants(self, **kwargs) -> str:
        """搜索餐厅工具"""
        try:
            location = kwargs.get("location", self.user_preferences.location)
            cuisine_type = kwargs.get("cuisine_type")
            price_range = kwargs.get("price_range")
            min_rating = kwargs.get("min_rating", 4.0)
            limit = kwargs.get("limit", 10)
            user_input = kwargs.get("query", "搜索餐厅")
            
            # 使用推荐服务进行智能搜索
            recommendations = self.recommendation_service.get_smart_recommendations(
                user_input=user_input,  # 传递用户的原始输入
                location=location,
                user_preferences={
                    "cuisine_type": cuisine_type,
                    "price_range": price_range,
                    "min_rating": min_rating
                },
                limit=limit
            )
            
            if not recommendations:
                return "抱歉，没有找到符合您要求的餐厅。请尝试调整搜索条件。"
            
            # 格式化响应
            response = self._format_recommendations_response(recommendations, location)
            return response
            
        except Exception as e:
            logger.error(f"搜索餐厅工具执行失败: {str(e)}")
            return "搜索餐厅时遇到问题，请稍后再试。"
    
    def _tool_get_restaurant_detail(self, **kwargs) -> str:
        """获取餐厅详情工具"""
        try:
            restaurant_id = kwargs["restaurant_id"]
            
            # 获取餐厅详情
            restaurant_detail = self.meituan_service.get_restaurant_detail(restaurant_id)
            
            if not restaurant_detail:
                return "获取餐厅详情失败，请稍后再试。"
            
            # 格式化餐厅详情
            detail_text = f"""
🏪 {restaurant_detail.restaurant.name}
📍 地址：{restaurant_detail.restaurant.address}
📞 电话：{restaurant_detail.restaurant.phone}
⭐ 评分：{restaurant_detail.restaurant.rating}/5.0
💰 价格：{restaurant_detail.restaurant.price_range}
🕒 营业时间：{restaurant_detail.restaurant.business_hours}
🚚 配送费：{restaurant_detail.restaurant.delivery_fee}元
📝 描述：{restaurant_detail.restaurant.description}

🍽️ 菜单：
"""
            
            # 添加菜单信息
            for item in restaurant_detail.menu[:5]:  # 只显示前5个菜品
                detail_text += f"  • {item.name} - {item.price}元\n"
            
            if len(restaurant_detail.menu) > 5:
                detail_text += f"  ... 还有{len(restaurant_detail.menu) - 5}个菜品\n"
            
            return detail_text
            
        except Exception as e:
            logger.error(f"获取餐厅详情工具执行失败: {str(e)}")
            return "获取餐厅详情时遇到问题，请稍后再试。"
    
    def _tool_compare_restaurants(self, **kwargs) -> str:
        """比较餐厅工具"""
        try:
            restaurant_ids = kwargs["restaurant_ids"]
            
            # 执行比较
            comparison = self.meituan_service.compare_restaurants(restaurant_ids)
            
            if not comparison["restaurants"]:
                return "餐厅比较失败，请稍后再试。"
            
            # 格式化比较结果
            response = "📊 餐厅比较结果：\n\n"
            
            for restaurant in comparison["restaurants"]:
                response += f"🏪 {restaurant.name}\n"
                response += f"   ⭐ 评分：{restaurant.rating}/5.0\n"
                response += f"   💰 价格：{restaurant.price_range}\n"
                response += f"   📍 距离：{restaurant.distance}米\n"
                response += f"   🚚 配送费：{restaurant.delivery_fee}元\n\n"
            
            return response
            
        except Exception as e:
            logger.error(f"比较餐厅工具执行失败: {str(e)}")
            return "比较餐厅时遇到问题，请稍后再试。"
    
    def _tool_get_location_info(self, **kwargs) -> str:
        """获取位置信息工具"""
        try:
            location = kwargs["location"]
            
            location_info = self.location_service.get_location_info(location)
            
            response = f"""
📍 位置信息：
   地址：{location}
   区域：{location_info.get('district', '未知')}
   坐标：{location_info.get('coordinates', '未知')}
   时区：{location_info.get('timezone', '未知')}
"""
            return response
            
        except Exception as e:
            logger.error(f"获取位置信息工具执行失败: {str(e)}")
            return "获取位置信息时遇到问题，请稍后再试。"
    
    def _tool_get_menu(self, **kwargs) -> str:
        """获取菜单工具"""
        try:
            restaurant_id = kwargs["restaurant_id"]
            category = kwargs.get("category")
            
            # 获取餐厅详情
            restaurant_detail = self.meituan_service.get_restaurant_detail(restaurant_id)
            
            if not restaurant_detail:
                return "获取菜单失败，请稍后再试。"
            
            # 格式化菜单
            response = f"🍽️ {restaurant_detail.restaurant.name} 菜单：\n\n"
            
            if category:
                # 按分类显示
                category_items = [item for item in restaurant_detail.menu if item.category == category]
                if category_items:
                    response += f"📂 {category}：\n"
                    for item in category_items:
                        response += f"  • {item.name} - {item.price}元\n"
                        if item.description:
                            response += f"    {item.description}\n"
                else:
                    response += f"未找到 {category} 分类的菜品\n"
            else:
                # 显示所有菜品
                for item in restaurant_detail.menu:
                    response += f"• {item.name} - {item.price}元\n"
                    if item.description:
                        response += f"  {item.description}\n"
            
            return response
            
        except Exception as e:
            logger.error(f"获取菜单工具执行失败: {str(e)}")
            return "获取菜单时遇到问题，请稍后再试。"
    
    def _tool_get_smart_recommendations(self, **kwargs) -> str:
        """智能推荐工具"""
        try:
            location = kwargs.get("location", self.user_preferences.location)
            user_preferences = kwargs.get("user_preferences", {})
            limit = kwargs.get("limit", 5)
            
            # 获取智能推荐
            recommendations = self.recommendation_service.get_smart_recommendations(
                user_input=kwargs.get("query", "推荐餐厅"),
                location=location,
                user_preferences=user_preferences,
                limit=limit
            )
            
            if not recommendations:
                return "抱歉，没有找到适合您的推荐餐厅。"
            
            # 格式化推荐结果
            response = "🍽️ 为您推荐以下餐厅：\n\n"
            for i, restaurant in enumerate(recommendations, 1):
                response += f"{i}. {restaurant['name']}\n"
                response += f"   ⭐ 评分：{restaurant['overall_rating']}/5.0\n"
                response += f"   💰 价格：{restaurant['price_range']}\n"
                response += f"   📍 距离：{restaurant['distance']}米\n"
                response += f"   🍴 菜系：{restaurant['cuisine_type']}\n"
                if restaurant.get("recommendation_reason"):
                    response += f"   💡 推荐理由：{restaurant['recommendation_reason']}\n"
                response += "\n"
            
            return response
            
        except Exception as e:
            logger.error(f"智能推荐工具执行失败: {str(e)}")
            return "获取推荐时遇到问题，请稍后再试。"
    
    # 保留原有的辅助方法
    def get_conversation_history(self) -> List[Dict[str, Any]]:
        """获取对话历史"""
        return self.conversation_history
    
    def clear_conversation_history(self):
        """清空对话历史"""
        self.conversation_history = []
        self.context_manager.clear_history()
        logger.info("对话历史已清空")
    
    def _extract_keywords(self, text: str) -> List[str]:
        """提取关键词"""
        keywords = []
        # 简单的关键词提取
        important_words = ["川菜", "粤菜", "日料", "韩料", "西餐", "火锅", "便宜", "贵", "附近", "推荐"]
        for word in important_words:
            if word in text:
                keywords.append(word)
        return keywords
    
    def _extract_used_tools(self, intent_result: Dict[str, Any]) -> List[str]:
        """提取使用的工具"""
        intent = intent_result.get("intent", "")
        tool_mapping = {
            "search_restaurant": "search_restaurants",
            "get_restaurant_detail": "get_restaurant_detail",
            "get_recommendations": "get_smart_recommendations",
            "compare_restaurants": "compare_restaurants",
            "get_menu": "get_menu"
        }
        return [tool_mapping.get(intent)] if intent in tool_mapping else []
    
    def _update_preferences_from_intent(self, intent_result: Dict[str, Any]):
        """从意图结果更新用户偏好"""
        preferences = {}
        
        if intent_result.get("location"):
            preferences["location"] = intent_result["location"]
        
        if intent_result.get("cuisine_type"):
            preferences["cuisine_type"] = intent_result["cuisine_type"]
        
        if intent_result.get("price_range"):
            preferences["price_range"] = intent_result["price_range"]
        
        if preferences:
            self.context_manager.update_user_preferences(preferences)
    
    def _enhance_intent_with_context(self, intent_result: Dict[str, Any], context_info: Dict[str, Any]) -> Dict[str, Any]:
        """使用上下文信息增强意图结果"""
        enhanced = intent_result.copy()
        
        # 如果没有位置信息，使用上下文中的位置
        if not enhanced.get("location") and context_info.get("user_preferences", {}).get("location"):
            enhanced["location"] = context_info["user_preferences"]["location"]
        
        # 如果没有菜系信息，使用上下文中的菜系偏好
        if not enhanced.get("cuisine_type") and context_info.get("user_preferences", {}).get("cuisine_type"):
            enhanced["cuisine_type"] = context_info["user_preferences"]["cuisine_type"]
        
        # 处理食物修饰：如果用户提到口味偏好，但上下文中有食物信息，保持菜系类型
        if enhanced.get("special_requirements") and "辣" in enhanced["special_requirements"]:
            # 检查上下文中的菜系偏好
            context_cuisine = context_info.get("user_preferences", {}).get("cuisine_type")
            if context_cuisine and not enhanced.get("cuisine_type"):
                enhanced["cuisine_type"] = context_cuisine
                logger.info(f"基于上下文保持菜系类型: {context_cuisine}")
        
        # 添加上下文信息
        enhanced["context_info"] = context_info
        
        return enhanced
    
    def _execute_follow_up(self, intent_result: Dict[str, Any], user_input: str, context_info: Dict[str, Any]) -> str:
        """执行跟进问题"""
        # 根据上下文提供更多推荐或信息
        discussed_restaurants = context_info.get("discussed_restaurants", [])
        
        if discussed_restaurants:
            # 基于已讨论的餐厅提供更多选择
            return self._execute_search_restaurants(intent_result, user_input)
        else:
            return "我理解您想要更多推荐。让我为您搜索更多餐厅。"
    
    def _execute_clarification(self, intent_result: Dict[str, Any], user_input: str, context_info: Dict[str, Any]) -> str:
        """执行澄清问题"""
        # 根据上下文提供澄清信息
        return "我理解您需要更多信息。请告诉我您具体想了解什么？"
    
    def _execute_conversation_memory(self, intent_result: Dict[str, Any], user_input: str, context_info: Dict[str, Any]) -> str:
        """执行对话记忆相关功能"""
        # 获取对话历史
        conversation_history = self.context_manager.get_conversation_summary()
        recent_turns = list(self.context_manager.conversation_history)[-5:]  # 最近5轮对话
        
        # 分析用户的问题类型
        user_input_lower = user_input.lower()
        
        if any(word in user_input_lower for word in ["记得", "上边", "刚才", "之前", "说过"]):
            # 用户询问之前的对话内容
            if recent_turns:
                response = "📝 我记得我们刚才的对话：\n\n"
                
                # 显示最近的对话内容
                for i, turn in enumerate(recent_turns[-3:], 1):  # 显示最近3轮
                    role_emoji = "👤 您" if turn.role == "user" else "🤖 我"
                    content = turn.content[:100] + "..." if len(turn.content) > 100 else turn.content
                    response += f"{i}. {role_emoji}: {content}\n"
                
                # 添加对话摘要
                if conversation_history and conversation_history != "无特殊上下文信息":
                    response += f"\n💡 对话摘要：{conversation_history}\n"
                
                response += "\n您想继续了解什么吗？"
                return response
            else:
                return "抱歉，我还没有足够的对话历史可以回忆。"
        
        elif any(word in user_input_lower for word in ["偏好", "设置", "喜欢"]):
            # 用户询问偏好设置
            user_preferences = context_info.get("user_preferences", {})
            if user_preferences:
                response = "🎯 您当前的偏好设置：\n\n"
                for key, value in user_preferences.items():
                    if value:
                        response += f"• {key}: {value}\n"
                response += "\n需要调整这些设置吗？"
                return response
            else:
                return "您还没有设置特定的偏好。"
        
        elif any(word in user_input_lower for word in ["餐厅", "推荐", "讨论"]):
            # 用户询问讨论过的餐厅
            discussed_restaurants = context_info.get("discussed_restaurants", [])
            if discussed_restaurants:
                response = "🍽️ 我们之前讨论过的餐厅：\n\n"
                for i, restaurant in enumerate(discussed_restaurants, 1):
                    response += f"{i}. {restaurant.get('name', 'Unknown')}\n"
                    if restaurant.get('overall_rating'):
                        response += f"   评分: {restaurant['overall_rating']}\n"
                    if restaurant.get('cuisine_type'):
                        response += f"   菜系: {restaurant['cuisine_type']}\n"
                    response += "\n"
                response += "您想了解其中哪家餐厅的更多信息吗？"
                return response
            else:
                return "我们还没有讨论过具体的餐厅。"
        
        else:
            # 默认回复
            return f"我理解您想了解之前的对话内容。让我为您总结一下：\n\n{conversation_history}\n\n您具体想了解什么？"
    
    def get_context_statistics(self) -> Dict[str, Any]:
        """获取上下文统计信息"""
        return self.context_manager.get_statistics()
    
    def _format_recommendations_response(self, recommendations: List[Dict[str, Any]], location: str) -> str:
        """格式化推荐响应"""
        if not recommendations:
            return "抱歉，没有找到符合您要求的餐厅。"
        
        # 解析位置信息
        location_info = self.location_service.get_location_info(location)
        district = location_info.get("district", "未知区域")
        
        response = f"📍 为您在{district}找到以下餐厅推荐：\n\n"
        
        for i, restaurant in enumerate(recommendations, 1):
            response += f"{i}. **{restaurant['name']}**\n"
            response += f"   ⭐ 评分：{restaurant['overall_rating']}/5.0\n"
            response += f"   💰 价格：{restaurant['price_range']}\n"
            response += f"   📍 距离：{restaurant['distance']}米\n"
            response += f"   🍴 菜系：{restaurant['cuisine_type']}\n"
            
            # 添加推荐理由
            if restaurant.get("recommendation_reason"):
                response += f"   💡 推荐理由：{restaurant['recommendation_reason']}\n"
            
            # 添加特色标签
            if restaurant.get("tags"):
                tags_str = "、".join(restaurant["tags"][:3])  # 只显示前3个标签
                response += f"   🏷️ 特色：{tags_str}\n"
            
            response += f"   📞 电话：{restaurant.get('phone', '暂无')}\n"
            response += f"   🕒 营业时间：{restaurant.get('business_hours', '暂无')}\n"
            response += f"   🚚 配送费：{restaurant.get('delivery_fee', 0)}元\n\n"
        
        # 添加实用建议
        response += "**💡 实用建议**：\n"
        
        # 距离建议
        nearby_restaurants = [r for r in recommendations if r["distance"] <= 1000]
        if nearby_restaurants:
            response += f"• 距离最近的餐厅：{nearby_restaurants[0]['name']}（{nearby_restaurants[0]['distance']}米）\n"
        
        # 评分建议
        high_rating_restaurants = [r for r in recommendations if r["overall_rating"] >= 4.5]
        if high_rating_restaurants:
            response += f"• 评分最高的餐厅：{high_rating_restaurants[0]['name']}（{high_rating_restaurants[0]['overall_rating']}分）\n"
        
        # 价格建议
        budget_restaurants = [r for r in recommendations if r["price_range"] == "50以下"]
        if budget_restaurants:
            response += f"• 经济实惠的选择：{budget_restaurants[0]['name']}\n"
        
        response += f"\n🎯 您当前在{district}，系统已为您筛选出最适合的餐厅。如需调整位置，请告诉我您的新位置！"
        
        return response
    
    def get_tool_statistics(self) -> Dict[str, Any]:
        """获取工具使用统计"""
        return self.tool_manager.get_tool_usage_statistics()
    
    def get_tool_performance(self) -> Dict[str, Any]:
        """获取工具性能分析"""
        return self.tool_manager.analyze_tool_performance()
    
    def get_monitoring_report(self) -> str:
        """获取监控报告"""
        return self.tool_monitor.generate_report()
    
    def export_monitoring_data(self, filepath: str):
        """导出监控数据"""
        self.tool_monitor.export_data(filepath)
    
    def get_tool_accuracy_metrics(self) -> Dict[str, Any]:
        """获取工具准确性指标"""
        return self.tool_monitor.get_accuracy_metrics()
    
    def get_recent_tool_activity(self, limit: int = 20) -> List[Dict[str, Any]]:
        """获取最近的工具活动"""
        return self.tool_monitor.get_recent_activity(limit)
    
    def _is_generic_response(self, response: str) -> bool:
        """判断是否为通用回复"""
        generic_indicators = [
            "抱歉，我暂时无法",
            "我可能需要更多信息",
            "我没有完全理解",
            "让我重新理解",
            "您能说得更具体一些吗",
            "您能告诉我您具体想要什么吗"
        ]
        
        return any(indicator in response for indicator in generic_indicators)
    
    def _enhance_with_tools(self, user_input: str, current_response: str, context_messages: List[Dict[str, str]]) -> str:
        """使用工具增强回复"""
        try:
            # 解析用户意图
            intent_result = self.doubao_service.parse_user_intent(user_input, context_messages)
            
            # 根据意图选择合适的工具
            if intent_result.get("intent") == "search_restaurant":
                return self._execute_search_restaurants(intent_result, user_input)
            elif intent_result.get("intent") == "get_restaurant_detail":
                return self._execute_get_restaurant_detail(intent_result, user_input)
            elif intent_result.get("intent") == "get_recommendations":
                return self._execute_get_recommendations(intent_result, user_input)
            elif intent_result.get("intent") == "compare_restaurants":
                return self._execute_compare_restaurants(intent_result, user_input)
            elif intent_result.get("intent") == "get_menu":
                return self._execute_get_menu(intent_result, user_input)
            else:
                return current_response
                
        except Exception as e:
            logger.error(f"工具增强失败: {str(e)}")
            return current_response
    
    # 新增工具实现方法
    def _monitored_tool_analyze_nutrition(self, **kwargs) -> str:
        """营养分析工具（监控版本）"""
        start_time = time.time()
        try:
            result = self._tool_analyze_nutrition(**kwargs)
            execution_time = time.time() - start_time
            
            self.tool_monitor.record_tool_call(
                tool_name="analyze_nutrition",
                parameters=kwargs,
                result=result,
                execution_time=execution_time,
                success=True,
                user_input=kwargs.get("user_input", ""),
                intent_confidence=kwargs.get("confidence", 0.0)
            )
            
            return result
            
        except Exception as e:
            execution_time = time.time() - start_time
            self.tool_monitor.record_tool_call(
                tool_name="analyze_nutrition",
                parameters=kwargs,
                result=None,
                execution_time=execution_time,
                success=False,
                error_message=str(e),
                user_input=kwargs.get("user_input", ""),
                intent_confidence=kwargs.get("confidence", 0.0)
            )
            raise
    
    def _tool_analyze_nutrition(self, dish_name: str, **kwargs) -> str:
        """营养分析工具实现"""
        try:
            # 获取营养信息
            nutrition = self.nutrition_service.analyze_dish_nutrition(dish_name)
            if not nutrition:
                return f"暂无{dish_name}的营养信息"
            
            # 获取过敏原信息
            allergens = self.nutrition_service.detect_allergens(dish_name)
            
            # 获取饮食建议
            user_prefs = self.user_profile_service.get_user_profile(self.current_user_id)
            user_preferences = {}
            if user_prefs:
                user_preferences = {
                    "dietary_restrictions": user_prefs.dietary_restrictions,
                    "health_goals": user_prefs.health_goals
                }
            
            recommendations = self.nutrition_service.get_dietary_recommendations(
                nutrition, user_preferences
            )
            
            # 构建响应
            response = self.nutrition_service.get_nutrition_summary(dish_name)
            
            if allergens:
                response += f"\n⚠️ 过敏原提醒：{', '.join([a.name for a in allergens])}"
            
            if recommendations:
                response += f"\n💡 饮食建议：\n" + "\n".join([f"• {rec}" for rec in recommendations])
            
            return response
            
        except Exception as e:
            logger.error(f"营养分析失败: {str(e)}")
            return f"营养分析失败: {str(e)}"
    
    def _monitored_tool_get_user_profile(self, **kwargs) -> str:
        """用户画像工具（监控版本）"""
        start_time = time.time()
        try:
            result = self._tool_get_user_profile(**kwargs)
            execution_time = time.time() - start_time
            
            self.tool_monitor.record_tool_call(
                tool_name="get_user_profile",
                parameters=kwargs,
                result=result,
                execution_time=execution_time,
                success=True,
                user_input=kwargs.get("user_input", ""),
                intent_confidence=kwargs.get("confidence", 0.0)
            )
            
            return result
            
        except Exception as e:
            execution_time = time.time() - start_time
            self.tool_monitor.record_tool_call(
                tool_name="get_user_profile",
                parameters=kwargs,
                result=None,
                execution_time=execution_time,
                success=False,
                error_message=str(e),
                user_input=kwargs.get("user_input", ""),
                intent_confidence=kwargs.get("confidence", 0.0)
            )
            raise
    
    def _tool_get_user_profile(self, **kwargs) -> str:
        """用户画像工具实现"""
        try:
            # 获取用户洞察
            insights = self.user_profile_service.get_user_insights(self.current_user_id)
            
            if not insights["profile_exists"]:
                return "您还没有建立用户画像，请多使用我们的服务来获得个性化推荐！"
            
            # 构建用户画像摘要
            response = f"👤 用户画像分析：\n"
            
            # 偏好摘要
            prefs = insights["preferences_summary"]
            if prefs.get("top_cuisines"):
                response += f"🍽️ 偏好菜系：{', '.join([cuisine for cuisine, _ in prefs['top_cuisines']])}\n"
            
            if prefs.get("top_price_ranges"):
                response += f"💰 价格偏好：{', '.join([price for price, _ in prefs['top_price_ranges']])}\n"
            
            if prefs.get("dietary_restrictions"):
                response += f"🚫 饮食限制：{', '.join(prefs['dietary_restrictions'])}\n"
            
            if prefs.get("health_goals"):
                response += f"🎯 健康目标：{', '.join(prefs['health_goals'])}\n"
            
            # 行为模式
            patterns = insights["behavior_patterns"]
            if patterns.get("total_actions", 0) > 0:
                response += f"\n📊 行为统计：\n"
                response += f"• 总操作次数：{patterns['total_actions']}\n"
                response += f"• 分析周期：{patterns.get('analysis_period', '未知')}\n"
                
                if patterns.get("peak_hours"):
                    response += f"• 活跃时段：{', '.join([f'{hour}点' for hour, _ in patterns['peak_hours']])}\n"
            
            return response
            
        except Exception as e:
            logger.error(f"获取用户画像失败: {str(e)}")
            return f"获取用户画像失败: {str(e)}"
    
    def _monitored_tool_create_booking(self, **kwargs) -> str:
        """预订服务工具（监控版本）"""
        start_time = time.time()
        try:
            result = self._tool_create_booking(**kwargs)
            execution_time = time.time() - start_time
            
            self.tool_monitor.record_tool_call(
                tool_name="create_booking",
                parameters=kwargs,
                result=result,
                execution_time=execution_time,
                success=True,
                user_input=kwargs.get("user_input", ""),
                intent_confidence=kwargs.get("confidence", 0.0)
            )
            
            return result
            
        except Exception as e:
            execution_time = time.time() - start_time
            self.tool_monitor.record_tool_call(
                tool_name="create_booking",
                parameters=kwargs,
                result=None,
                execution_time=execution_time,
                success=False,
                error_message=str(e),
                user_input=kwargs.get("user_input", ""),
                intent_confidence=kwargs.get("confidence", 0.0)
            )
            raise
    
    def _tool_create_booking(self, restaurant_id: str, table_size: int, 
                           booking_time: str, contact_name: str, 
                           contact_phone: str, **kwargs) -> str:
        """预订服务工具实现"""
        try:
            # 解析预订时间
            from datetime import datetime
            booking_datetime = datetime.fromisoformat(booking_time)
            
            # 检查可用性
            availability = self.booking_service.check_table_availability(
                restaurant_id, booking_datetime, table_size
            )
            
            if not availability.get("available", False):
                return f"❌ 预订失败：{availability.get('reason', '餐桌不可用')}"
            
            # 创建预订请求
            booking_request = BookingRequest(
                user_id=self.current_user_id,
                restaurant_id=restaurant_id,
                table_size=table_size,
                booking_time=booking_datetime,
                contact_name=contact_name,
                contact_phone=contact_phone,
                special_requests=kwargs.get("special_requests", ""),
                payment_method=kwargs.get("payment_method", "online")
            )
            
            # 创建预订
            booking = self.booking_service.create_booking(booking_request)
            
            if not booking:
                return "❌ 预订创建失败，请稍后重试"
            
            # 返回预订摘要
            return self.booking_service.get_booking_summary(booking)
            
        except Exception as e:
            logger.error(f"创建预订失败: {str(e)}")
            return f"创建预订失败: {str(e)}"
    
    def _monitored_tool_get_review_summary(self, **kwargs) -> str:
        """评价聚合工具（监控版本）"""
        start_time = time.time()
        try:
            result = self._tool_get_review_summary(**kwargs)
            execution_time = time.time() - start_time
            
            self.tool_monitor.record_tool_call(
                tool_name="get_review_summary",
                parameters=kwargs,
                result=result,
                execution_time=execution_time,
                success=True,
                user_input=kwargs.get("user_input", ""),
                intent_confidence=kwargs.get("confidence", 0.0)
            )
            
            return result
            
        except Exception as e:
            execution_time = time.time() - start_time
            self.tool_monitor.record_tool_call(
                tool_name="get_review_summary",
                parameters=kwargs,
                result=None,
                execution_time=execution_time,
                success=False,
                error_message=str(e),
                user_input=kwargs.get("user_input", ""),
                intent_confidence=kwargs.get("confidence", 0.0)
            )
            raise
    
    def _tool_get_review_summary(self, restaurant_id: str, **kwargs) -> str:
        """评价聚合工具实现"""
        try:
            # 获取评价摘要
            summary = self.review_aggregation_service.get_review_summary(restaurant_id)
            
            if not summary:
                return f"暂无餐厅 {restaurant_id} 的评价信息"
            
            # 返回评价摘要文本
            return self.review_aggregation_service.get_review_summary_text(summary)
            
        except Exception as e:
            logger.error(f"获取评价摘要失败: {str(e)}")
            return f"获取评价摘要失败: {str(e)}" 