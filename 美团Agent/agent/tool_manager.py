import json
from typing import List, Dict, Any, Optional, Callable
from datetime import datetime
from utils.logger import logger

class Tool:
    """工具基类"""
    
    def __init__(self, name: str, description: str, function: Callable):
        self.name = name
        self.description = description
        self.function = function
        self.usage_count = 0
        self.last_used = None
    
    def execute(self, *args, **kwargs) -> Any:
        """执行工具"""
        try:
            self.usage_count += 1
            self.last_used = datetime.now()
            result = self.function(*args, **kwargs)
            logger.info(f"工具 {self.name} 执行成功")
            return result
        except Exception as e:
            logger.error(f"工具 {self.name} 执行失败: {str(e)}")
            raise

class ToolManager:
    """工具管理器"""
    
    def __init__(self):
        self.tools: Dict[str, Tool] = {}
        self.tool_execution_history = []
        self.max_retries = 3
    
    def register_tool(self, tool: Tool):
        """注册工具"""
        self.tools[tool.name] = tool
        logger.info(f"注册工具: {tool.name}")
    
    def get_tool(self, name: str) -> Optional[Tool]:
        """获取工具"""
        return self.tools.get(name)
    
    def list_tools(self) -> List[Dict[str, Any]]:
        """列出所有工具"""
        return [
            {
                "name": tool.name,
                "description": tool.description,
                "usage_count": tool.usage_count,
                "last_used": tool.last_used.isoformat() if tool.last_used else None
            }
            for tool in self.tools.values()
        ]
    
    def execute_tool(self, tool_name: str, *args, **kwargs) -> Any:
        """执行工具"""
        tool = self.get_tool(tool_name)
        if not tool:
            raise ValueError(f"工具 {tool_name} 不存在")
        
        # 记录执行历史
        execution_record = {
            "tool_name": tool_name,
            "args": args,
            "kwargs": kwargs,
            "timestamp": datetime.now().isoformat(),
            "success": False,
            "result": None,
            "error": None
        }
        
        try:
            result = tool.execute(*args, **kwargs)
            execution_record["success"] = True
            execution_record["result"] = result
            self.tool_execution_history.append(execution_record)
            return result
        except Exception as e:
            execution_record["error"] = str(e)
            self.tool_execution_history.append(execution_record)
            raise
    
    def get_execution_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """获取执行历史"""
        return self.tool_execution_history[-limit:]
    
    def analyze_tool_performance(self) -> Dict[str, Any]:
        """分析工具性能"""
        performance = {}
        
        for tool_name, tool in self.tools.items():
            tool_history = [
                record for record in self.tool_execution_history 
                if record["tool_name"] == tool_name
            ]
            
            success_count = sum(1 for record in tool_history if record["success"])
            total_count = len(tool_history)
            
            performance[tool_name] = {
                "total_executions": total_count,
                "success_rate": success_count / total_count if total_count > 0 else 0,
                "last_used": tool.last_used.isoformat() if tool.last_used else None
            }
        
        return performance
    
    def get_tool_suggestions(self, user_input: str) -> List[str]:
        """根据用户输入推荐工具"""
        suggestions = []
        
        # 基于关键词的工具推荐
        user_input_lower = user_input.lower()
        
        if any(word in user_input_lower for word in ["搜索", "找", "附近", "推荐"]):
            suggestions.append("search_restaurants")
        
        if any(word in user_input_lower for word in ["详情", "怎么样", "介绍"]):
            suggestions.append("get_restaurant_detail")
        
        if any(word in user_input_lower for word in ["比较", "对比"]):
            suggestions.append("compare_restaurants")
        
        if any(word in user_input_lower for word in ["位置", "地址", "距离"]):
            suggestions.append("get_location_info")
        
        if any(word in user_input_lower for word in ["菜单", "菜品", "价格"]):
            suggestions.append("get_menu")
        
        return suggestions
    
    def validate_tool_parameters(self, tool_name: str, **kwargs) -> Dict[str, Any]:
        """验证工具参数"""
        validation_rules = {
            "search_restaurants": {
                "required": ["location"],
                "optional": ["cuisine_type", "price_range", "min_rating", "limit", "query"],
                "defaults": {"limit": 10, "min_rating": 4.0, "query": "搜索餐厅"}
            },
            "get_restaurant_detail": {
                "required": ["restaurant_id"],
                "optional": [],
                "defaults": {}
            },
            "compare_restaurants": {
                "required": ["restaurant_ids"],
                "optional": [],
                "defaults": {}
            },
            "get_location_info": {
                "required": ["location"],
                "optional": [],
                "defaults": {}
            },
            "get_menu": {
                "required": ["restaurant_id"],
                "optional": ["category"],
                "defaults": {}
            }
        }
        
        if tool_name not in validation_rules:
            return {"valid": True, "params": kwargs}
        
        rules = validation_rules[tool_name]
        validated_params = {}
        
        # 检查必需参数
        for param in rules["required"]:
            if param not in kwargs:
                return {"valid": False, "error": f"缺少必需参数: {param}"}
            validated_params[param] = kwargs[param]
        
        # 添加可选参数
        for param in rules["optional"]:
            if param in kwargs:
                validated_params[param] = kwargs[param]
        
        # 添加默认值
        for param, default_value in rules["defaults"].items():
            if param not in validated_params:
                validated_params[param] = default_value
        
        return {"valid": True, "params": validated_params}
    
    def retry_tool_execution(self, tool_name: str, max_retries: int = None, *args, **kwargs) -> Any:
        """重试工具执行"""
        max_retries = max_retries or self.max_retries
        
        for attempt in range(max_retries):
            try:
                return self.execute_tool(tool_name, *args, **kwargs)
            except Exception as e:
                logger.warning(f"工具 {tool_name} 第 {attempt + 1} 次执行失败: {str(e)}")
                if attempt == max_retries - 1:
                    raise
                # 可以在这里添加重试延迟
                import time
                time.sleep(1)
    
    def get_tool_usage_statistics(self) -> Dict[str, Any]:
        """获取工具使用统计"""
        stats = {
            "total_tools": len(self.tools),
            "total_executions": len(self.tool_execution_history),
            "successful_executions": sum(1 for record in self.tool_execution_history if record["success"]),
            "tool_usage": {}
        }
        
        for tool_name, tool in self.tools.items():
            stats["tool_usage"][tool_name] = {
                "usage_count": tool.usage_count,
                "last_used": tool.last_used.isoformat() if tool.last_used else None
            }
        
        return stats 