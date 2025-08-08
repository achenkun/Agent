import json
import time
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from utils.logger import logger

@dataclass
class ToolCallRecord:
    """工具调用记录"""
    tool_name: str
    timestamp: datetime
    parameters: Dict[str, Any]
    result: Any
    execution_time: float
    success: bool
    error_message: Optional[str] = None
    user_input: Optional[str] = None
    intent_confidence: Optional[float] = None

class ToolMonitor:
    """工具调用监控器"""
    
    def __init__(self):
        self.call_records: List[ToolCallRecord] = []
        self.performance_metrics = {}
        self.error_patterns = {}
    
    def record_tool_call(self, 
                        tool_name: str,
                        parameters: Dict[str, Any],
                        result: Any,
                        execution_time: float,
                        success: bool,
                        error_message: Optional[str] = None,
                        user_input: Optional[str] = None,
                        intent_confidence: Optional[float] = None):
        """记录工具调用"""
        record = ToolCallRecord(
            tool_name=tool_name,
            timestamp=datetime.now(),
            parameters=parameters,
            result=result,
            execution_time=execution_time,
            success=success,
            error_message=error_message,
            user_input=user_input,
            intent_confidence=intent_confidence
        )
        
        self.call_records.append(record)
        logger.info(f"记录工具调用: {tool_name}, 成功: {success}, 耗时: {execution_time:.3f}s")
    
    def get_tool_performance(self, tool_name: str, time_window: timedelta = None) -> Dict[str, Any]:
        """获取工具性能统计"""
        if time_window:
            cutoff_time = datetime.now() - time_window
            records = [r for r in self.call_records if r.timestamp >= cutoff_time and r.tool_name == tool_name]
        else:
            records = [r for r in self.call_records if r.tool_name == tool_name]
        
        if not records:
            return {
                "total_calls": 0,
                "success_rate": 0.0,
                "avg_execution_time": 0.0,
                "max_execution_time": 0.0,
                "min_execution_time": 0.0,
                "error_count": 0
            }
        
        total_calls = len(records)
        successful_calls = sum(1 for r in records if r.success)
        execution_times = [r.execution_time for r in records]
        error_count = sum(1 for r in records if not r.success)
        
        return {
            "total_calls": total_calls,
            "success_rate": successful_calls / total_calls,
            "avg_execution_time": sum(execution_times) / len(execution_times),
            "max_execution_time": max(execution_times),
            "min_execution_time": min(execution_times),
            "error_count": error_count
        }
    
    def get_overall_performance(self, time_window: timedelta = None) -> Dict[str, Any]:
        """获取整体性能统计"""
        if time_window:
            cutoff_time = datetime.now() - time_window
            records = [r for r in self.call_records if r.timestamp >= cutoff_time]
        else:
            records = self.call_records
        
        if not records:
            return {
                "total_calls": 0,
                "success_rate": 0.0,
                "avg_execution_time": 0.0,
                "tool_breakdown": {}
            }
        
        total_calls = len(records)
        successful_calls = sum(1 for r in records if r.success)
        execution_times = [r.execution_time for r in records]
        
        # 按工具分组统计
        tool_breakdown = {}
        for record in records:
            if record.tool_name not in tool_breakdown:
                tool_breakdown[record.tool_name] = {
                    "calls": 0,
                    "successes": 0,
                    "total_time": 0.0
                }
            
            tool_breakdown[record.tool_name]["calls"] += 1
            tool_breakdown[record.tool_name]["total_time"] += record.execution_time
            if record.success:
                tool_breakdown[record.tool_name]["successes"] += 1
        
        # 计算每个工具的成功率
        for tool_name, stats in tool_breakdown.items():
            stats["success_rate"] = stats["successes"] / stats["calls"]
            stats["avg_time"] = stats["total_time"] / stats["calls"]
        
        return {
            "total_calls": total_calls,
            "success_rate": successful_calls / total_calls,
            "avg_execution_time": sum(execution_times) / len(execution_times),
            "tool_breakdown": tool_breakdown
        }
    
    def analyze_error_patterns(self, time_window: timedelta = None) -> Dict[str, Any]:
        """分析错误模式"""
        if time_window:
            cutoff_time = datetime.now() - time_window
            records = [r for r in self.call_records if r.timestamp >= cutoff_time and not r.success]
        else:
            records = [r for r in self.call_records if not r.success]
        
        error_patterns = {}
        for record in records:
            error_key = f"{record.tool_name}:{record.error_message}"
            if error_key not in error_patterns:
                error_patterns[error_key] = {
                    "tool_name": record.tool_name,
                    "error_message": record.error_message,
                    "count": 0,
                    "examples": []
                }
            
            error_patterns[error_key]["count"] += 1
            if len(error_patterns[error_key]["examples"]) < 3:  # 只保留前3个例子
                error_patterns[error_key]["examples"].append({
                    "timestamp": record.timestamp.isoformat(),
                    "parameters": record.parameters,
                    "user_input": record.user_input
                })
        
        # 按错误次数排序
        sorted_patterns = sorted(error_patterns.values(), key=lambda x: x["count"], reverse=True)
        
        return {
            "total_errors": len(records),
            "error_patterns": sorted_patterns[:10]  # 只返回前10个错误模式
        }
    
    def get_accuracy_metrics(self, time_window: timedelta = None) -> Dict[str, Any]:
        """获取准确性指标"""
        if time_window:
            cutoff_time = datetime.now() - time_window
            records = [r for r in self.call_records if r.timestamp >= cutoff_time]
        else:
            records = self.call_records
        
        if not records:
            return {
                "avg_confidence": 0.0,
                "confidence_distribution": {},
                "high_confidence_success_rate": 0.0,
                "low_confidence_success_rate": 0.0
            }
        
        # 分析置信度分布
        confidence_records = [r for r in records if r.intent_confidence is not None]
        if not confidence_records:
            return {
                "avg_confidence": 0.0,
                "confidence_distribution": {},
                "high_confidence_success_rate": 0.0,
                "low_confidence_success_rate": 0.0
            }
        
        avg_confidence = sum(r.intent_confidence for r in confidence_records) / len(confidence_records)
        
        # 置信度分布
        confidence_distribution = {
            "high": len([r for r in confidence_records if r.intent_confidence >= 0.8]),
            "medium": len([r for r in confidence_records if 0.6 <= r.intent_confidence < 0.8]),
            "low": len([r for r in confidence_records if r.intent_confidence < 0.6])
        }
        
        # 高置信度成功率
        high_confidence_records = [r for r in confidence_records if r.intent_confidence >= 0.8]
        high_confidence_success_rate = (
            sum(1 for r in high_confidence_records if r.success) / len(high_confidence_records)
            if high_confidence_records else 0.0
        )
        
        # 低置信度成功率
        low_confidence_records = [r for r in confidence_records if r.intent_confidence < 0.6]
        low_confidence_success_rate = (
            sum(1 for r in low_confidence_records if r.success) / len(low_confidence_records)
            if low_confidence_records else 0.0
        )
        
        return {
            "avg_confidence": avg_confidence,
            "confidence_distribution": confidence_distribution,
            "high_confidence_success_rate": high_confidence_success_rate,
            "low_confidence_success_rate": low_confidence_success_rate
        }
    
    def get_recent_activity(self, limit: int = 20) -> List[Dict[str, Any]]:
        """获取最近的活动"""
        recent_records = sorted(self.call_records, key=lambda x: x.timestamp, reverse=True)[:limit]
        
        return [
            {
                "tool_name": record.tool_name,
                "timestamp": record.timestamp.isoformat(),
                "success": record.success,
                "execution_time": record.execution_time,
                "user_input": record.user_input,
                "intent_confidence": record.intent_confidence,
                "error_message": record.error_message
            }
            for record in recent_records
        ]
    
    def export_data(self, filepath: str):
        """导出监控数据"""
        data = {
            "export_timestamp": datetime.now().isoformat(),
            "call_records": [asdict(record) for record in self.call_records],
            "performance_metrics": self.get_overall_performance(),
            "error_patterns": self.analyze_error_patterns(),
            "accuracy_metrics": self.get_accuracy_metrics()
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2, default=str)
        
        logger.info(f"监控数据已导出到: {filepath}")
    
    def clear_old_records(self, days: int = 30):
        """清理旧记录"""
        cutoff_time = datetime.now() - timedelta(days=days)
        original_count = len(self.call_records)
        self.call_records = [r for r in self.call_records if r.timestamp >= cutoff_time]
        removed_count = original_count - len(self.call_records)
        
        logger.info(f"清理了 {removed_count} 条旧记录，保留 {len(self.call_records)} 条记录")
    
    def generate_report(self) -> str:
        """生成监控报告"""
        overall_perf = self.get_overall_performance()
        error_analysis = self.analyze_error_patterns()
        accuracy_metrics = self.get_accuracy_metrics()
        
        report = f"""
🔍 工具调用监控报告
生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

📊 整体性能:
• 总调用次数: {overall_perf['total_calls']}
• 成功率: {overall_perf['success_rate']:.2%}
• 平均执行时间: {overall_perf['avg_execution_time']:.3f}s

🎯 准确性指标:
• 平均置信度: {accuracy_metrics['avg_confidence']:.3f}
• 高置信度成功率: {accuracy_metrics['high_confidence_success_rate']:.2%}
• 低置信度成功率: {accuracy_metrics['low_confidence_success_rate']:.2%}

🔧 工具性能详情:
"""
        
        for tool_name, stats in overall_perf['tool_breakdown'].items():
            report += f"• {tool_name}: {stats['calls']}次调用, {stats['success_rate']:.2%}成功率, {stats['avg_time']:.3f}s平均时间\n"
        
        if error_analysis['error_patterns']:
            report += "\n❌ 主要错误模式:\n"
            for pattern in error_analysis['error_patterns'][:5]:
                report += f"• {pattern['tool_name']}: {pattern['error_message']} ({pattern['count']}次)\n"
        
        return report 