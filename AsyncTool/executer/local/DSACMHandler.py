import json
from executer.base_executer import BaseExecuter
from executer.local.nestful.DataStructureAndCollectionManagement import DataStructureAndCollectionManagement


class DSACMHandler(BaseExecuter):
    """数据结构和集合管理处理器"""
    
    def __init__(self, func_call_list: list[str], initial_config: dict):
        """
        初始化数据结构和集合管理处理器
        
        Args:
            func_call_list: 函数调用字符串列表
            initial_config: 初始配置字典
        """
        self.class_instance = None
        super().__init__(func_call_list, initial_config)
    
    def _init_config(self):
        """
        初始化配置 - 创建DataStructureAndCollectionManagement实例
        """
        # 创建DataStructureAndCollectionManagement实例
        self.class_instance = DataStructureAndCollectionManagement()
        # No additional initial state is required for this executor.
    
    def _execute_funcs(self, func_call_list: list[str]) -> list[str]:
        """
        执行多轮函数调用
        
        Args:
            func_call_list: 函数调用字符串列表
        
        Returns:
            list[str]: 执行结果列表
        """
        import inspect
        
        # 创建方法名映射
        class_method_name_mapping = {}
        instance_name = "class_instance"
        
        # 获取所有方法名并映射到实例
        for method_name, method in inspect.getmembers(self.class_instance, predicate=inspect.ismethod):
            # 跳过私有方法
            if method_name.startswith("_"):
                continue
            class_method_name_mapping[method_name] = instance_name
        
        execution_results = []
        
        # 执行每个函数调用
        for func_call in func_call_list:
            try:
                # 执行白名单函数调用
                func_call_result = self._execute_safe_method_call(func_call, class_method_name_mapping)
                
                # 处理返回结果
                if isinstance(func_call_result, dict):
                    try:
                        func_call_result = json.dumps(func_call_result, ensure_ascii=False)
                    except (TypeError, ValueError):
                        func_call_result = str(func_call_result)
                elif func_call_result is None:
                    func_call_result = "None"
                else:
                    func_call_result = str(func_call_result)
                
                execution_results.append(func_call_result)
                
            except Exception as e:
                execution_results.append(f"Error during execution: {str(e)}")
        
        # 添加处理逻辑：将最后一个执行结果添加到config中
        if execution_results:
            last_result = execution_results[-1]
            self.class_instance.config["result"] = last_result
        
        return execution_results
    
    def export_config(self) -> dict:
        """
        导出当前配置
        
        Returns:
            dict: 当前配置字典
        """
        if self.class_instance is None:
            raise RuntimeError("数据结构和集合管理实例尚未初始化")
        
        # 调用class_instance的export_config方法导出配置
        return self.class_instance.export_config()


