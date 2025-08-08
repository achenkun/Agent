"""
增强的上下文管理器
提供多轮对话支持、上下文记忆、对话状态管理等功能
"""

import json
import time
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from collections import deque
import hashlib
from utils.logger import logger

@dataclass
class ConversationTurn:
    """对话轮次"""
    role: str  # user 或 assistant
    content: str
    timestamp: datetime
    intent: Optional[str] = None
    confidence: Optional[float] = None
    tools_used: Optional[List[str]] = None
    context_keywords: Optional[List[str]] = None
    user_preferences: Optional[Dict[str, Any]] = None

@dataclass
class ContextMemory:
    """上下文记忆"""
    key: str
    content: str
    importance: float  # 0.0-1.0
    timestamp: datetime
    access_count: int = 0
    last_accessed: Optional[datetime] = None

class EnhancedContextManager:
    """增强的上下文管理器"""
    
    def __init__(self, max_history: int = 20, max_memory: int = 100):
        self.max_history = max_history
        self.max_memory = max_memory
        
        # 对话历史（最近N轮）
        self.conversation_history: deque = deque(maxlen=max_history)
        
        # 长期记忆（重要信息）
        self.context_memory: Dict[str, ContextMemory] = {}
        
        # 对话状态
        self.conversation_state = {
            "current_topic": None,
            "user_preferences": {},
            "discussed_restaurants": [],
            "pending_questions": [],
            "conversation_flow": "general"
        }
        
        # 上下文窗口管理
        self.context_window_size = 10  # 每次发送给大模型的对话轮次
        self.summary_threshold = 15  # 超过此数量时进行摘要
        
        logger.info("增强上下文管理器初始化完成")
    
    def add_conversation_turn(self, 
                            role: str, 
                            content: str, 
                            intent: Optional[str] = None,
                            confidence: Optional[float] = None,
                            tools_used: Optional[List[str]] = None,
                            context_keywords: Optional[List[str]] = None,
                            user_preferences: Optional[Dict[str, Any]] = None):
        """添加对话轮次"""
        turn = ConversationTurn(
            role=role,
            content=content,
            timestamp=datetime.now(),
            intent=intent,
            confidence=confidence,
            tools_used=tools_used,
            context_keywords=context_keywords,
            user_preferences=user_preferences
        )
        
        self.conversation_history.append(turn)
        
        # 更新对话状态
        self._update_conversation_state(turn)
        
        # 提取并存储重要信息
        self._extract_and_store_important_info(turn)
        
        logger.info(f"添加对话轮次: {role}, 意图: {intent}")
    
    def get_context_for_llm(self, max_turns: int = None) -> List[Dict[str, str]]:
        """获取发送给大模型的上下文"""
        if max_turns is None:
            max_turns = self.context_window_size
        
        # 获取最近的对话轮次
        recent_turns = list(self.conversation_history)[-max_turns:]
        
        # 构建消息列表
        messages = []
        
        # 添加系统提示词
        system_prompt = self._generate_system_prompt()
        messages.append({"role": "system", "content": system_prompt})
        
        # 添加对话历史
        for turn in recent_turns:
            messages.append({
                "role": turn.role,
                "content": turn.content
            })
        
        return messages
    
    def get_relevant_context(self, current_input: str) -> Dict[str, Any]:
        """获取与当前输入相关的上下文信息"""
        relevant_info = {
            "user_preferences": self.conversation_state["user_preferences"].copy(),
            "discussed_restaurants": self.conversation_state["discussed_restaurants"].copy(),
            "current_topic": self.conversation_state["current_topic"],
            "conversation_flow": self.conversation_state["conversation_flow"],
            "relevant_memories": []
        }
        
        # 查找相关的长期记忆
        relevant_memories = self._find_relevant_memories(current_input)
        relevant_info["relevant_memories"] = relevant_memories
        
        return relevant_info
    
    def update_user_preferences(self, preferences: Dict[str, Any]):
        """更新用户偏好"""
        self.conversation_state["user_preferences"].update(preferences)
        logger.info(f"更新用户偏好: {preferences}")
    
    def add_discussed_restaurant(self, restaurant_info: Dict[str, Any]):
        """添加讨论过的餐厅"""
        restaurant_id = restaurant_info.get("id")
        if restaurant_id:
            # 避免重复添加
            existing = next((r for r in self.conversation_state["discussed_restaurants"] 
                           if r.get("id") == restaurant_id), None)
            if not existing:
                self.conversation_state["discussed_restaurants"].append(restaurant_info)
                logger.info(f"添加讨论餐厅: {restaurant_info.get('name', 'Unknown')}")
    
    def get_conversation_summary(self) -> str:
        """生成对话摘要"""
        if len(self.conversation_history) < 3:
            return "对话刚开始"
        
        summary_parts = []
        
        # 用户偏好
        if self.conversation_state["user_preferences"]:
            prefs = []
            for key, value in self.conversation_state["user_preferences"].items():
                if value:
                    prefs.append(f"{key}: {value}")
            if prefs:
                summary_parts.append(f"用户偏好: {', '.join(prefs)}")
        
        # 讨论过的餐厅
        if self.conversation_state["discussed_restaurants"]:
            restaurant_names = [r.get("name", "Unknown") for r in self.conversation_state["discussed_restaurants"]]
            summary_parts.append(f"讨论过的餐厅: {', '.join(restaurant_names)}")
        
        # 当前话题
        if self.conversation_state["current_topic"]:
            summary_parts.append(f"当前话题: {self.conversation_state['current_topic']}")
        
        return "; ".join(summary_parts) if summary_parts else "无特殊上下文信息"
    
    def _update_conversation_state(self, turn: ConversationTurn):
        """更新对话状态"""
        if turn.role == "user":
            # 更新当前话题
            if turn.intent:
                self.conversation_state["current_topic"] = turn.intent
            
            # 更新用户偏好
            if turn.user_preferences:
                self.update_user_preferences(turn.user_preferences)
            
            # 更新对话流程
            self._update_conversation_flow(turn)
    
    def _update_conversation_flow(self, turn: ConversationTurn):
        """更新对话流程"""
        content_lower = turn.content.lower()
        
        # 根据用户输入判断对话流程
        if any(word in content_lower for word in ["比较", "对比", "哪个好"]):
            self.conversation_state["conversation_flow"] = "comparison"
        elif any(word in content_lower for word in ["详情", "怎么样", "评价"]):
            self.conversation_state["conversation_flow"] = "detail"
        elif any(word in content_lower for word in ["推荐", "建议"]):
            self.conversation_state["conversation_flow"] = "recommendation"
        elif any(word in content_lower for word in ["位置", "地址", "在哪里"]):
            self.conversation_state["conversation_flow"] = "location"
        else:
            self.conversation_state["conversation_flow"] = "general"
    
    def _extract_and_store_important_info(self, turn: ConversationTurn):
        """提取并存储重要信息"""
        if turn.role == "user":
            # 提取位置信息
            location_keywords = ["在", "到", "去", "附近", "周边"]
            if any(keyword in turn.content for keyword in location_keywords):
                self._store_memory("location", turn.content, 0.8)
            
            # 提取菜系偏好
            cuisine_keywords = ["川菜", "粤菜", "日料", "韩料", "西餐", "火锅"]
            for cuisine in cuisine_keywords:
                if cuisine in turn.content:
                    self._store_memory("cuisine_preference", cuisine, 0.9)
            
            # 提取价格偏好
            price_keywords = ["便宜", "经济", "贵", "高端", "豪华"]
            for keyword in price_keywords:
                if keyword in turn.content:
                    self._store_memory("price_preference", keyword, 0.7)
    
    def _store_memory(self, key: str, content: str, importance: float):
        """存储记忆"""
        memory_key = f"{key}_{hashlib.md5(content.encode()).hexdigest()[:8]}"
        
        if memory_key in self.context_memory:
            # 更新现有记忆
            memory = self.context_memory[memory_key]
            memory.access_count += 1
            memory.last_accessed = datetime.now()
            memory.importance = max(memory.importance, importance)
        else:
            # 创建新记忆
            memory = ContextMemory(
                key=memory_key,
                content=content,
                importance=importance,
                timestamp=datetime.now(),
                access_count=1,
                last_accessed=datetime.now()
            )
            self.context_memory[memory_key] = memory
            
            # 如果记忆过多，删除最不重要的
            if len(self.context_memory) > self.max_memory:
                self._cleanup_memories()
    
    def _find_relevant_memories(self, current_input: str) -> List[Dict[str, Any]]:
        """查找相关记忆"""
        relevant_memories = []
        input_lower = current_input.lower()
        
        for memory in self.context_memory.values():
            # 简单的关键词匹配
            if any(keyword in input_lower for keyword in memory.content.lower().split()):
                relevant_memories.append({
                    "key": memory.key,
                    "content": memory.content,
                    "importance": memory.importance,
                    "access_count": memory.access_count
                })
        
        # 按重要性排序
        relevant_memories.sort(key=lambda x: x["importance"], reverse=True)
        return relevant_memories[:5]  # 返回前5个最相关的
    
    def _cleanup_memories(self):
        """清理不重要的记忆"""
        # 按重要性和访问次数排序
        sorted_memories = sorted(
            self.context_memory.items(),
            key=lambda x: (x[1].importance, x[1].access_count)
        )
        
        # 删除最不重要的记忆
        to_delete = len(sorted_memories) - self.max_memory
        for i in range(to_delete):
            key, _ = sorted_memories[i]
            del self.context_memory[key]
    
    def _generate_system_prompt(self) -> str:
        """生成系统提示词"""
        base_prompt = """
你是一个专业的餐饮服务助手，具有以下能力：
1. 理解用户的用餐需求
2. 提供个性化的餐厅推荐
3. 回答关于餐厅的详细问题
4. 比较不同餐厅的优缺点
5. 记住用户的偏好和之前的对话内容

请根据对话历史提供连贯、个性化的服务。
"""
        
        # 添加上下文信息
        context_info = self.get_conversation_summary()
        if context_info != "无特殊上下文信息":
            base_prompt += f"\n当前对话上下文：{context_info}"
        
        return base_prompt
    
    def clear_history(self):
        """清空对话历史"""
        self.conversation_history.clear()
        self.conversation_state = {
            "current_topic": None,
            "user_preferences": {},
            "discussed_restaurants": [],
            "pending_questions": [],
            "conversation_flow": "general"
        }
        logger.info("对话历史已清空")
    
    def get_statistics(self) -> Dict[str, Any]:
        """获取统计信息"""
        return {
            "total_turns": len(self.conversation_history),
            "memory_count": len(self.context_memory),
            "user_preferences": len(self.conversation_state["user_preferences"]),
            "discussed_restaurants": len(self.conversation_state["discussed_restaurants"]),
            "current_topic": self.conversation_state["current_topic"],
            "conversation_flow": self.conversation_state["conversation_flow"]
        } 