from typing import List, Optional
from dataclasses import dataclass
from constants.executer_config import EXECUTER_CONFIG_MAPPING
import random
import json

@dataclass
class ExecuterPoolItem:
    """执行器池中的项目"""
    id: str
    executer_config: object
    handler_instance: object


class ExecuterPool:
    """执行器池管理类"""
    
    def __init__(self):
        """初始化执行器池"""
        self.executerPool: List[ExecuterPoolItem] = []
    
    def add_executer(self, id: str, executer_name: str, initial_config: dict):
        """
        添加执行器到池中
        
        Args:
            id: 执行器唯一标识
            executer_name: 执行器名称
            initial_config: 初始化配置
        """
        # 检查ID是否已存在
        if self._find_executer_by_id(id):
            raise ValueError(f"执行器ID '{id}' 已存在")
        
        # 从配置映射中获取执行器配置
        if executer_name not in EXECUTER_CONFIG_MAPPING:
            raise ValueError(f"未找到执行器配置: {executer_name}")
        
        executer_config = EXECUTER_CONFIG_MAPPING[executer_name]
        
        # 创建处理器实例并初始化
        handler_instance = executer_config.executer_handler(
            func_call_list=[],  # 初始化时为空列表
            initial_config=initial_config
        )
        
        # 调用初始化配置
        handler_instance._init_config()
        
        # 创建执行器池项目并添加到池中
        pool_item = ExecuterPoolItem(
            id=id,
            executer_config=executer_config,
            handler_instance=handler_instance
        )
        
        self.executerPool.append(pool_item)
    
    def execute_func(self, id: str, func_call_list: List[str]) -> List[str]:
        """
        执行函数调用
        
        Args:
            id: 执行器ID
            func_call_list: 函数调用字符串列表
            
        Returns:
            List[str]: 执行结果列表
        """
        # 在执行器池中查找对应的执行器
        pool_item = self._find_executer_by_id(id)
        if not pool_item:
            raise ValueError(f"未找到ID为 '{id}' 的执行器")
        
        # 调用handler的_execute_funcs方法执行函数
        return pool_item.handler_instance._execute_funcs(func_call_list)
    
    def _find_executer_by_id(self, id: str) -> Optional[ExecuterPoolItem]:
        """
        根据ID查找执行器
        
        Args:
            id: 执行器ID
            
        Returns:
            Optional[ExecuterPoolItem]: 找到的执行器项目，未找到则返回None
        """
        for item in self.executerPool:
            if item.id == id:
                return item
        return None
    
    def remove_executer(self, id: str) -> bool:
        """
        从池中移除执行器
        
        Args:
            id: 执行器ID
            
        Returns:
            bool: 是否成功移除
        """
        for i, item in enumerate(self.executerPool):
            if item.id == id:
                self.executerPool.pop(i)
                return True
        return False
    
    def list_executers(self) -> List[str]:
        """
        获取所有执行器ID列表
        
        Returns:
            List[str]: 执行器ID列表
        """
        return [item.id for item in self.executerPool]

    def export_config(self, id: str) -> dict:
        """
        导出指定执行器的配置
        
        Args:
            id: 执行器ID
            
        Returns:
            dict: 执行器的当前配置
            
        Raises:
            ValueError: 当找不到指定ID的执行器时抛出
        """
        # 在执行器池中查找对应的执行器
        pool_item = self._find_executer_by_id(id)
        if not pool_item:
            raise ValueError(f"未找到ID为 '{id}' 的执行器")
        
        # 调用handler的export_config方法导出配置
        return pool_item.handler_instance.export_config()

    def export_all_configs(self) -> dict:
        """
        导出所有执行器的配置
        
        Returns:
            dict: 所有执行器的配置，格式为 {id: {id: id, final_config: config}}
        """
        all_configs = {}
        for item in self.executerPool:
            try:
                config = item.handler_instance.export_config()
                all_configs[item.id] = {
                    "id": item.id,
                    "final_config": config
                }
            except Exception as e:
                all_configs[item.id] = {
                    "id": item.id,
                    "final_config": {"error": f"导出配置失败: {str(e)}"}
                }
        
        return all_configs


