from astrbot.api.event import filter, AstrMessageEvent
from astrbot.api.star import Context, Star
from astrbot.api import logger


class ModelSwitcher(Star):
    def __init__(self, context: Context):
        super().__init__(context)
        # 在这里定义你的关键词和模型名称的映射
        self.switch_map = {
            "切 PRO": "deepseek-chat",
            "切 flash": "deepseek-chat",
        }
        logger.info("模型切换插件已加载！")

    # 监听所有以 "切 " 开头并包含任意字符的消息
    @filter.command("切 ", any_prefix=True)
    async def switch_model(self, event: AstrMessageEvent):
        '''根据关键词切换模型'''
        # 获取消息的纯文本内容
        message = event.message_str.strip()
        logger.info(f"收到模型切换指令: {message}")

        if message in self.switch_map:
            target_model = self.switch_map[message]
            # 调用 AstrBot 的内置指令来切换模型
            # 注意：这里我们直接调用核心的指令处理方法
            try:
                # 模拟发送 /model 指令
                fake_event = event
                fake_event.message_str = f"/model {target_model}"
                # 获取指令管理器并执行
                # 这部分代码依赖于 AstrBot 的内部 API，可能需要根据你的版本进行调整
                # 更稳定的方法是使用上下文对象中提供的方法
                await self.context.send_message(event, f"正在为您切换至 {target_model}...")
                # 实际切换需要通过指令系统
                from astrbot.core.command.command_manager import command_manager
                await command_manager.execute_command(fake_event, f"/model {target_model}")

            except Exception as e:
                logger.error(f"模型切换失败: {e}")
                yield event.plain_result("❌ 模型切换失败，请检查日志。")
        else:
            yield event.plain_result(f"🔍 未知的切换指令。试试发送“切 PRO”或“切 flash”吧！")

    async def terminate(self):
        '''插件被卸载/停用时的清理工作'''
        logger.info("模型切换插件已卸载。")