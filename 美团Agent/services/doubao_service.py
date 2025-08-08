import requests
import json
import re
from typing import List, Dict, Any, Optional, Tuple
from config import Config
from utils.logger import logger
from services.enhanced_intent_parser import EnhancedIntentParser

class DoubaoService:
    """豆包大模型API服务 (火山引擎) - 增强版"""
    
    def __init__(self):
        self.api_key = Config.DOUBAO_API_KEY
        self.base_url = Config.DOUBAO_API_URL
        self.model = Config.DOUBAO_MODEL
        
        # 设置请求头
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # 初始化增强意图解析器
        self.enhanced_parser = EnhancedIntentParser()
        
        # 对话历史管理
        self.conversation_history = []
        self.max_history_length = 10
        
        # 用户偏好记忆
        self.user_preferences = {}
        
        # 上下文理解增强
        self.context_enhancers = {
            "pronoun_resolver": self._resolve_pronouns,
            "implicit_intent": self._detect_implicit_intent,
            "context_continuation": self._detect_context_continuation,
            "preference_extraction": self._extract_preferences
        }
        
        logger.info("豆包API服务初始化成功")
    
    def chat_completion(self, messages: List[Dict[str, str]], 
                       model: str = None, 
                       temperature: float = 0.7,
                       max_tokens: int = 4000,
                       top_p: float = 0.9,
                       frequency_penalty: float = 0.0,
                       presence_penalty: float = 0.0) -> Optional[str]:
        """
        调用豆包API进行对话 - 增强版
        
        Args:
            messages: 对话消息列表
            model: 模型名称
            temperature: 温度参数
            max_tokens: 最大token数
            top_p: 核采样参数
            frequency_penalty: 频率惩罚
            presence_penalty: 存在惩罚
            
        Returns:
            API响应内容
        """
        try:
            # 使用配置中的模型名称
            model_name = model or self.model
            
            # 构建API URL
            api_url = f"{self.base_url}/chat/completions"
            
            # 构建请求体 - 增强版
            payload = {
                "model": model_name,
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
                "top_p": top_p,
                "frequency_penalty": frequency_penalty,
                "presence_penalty": presence_penalty,
                "stream": False
            }
            
            logger.info(f"调用豆包API，模型: {model_name}, 温度: {temperature}")
            
            # 发送请求
            response = requests.post(
                api_url,
                headers=self.headers,
                json=payload,
                timeout=60  # 增加超时时间
            )
            
            if response.status_code == 200:
                result = response.json()
                content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
                logger.info("豆包API调用成功")
                return content
            else:
                logger.error(f"豆包API调用失败: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            logger.error(f"豆包API调用异常: {str(e)}")
            return None
    
    def smart_chat(self, user_input: str, context_messages: List[Dict[str, str]] = None) -> str:
        """
        智能对话 - 主要入口方法
        
        Args:
            user_input: 用户输入
            context_messages: 上下文消息列表
            
        Returns:
            智能回复
        """
        try:
            # 1. 预处理用户输入
            processed_input = self._preprocess_input(user_input)
            
            # 2. 分析用户意图和需求
            intent_analysis = self._analyze_intent_smart(processed_input, context_messages)
            
            # 3. 构建智能系统提示
            system_prompt = self._build_smart_system_prompt(intent_analysis)
            
            # 4. 构建对话消息
            messages = self._build_conversation_messages(system_prompt, context_messages, processed_input)
            
            # 5. 调用豆包API
            response = self.chat_completion(
                messages, 
                temperature=0.8,  # 提高创造性
                max_tokens=3000,
                top_p=0.9
            )
            
            # 6. 后处理响应
            processed_response = self._postprocess_response(response, intent_analysis)
            
            # 7. 更新对话历史
            self._update_conversation_history(user_input, processed_response)
            
            return processed_response
            
        except Exception as e:
            logger.error(f"智能对话异常: {str(e)}")
            return self._generate_fallback_response(user_input)
    
    def _preprocess_input(self, user_input: str) -> str:
        """预处理用户输入"""
        # 清理输入
        cleaned = user_input.strip()
        
        # 标准化标点符号
        cleaned = re.sub(r'[，。！？；：""''（）【】]', lambda m: {
            '，': ',', '。': '.', '！': '!', '？': '?', '；': ';', '：': ':',
            '"': '"', '"': '"', ''': "'", ''': "'", '（': '(', '）': ')',
            '【': '[', '】': ']'
        }.get(m.group(), m.group()), cleaned)
        
        # 处理重复字符
        cleaned = re.sub(r'(.)\1{2,}', r'\1\1', cleaned)
        
        return cleaned
    
    def _analyze_intent_smart(self, user_input: str, context_messages: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        智能意图分析 - 更接近豆包网页版的理解能力
        """
        # 1. 基础意图解析
        base_intent = self.enhanced_parser.parse_intent_with_context(user_input, context_messages)
        
        # 2. 上下文增强分析
        enhanced_intent = self._enhance_intent_with_context(user_input, base_intent, context_messages)
        
        # 3. 自然语言理解增强
        nlu_enhanced = self._enhance_natural_language_understanding(user_input, enhanced_intent)
        
        # 4. 用户偏好分析
        preference_analysis = self._analyze_user_preferences(user_input, context_messages)
        
        # 5. 对话状态分析
        conversation_state = self._analyze_conversation_state(user_input, context_messages)
        
        return {
            "base_intent": base_intent,
            "enhanced_intent": enhanced_intent,
            "nlu_enhanced": nlu_enhanced,
            "preferences": preference_analysis,
            "conversation_state": conversation_state,
            "user_input": user_input,
            "context_messages": context_messages
        }
    
    def _enhance_intent_with_context(self, user_input: str, base_intent: Dict[str, Any], 
                                   context_messages: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """上下文增强的意图分析"""
        enhanced = base_intent.copy()
        
        # 代词解析
        enhanced = self._resolve_pronouns(user_input, enhanced, context_messages)
        
        # 隐式意图检测
        enhanced = self._detect_implicit_intent(user_input, enhanced, context_messages)
        
        # 上下文延续检测
        enhanced = self._detect_context_continuation(user_input, enhanced, context_messages)
        
        # 偏好提取
        enhanced = self._extract_preferences(user_input, enhanced, context_messages)
        
        return enhanced
    
    def _resolve_pronouns(self, user_input: str, intent: Dict[str, Any], 
                         context_messages: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """解析代词引用"""
        pronouns = {
            "它": "restaurant",
            "那里": "location", 
            "这家": "restaurant",
            "那个": "restaurant",
            "这个": "restaurant",
            "他": "restaurant",
            "她": "restaurant"
        }
        
        for pronoun, referent_type in pronouns.items():
            if pronoun in user_input and context_messages:
                # 从上下文中找到最近的相关实体
                for msg in reversed(context_messages):
                    if msg.get("role") == "assistant":
                        # 提取餐厅名称
                        restaurant_match = re.search(r'([^，。！？\s]+(?:餐厅|店|馆|楼))', msg.get("content", ""))
                        if restaurant_match:
                            intent["referenced_entities"] = intent.get("referenced_entities", [])
                            intent["referenced_entities"].append({
                                "type": referent_type,
                                "name": restaurant_match.group(1),
                                "pronoun": pronoun
                            })
                            break
        
        return intent
    
    def _detect_implicit_intent(self, user_input: str, intent: Dict[str, Any], 
                               context_messages: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """检测隐式意图"""
        user_input_lower = user_input.lower()
        
        # 检测比较意图
        comparison_indicators = ["哪个更好", "哪个更", "比较", "对比", "区别", "差异"]
        if any(indicator in user_input_lower for indicator in comparison_indicators):
            intent["intent"] = "compare_restaurants"
            intent["confidence"] = max(intent.get("confidence", 0.8), 0.9)
        
        # 检测详情意图
        detail_indicators = ["怎么样", "好不好", "如何", "什么情况", "评价", "口碑"]
        if any(indicator in user_input_lower for indicator in detail_indicators):
            intent["intent"] = "get_restaurant_detail"
            intent["confidence"] = max(intent.get("confidence", 0.8), 0.9)
        
        # 检测跟进意图
        follow_up_indicators = ["还有", "其他", "再推荐", "更多", "继续", "另外", "别的"]
        if any(indicator in user_input_lower for indicator in follow_up_indicators):
            intent["intent"] = "follow_up"
            intent["confidence"] = max(intent.get("confidence", 0.8), 0.9)
        
        # 检测记忆相关意图
        memory_indicators = ["记得", "上边", "刚才", "之前", "说过", "记忆", "回忆"]
        if any(indicator in user_input_lower for indicator in memory_indicators):
            intent["intent"] = "conversation_memory"
            intent["confidence"] = max(intent.get("confidence", 0.8), 0.9)
        
        return intent
    
    def _detect_context_continuation(self, user_input: str, intent: Dict[str, Any], 
                                   context_messages: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """检测上下文延续"""
        if not context_messages:
            return intent
        
        # 检查是否是之前话题的延续
        last_assistant_msg = None
        for msg in reversed(context_messages):
            if msg.get("role") == "assistant":
                last_assistant_msg = msg.get("content", "")
                break
        
        if last_assistant_msg:
            # 检查是否在讨论特定餐厅
            restaurant_match = re.search(r'([^，。！？\s]+(?:餐厅|店|馆|楼))', last_assistant_msg)
            if restaurant_match:
                restaurant_name = restaurant_match.group(1)
                # 如果用户输入很短且没有明确的新意图，可能是对当前餐厅的跟进
                if len(user_input) < 10 and intent.get("intent") == "search_restaurant":
                    intent["intent"] = "get_restaurant_detail"
                    intent["referenced_entities"] = intent.get("referenced_entities", [])
                    intent["referenced_entities"].append({
                        "type": "restaurant",
                        "name": restaurant_name,
                        "context": "continuation"
                    })
        
        return intent
    
    def _extract_preferences(self, user_input: str, intent: Dict[str, Any], 
                           context_messages: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """提取用户偏好"""
        user_input_lower = user_input.lower()
        
        # 提取口味偏好
        taste_preferences = []
        if any(word in user_input_lower for word in ["辣", "麻辣", "重口味"]):
            taste_preferences.append("辣味")
        if any(word in user_input_lower for word in ["清淡", "不辣", "微辣"]):
            taste_preferences.append("清淡")
        if any(word in user_input_lower for word in ["酸", "酸辣"]):
            taste_preferences.append("酸味")
        if any(word in user_input_lower for word in ["甜", "甜味"]):
            taste_preferences.append("甜味")
        
        if taste_preferences:
            current_requirements = intent.get("special_requirements")
            if current_requirements is None:
                intent["special_requirements"] = taste_preferences
            elif isinstance(current_requirements, str):
                intent["special_requirements"] = [current_requirements] + taste_preferences
            elif isinstance(current_requirements, list):
                intent["special_requirements"] = current_requirements + taste_preferences
            else:
                intent["special_requirements"] = taste_preferences
        
        # 提取价格偏好
        price_indicators = {
            "50以下": ["便宜", "经济", "实惠", "低价", "省钱"],
            "50-100": ["中等", "适中", "一般", "普通"],
            "100-200": ["贵", "高端", "精致", "品质"],
            "200以上": ["豪华", "奢侈", "顶级", "高档"]
        }
        
        for price_range, indicators in price_indicators.items():
            if any(indicator in user_input_lower for indicator in indicators):
                intent["price_range"] = price_range
                break
        
        return intent
    
    def _enhance_natural_language_understanding(self, user_input: str, intent: Dict[str, Any]) -> Dict[str, Any]:
        """增强自然语言理解"""
        enhanced = intent.copy()
        
        # 情感分析
        sentiment = self._analyze_sentiment(user_input)
        enhanced["sentiment"] = sentiment
        
        # 语气分析
        tone = self._analyze_tone(user_input)
        enhanced["tone"] = tone
        
        # 紧急程度分析
        urgency = self._analyze_urgency(user_input)
        enhanced["urgency"] = urgency
        
        return enhanced
    
    def _analyze_sentiment(self, user_input: str) -> str:
        """分析情感"""
        positive_words = ["好", "棒", "赞", "喜欢", "满意", "不错", "优秀", "推荐"]
        negative_words = ["差", "烂", "不好", "讨厌", "失望", "糟糕", "难吃"]
        
        positive_count = sum(1 for word in positive_words if word in user_input)
        negative_count = sum(1 for word in negative_words if word in user_input)
        
        if positive_count > negative_count:
            return "positive"
        elif negative_count > positive_count:
            return "negative"
        else:
            return "neutral"
    
    def _analyze_tone(self, user_input: str) -> str:
        """分析语气"""
        if any(word in user_input for word in ["请", "麻烦", "谢谢", "感谢"]):
            return "polite"
        elif any(word in user_input for word in ["快点", "急", "马上", "立刻"]):
            return "urgent"
        elif any(word in user_input for word in ["随便", "都行", "无所谓"]):
            return "casual"
        else:
            return "normal"
    
    def _analyze_urgency(self, user_input: str) -> int:
        """分析紧急程度 (1-5)"""
        urgency_indicators = {
            5: ["马上", "立刻", "现在", "急", "快"],
            4: ["尽快", "早点", "不要等"],
            3: ["今天", "今晚", "现在"],
            2: ["最近", "这几天"],
            1: ["以后", "改天", "有时间"]
        }
        
        for level, indicators in urgency_indicators.items():
            if any(indicator in user_input for indicator in indicators):
                return level
        
        return 1  # 默认低紧急程度
    
    def _analyze_user_preferences(self, user_input: str, context_messages: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """分析用户偏好"""
        preferences = {}
        
        # 从当前输入提取偏好
        preferences.update(self._extract_current_preferences(user_input))
        
        # 从上下文提取偏好
        if context_messages:
            preferences.update(self._extract_context_preferences(context_messages))
        
        # 更新全局用户偏好
        self.user_preferences.update(preferences)
        
        return preferences
    
    def _extract_current_preferences(self, user_input: str) -> Dict[str, Any]:
        """从当前输入提取偏好"""
        preferences = {}
        user_input_lower = user_input.lower()
        
        # 菜系偏好
        cuisine_mapping = {
            "火锅": ["火锅", "hotpot", "海底捞", "小肥羊"],
            "中餐": ["中餐", "川菜", "粤菜", "湘菜", "辣", "麻辣"],
            "日料": ["日料", "日本料理", "寿司", "刺身", "拉面"],
            "韩料": ["韩料", "韩国料理", "烤肉", "泡菜"],
            "西餐": ["西餐", "意面", "披萨", "牛排"],
            "泰餐": ["泰餐", "泰国菜", "咖喱", "冬阴功"]
        }
        
        for cuisine, keywords in cuisine_mapping.items():
            if any(keyword in user_input_lower for keyword in keywords):
                preferences["cuisine_type"] = cuisine
                break
        
        # 价格偏好
        price_mapping = {
            "50以下": ["便宜", "经济", "实惠", "低价"],
            "50-100": ["中等", "适中", "一般"],
            "100-200": ["贵", "高端", "精致"],
            "200以上": ["豪华", "奢侈", "顶级"]
        }
        
        for price_range, keywords in price_mapping.items():
            if any(keyword in user_input_lower for keyword in keywords):
                preferences["price_range"] = price_range
                break
        
        return preferences
    
    def _extract_context_preferences(self, context_messages: List[Dict[str, str]]) -> Dict[str, Any]:
        """从上下文提取偏好"""
        preferences = {}
        
        # 分析最近的几条消息
        recent_messages = context_messages[-3:] if len(context_messages) > 3 else context_messages
        
        for msg in recent_messages:
            if msg.get("role") == "user":
                current_prefs = self._extract_current_preferences(msg.get("content", ""))
                preferences.update(current_prefs)
        
        return preferences
    
    def _analyze_conversation_state(self, user_input: str, context_messages: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """分析对话状态"""
        state = {
            "turn_count": len(context_messages) if context_messages else 0,
            "is_first_turn": len(context_messages) == 0 if context_messages else True,
            "topic_continuity": False,
            "user_satisfaction": "unknown"
        }
        
        if context_messages:
            # 检查话题连续性
            last_user_msg = None
            for msg in reversed(context_messages):
                if msg.get("role") == "user":
                    last_user_msg = msg.get("content", "")
                    break
            
            if last_user_msg:
                # 简单的关键词匹配来判断话题连续性
                common_keywords = ["餐厅", "吃", "推荐", "火锅", "中餐", "日料", "韩料", "西餐"]
                current_keywords = [word for word in common_keywords if word in user_input]
                last_keywords = [word for word in common_keywords if word in last_user_msg]
                
                if set(current_keywords) & set(last_keywords):
                    state["topic_continuity"] = True
        
        return state
    
    def _build_smart_system_prompt(self, intent_analysis: Dict[str, Any]) -> str:
        """构建智能系统提示"""
        base_prompt = """
你是一个专业的餐饮服务助手，具有以下特点：

1. **自然对话能力**：能够进行自然、流畅的对话，理解用户的真实意图
2. **上下文理解**：能够记住对话历史，理解上下文关系
3. **个性化推荐**：根据用户偏好和历史行为提供个性化建议
4. **情感智能**：能够识别用户情感状态，提供相应的服务
5. **多轮对话**：支持复杂的多轮对话，能够处理用户的跟进问题

**你的能力范围**：
- 餐厅搜索和推荐
- 菜品介绍和推荐
- 价格和位置信息
- 用户偏好管理
- 餐厅比较和评价
- 用餐建议和规划

**对话风格**：
- 友好、专业、有耐心
- 根据用户情感调整语气
- 提供具体、实用的建议
- 主动询问用户需求
- 保持对话的连贯性

**重要原则**：
1. 始终以用户需求为中心
2. 提供准确、有用的信息
3. 保持对话的自然流畅
4. 适当时主动引导用户
5. 记住用户的偏好和需求
"""
        
        # 根据意图分析添加特定指导
        intent = intent_analysis.get("enhanced_intent", {})
        conversation_state = intent_analysis.get("conversation_state", {})
        preferences = intent_analysis.get("preferences", {})
        
        # 添加意图特定指导
        intent_guidance = self._get_intent_specific_guidance(intent)
        
        # 添加对话状态指导
        state_guidance = self._get_conversation_state_guidance(conversation_state)
        
        # 添加用户偏好指导
        preference_guidance = self._get_preference_guidance(preferences)
        
        return base_prompt + intent_guidance + state_guidance + preference_guidance
    
    def _get_intent_specific_guidance(self, intent: Dict[str, Any]) -> str:
        """获取意图特定指导"""
        intent_type = intent.get("intent", "search_restaurant")
        
        guidance_map = {
            "search_restaurant": """
**当前任务**：餐厅搜索
- 理解用户的具体需求（菜系、价格、位置等）
- 提供多样化的选择
- 询问用户的具体偏好
""",
            "get_recommendations": """
**当前任务**：餐厅推荐
- 根据用户偏好提供个性化推荐
- 突出推荐理由
- 提供备选方案
""",
            "get_restaurant_detail": """
**当前任务**：餐厅详情
- 提供详细、准确的信息
- 包括评分、价格、特色等
- 回答用户的具体问题
""",
            "compare_restaurants": """
**当前任务**：餐厅比较
- 客观比较不同餐厅的特点
- 突出各自的优势
- 根据用户需求给出建议
""",
            "follow_up": """
**当前任务**：跟进对话
- 理解用户对之前推荐的反馈
- 提供更多选择或详细信息
- 保持对话的连贯性
""",
            "conversation_memory": """
**当前任务**：对话记忆
- 回顾之前的对话内容
- 确认用户的需求和偏好
- 提供相关的信息和建议
"""
        }
        
        return guidance_map.get(intent_type, "")
    
    def _get_conversation_state_guidance(self, state: Dict[str, Any]) -> str:
        """获取对话状态指导"""
        if state.get("is_first_turn"):
            return """
**对话状态**：首次对话
- 热情欢迎用户
- 主动了解用户需求
- 提供初步建议
"""
        elif state.get("topic_continuity"):
            return """
**对话状态**：话题延续
- 保持话题的连贯性
- 基于之前的讨论提供建议
- 深入探讨用户感兴趣的内容
"""
        else:
            return """
**对话状态**：话题转换
- 理解用户的新需求
- 提供相关的建议
- 保持服务的连贯性
"""
    
    def _get_preference_guidance(self, preferences: Dict[str, Any]) -> str:
        """获取用户偏好指导"""
        guidance = "\n**用户偏好**："
        
        if preferences.get("cuisine_type"):
            guidance += f"\n- 菜系偏好：{preferences['cuisine_type']}"
        
        if preferences.get("price_range"):
            guidance += f"\n- 价格偏好：{preferences['price_range']}"
        
        if not preferences:
            guidance += "\n- 偏好信息不足，需要进一步了解"
        
        return guidance
    
    def _build_conversation_messages(self, system_prompt: str, context_messages: List[Dict[str, str]], 
                                   user_input: str) -> List[Dict[str, str]]:
        """构建对话消息"""
        messages = [{"role": "system", "content": system_prompt}]
        
        # 添加上下文消息（限制长度）
        if context_messages:
            # 只保留最近的几条消息以避免token超限
            recent_context = context_messages[-6:]  # 保留最近6条
            messages.extend(recent_context)
        
        # 添加当前用户输入
        messages.append({"role": "user", "content": user_input})
        
        return messages
    
    def _postprocess_response(self, response: str, intent_analysis: Dict[str, Any]) -> str:
        """后处理响应"""
        if not response:
            return self._generate_fallback_response(intent_analysis.get("user_input", ""))
        
        # 清理响应
        cleaned_response = response.strip()
        
        # 移除可能的JSON格式标记
        if cleaned_response.startswith("```json"):
            cleaned_response = re.sub(r'^```json\s*', '', cleaned_response)
        if cleaned_response.endswith("```"):
            cleaned_response = re.sub(r'\s*```$', '', cleaned_response)
        
        # 确保响应不为空
        if not cleaned_response:
            return self._generate_fallback_response(intent_analysis.get("user_input", ""))
        
        return cleaned_response
    
    def _generate_fallback_response(self, user_input: str) -> str:
        """生成备用响应"""
        fallback_responses = [
            "抱歉，我暂时无法理解您的需求。您是想找餐厅、推荐菜品，还是有其他问题呢？",
            "我没有完全理解您的意思，您能说得更具体一些吗？比如想吃什么菜系、在哪个位置？",
            "让我重新理解一下您的需求。您是想要餐厅推荐、菜品介绍，还是其他服务呢？",
            "我可能需要更多信息来帮助您。您能告诉我您具体想要什么吗？"
        ]
        
        # 根据用户输入长度选择不同的备用响应
        if len(user_input) < 5:
            return fallback_responses[0]
        elif len(user_input) < 10:
            return fallback_responses[1]
        else:
            return fallback_responses[2]
    
    def _update_conversation_history(self, user_input: str, assistant_response: str):
        """更新对话历史"""
        # 添加用户输入
        self.conversation_history.append({
            "role": "user",
            "content": user_input,
            "timestamp": self._get_current_timestamp()
        })
        
        # 添加助手响应
        self.conversation_history.append({
            "role": "assistant", 
            "content": assistant_response,
            "timestamp": self._get_current_timestamp()
        })
        
        # 限制历史长度
        if len(self.conversation_history) > self.max_history_length * 2:
            self.conversation_history = self.conversation_history[-self.max_history_length * 2:]
    
    def _get_current_timestamp(self) -> str:
        """获取当前时间戳"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    # 保留原有的方法以保持兼容性
    def parse_user_intent(self, user_input: str, context_messages: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """解析用户意图（兼容性方法）"""
        intent_analysis = self._analyze_intent_smart(user_input, context_messages)
        return intent_analysis.get("enhanced_intent", {})
    
    def generate_recommendation_response(self, restaurants: List[Dict], user_query: str) -> str:
        """生成推荐响应（兼容性方法）"""
        system_prompt = """
你是一个专业的餐饮推荐助手。根据用户需求和餐厅信息，生成个性化的推荐回复。
回复应该：
1. 简洁明了，突出重点
2. 包含餐厅名称、评分、价格、特色等信息
3. 根据用户需求进行个性化推荐
4. 提供实用的建议
5. 语气友好自然
"""
        
        restaurants_info = []
        for restaurant in restaurants:
            info = f"餐厅：{restaurant['name']}，评分：{restaurant['rating']}，价格：{restaurant['price_range']}，距离：{restaurant['distance']}米"
            if restaurant.get('specialties'):
                info += f"，特色：{restaurant['specialties']}"
            restaurants_info.append(info)
        
        user_message = f"""
用户查询：{user_query}

推荐餐厅：
{chr(10).join(restaurants_info)}

请生成推荐回复。
"""
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ]
        
        response = self.chat_completion(messages, temperature=0.8)
        return response if response else "抱歉，我暂时无法为您生成推荐，请稍后再试。"
    
    def analyze_menu_and_recommend(self, menu_items: List[Dict], user_preferences: Dict) -> str:
        """分析菜单并推荐菜品（兼容性方法）"""
        system_prompt = """
你是一个专业的菜品推荐专家。根据用户偏好和菜单信息，推荐最适合的菜品。
考虑因素包括：
1. 用户的价格偏好
2. 口味偏好
3. 菜品的性价比
4. 用户评价
5. 特色菜品
6. 营养搭配
"""
        
        menu_info = []
        for item in menu_items:
            info = f"菜品：{item['name']}，价格：{item['price']}元，分类：{item['category']}"
            if item.get('description'):
                info += f"，描述：{item['description']}"
            if item.get('rating'):
                info += f"，评分：{item['rating']}"
            menu_info.append(info)
        
        user_message = f"""
用户偏好：{json.dumps(user_preferences, ensure_ascii=False)}

菜单信息：
{chr(10).join(menu_info)}

请推荐最适合的菜品组合，并说明推荐理由。
"""
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ]
        
        response = self.chat_completion(messages, temperature=0.8)
        return response if response else "抱歉，我暂时无法为您推荐菜品，请稍后再试。" 