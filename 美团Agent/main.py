"""
美团餐饮服务小助手
基于Agent架构的智能餐饮推荐系统
"""
import os
import sys
import json
from typing import Optional
from datetime import datetime
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from agent.restaurant_agent import RestaurantAgent
from utils.logger import logger
from config import Config

class RestaurantAssistant:
    def __init__(self):
        self.agent = RestaurantAgent()
        self.running = True
    
    def print_welcome(self):
        print("=" * 60)
        print(f"🍽️  {Config.APP_NAME} v{Config.APP_VERSION}")
        print("=" * 60)
        print("我是您的智能餐饮助手，可以帮您：")
        print("• 搜索附近餐厅")
        print("• 查看餐厅详情和菜单")
        print("• 获取个性化推荐")
        print("• 比较不同餐厅")
        print("• 分析菜品和价格")
        print("• 营养分析和健康建议")
        print("• 用户画像和偏好学习")
        print("• 在线预订和外卖配送")
        print("• 多平台评价聚合")
        print("=" * 60)
        print("输入 'quit' 或 'exit' 退出程序")
        print("输入 'help' 查看帮助信息")
        print("输入 'history' 查看对话历史")
        print("输入 'clear' 清空对话历史")
        print("输入 'stats' 查看工具使用统计")
        print("输入 'monitor' 查看监控报告")
        print("输入 'debug' 进入调试模式")
        print("=" * 60)
    
    def print_help(self):
        print("\n📖 使用帮助：")
        print("1. 搜索餐厅：")
        print("   • '我想吃川菜'")
        print("   • '附近有什么好吃的'")
        print("   • '推荐评分高的餐厅'")
        print("   • '价格在50-100元的日料'")
        
        print("\n2. 查看餐厅详情：")
        print("   • '川味小厨怎么样'")
        print("   • '查看寿司の屋的菜单'")
        
        print("\n3. 获取推荐：")
        print("   • '给我推荐几家餐厅'")
        print("   • '推荐适合情侣的餐厅'")
        
        print("\n4. 比较餐厅：")
        print("   • '比较川味小厨和寿司の屋'")
        
        print("\n5. 营养健康：")
        print("   • '宫保鸡丁的营养成分'")
        print("   • '分析麻婆豆腐的健康评分'")
        print("   • '检测过敏原'")
        
        print("\n6. 用户画像：")
        print("   • '查看我的偏好'")
        print("   • '分析我的行为模式'")
        print("   • '设置饮食限制'")
        
        print("\n7. 预订配送：")
        print("   • '预订川味小厨4人桌'")
        print("   • '跟踪外卖订单'")
        print("   • '查看我的预订记录'")
        
        print("\n8. 评价分析：")
        print("   • '查看川味小厨的评价'")
        print("   • '分析评价情感'")
        print("   • '对比不同平台评价'")
        
        print("\n9. 其他功能：")
        print("   • '设置我的位置为三里屯'")
        print("   • '设置价格范围50-100元'")
        print("   • '设置最低评分4.5'")
        
        print("\n6. 系统命令：")
        print("   • 'stats' - 查看工具使用统计")
        print("   • 'monitor' - 查看监控报告")
        print("   • 'debug' - 进入调试模式")
        print("   • 'export' - 导出监控数据")
    
    def print_history(self):
        history = self.agent.get_conversation_history()
        if not history:
            print("暂无对话历史")
            return
        
        print("\n📝 对话历史：")
        print("-" * 40)
        for i, message in enumerate(history, 1):
            role = "👤 用户" if message["role"] == "user" else "🤖 助手"
            content = message["content"]
            timestamp = message["timestamp"][:19]  
            
            print(f"{i}. {role} ({timestamp})")
            print(f"   {content}")
            print("-" * 40)
    
    def clear_history(self):
        self.agent.clear_conversation_history()
        print("✅ 对话历史已清空")
    
    def print_tool_stats(self):
        stats = self.agent.get_tool_statistics()
        
        print("\n📊 工具使用统计：")
        print("-" * 50)
        print(f"总工具数量: {stats['total_tools']}")
        print(f"总调用次数: {stats['total_executions']}")
        print(f"成功调用次数: {stats['successful_executions']}")
        print(f"成功率: {stats['successful_executions']/stats['total_executions']*100:.1f}%" if stats['total_executions'] > 0 else "成功率: 0%")
        
        print("\n🔧 各工具使用情况：")
        for tool_name, tool_stats in stats['tool_usage'].items():
            print(f"• {tool_name}: {tool_stats['usage_count']}次调用")
            if tool_stats['last_used']:
                print(f"  最后使用: {tool_stats['last_used'][:19]}")
    
    def print_monitor_report(self):
        """打印监控报告"""
        report = self.agent.get_monitoring_report()
        print("\n" + report)
    
    def enter_debug_mode(self):
        """进入调试模式"""
        print("\n🔧 调试模式")
        print("=" * 40)
        
        while True:
            try:
                debug_input = input("调试命令 (输入 'exit' 退出): ").strip()
                
                if debug_input.lower() == 'exit':
                    break
                elif debug_input == 'accuracy':
                    # 显示准确性指标
                    accuracy_metrics = self.agent.get_tool_accuracy_metrics()
                    print("\n🎯 准确性指标：")
                    print(f"平均置信度: {accuracy_metrics['avg_confidence']:.3f}")
                    print(f"高置信度成功率: {accuracy_metrics['high_confidence_success_rate']:.2%}")
                    print(f"低置信度成功率: {accuracy_metrics['low_confidence_success_rate']:.2%}")
                    print(f"置信度分布: {accuracy_metrics['confidence_distribution']}")
                
                elif debug_input == 'recent':
                    # 显示最近活动
                    recent_activity = self.agent.get_recent_tool_activity(10)
                    print("\n📈 最近10次工具调用：")
                    for i, activity in enumerate(recent_activity, 1):
                        status = "✅" if activity['success'] else "❌"
                        print(f"{i}. {status} {activity['tool_name']} ({activity['execution_time']:.3f}s)")
                        if activity['user_input']:
                            print(f"   输入: {activity['user_input'][:50]}...")
                        if activity['intent_confidence']:
                            print(f"   置信度: {activity['intent_confidence']:.3f}")
                
                elif debug_input == 'performance':
                    performance = self.agent.get_tool_performance()
                    print("\n⚡ 工具性能分析：")
                    for tool_name, perf in performance.items():
                        print(f"• {tool_name}:")
                        print(f"  总调用: {perf['total_executions']}")
                        print(f"  成功率: {perf['success_rate']:.2%}")
                        print(f"  最后使用: {perf['last_used'] or '从未使用'}")
                
                elif debug_input == 'export':
                    filepath = "debug_export.json"
                    self.agent.export_monitoring_data(filepath)
                    print(f"✅ 监控数据已导出到: {filepath}")
                
                elif debug_input == 'help':
                    print("\n🔧 调试命令：")
                    print("• accuracy - 显示准确性指标")
                    print("• recent - 显示最近活动")
                    print("• performance - 显示性能分析")
                    print("• export - 导出监控数据")
                    print("• exit - 退出调试模式")
                
                else:
                    print("❓ 未知命令，输入 'help' 查看可用命令")
            
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ 调试命令执行失败: {str(e)}")
        
        print("✅ 退出调试模式")
    
    def export_monitoring_data(self):
        try:
            filepath = f"monitoring_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            self.agent.export_monitoring_data(filepath)
            print(f"✅ 监控数据已导出到: {filepath}")
        except Exception as e:
            print(f"❌ 导出失败: {str(e)}")
    
    def process_command(self, command: str) -> bool:
        command = command.lower().strip()
        
        if command in ['quit', 'exit', '退出']:
            print("👋 感谢使用，再见！")
            return False
        
        elif command == 'help':
            self.print_help()
            return True
        
        elif command == 'history':
            self.print_history()
            return True
        
        elif command == 'clear':
            self.clear_history()
            return True
        
        elif command == 'stats':
            self.print_tool_stats()
            return True
        
        elif command == 'monitor':
            self.print_monitor_report()
            return True
        
        elif command == 'debug':
            self.enter_debug_mode()
            return True
        
        elif command == 'export':
            self.export_monitoring_data()
            return True
        
        return None  # 不是特殊命令
    
    def run(self):
        try:
            self.print_welcome()
            
            while self.running:
                try:
                    user_input = input("\n🍽️ 请输入您的需求: ").strip()
                    
                    if not user_input:
                        continue
                    command_result = self.process_command(user_input)
                    if command_result is False:
                        self.running = False
                        break
                    elif command_result is True:
                        continue
                    print("\n🤖 正在为您处理...")
                    response = self.agent.process_user_input(user_input)
                    print(f"\n{response}")
                    
                except KeyboardInterrupt:
                    print("\n\n👋 程序被中断，再见！")
                    break
                except EOFError:
                    print("\n\n👋 程序结束，再见！")
                    break
                except Exception as e:
                    logger.error(f"处理用户输入时发生错误: {str(e)}")
                    print(f"\n❌ 抱歉，处理您的请求时遇到了问题: {str(e)}")
        
        except Exception as e:
            logger.error(f"程序运行错误: {str(e)}")
            print(f"❌ 程序运行错误: {str(e)}")
        finally:
            print("\n👋 感谢使用美团餐饮服务小助手！")

def main():
    try:
        os.makedirs("logs", exist_ok=True)
        os.makedirs("data", exist_ok=True)
        os.makedirs("cache", exist_ok=True)
        assistant = RestaurantAssistant()
        assistant.run()
        
    except Exception as e:
        logger.error(f"程序启动失败: {str(e)}")
        print(f"❌ 程序启动失败: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main() 