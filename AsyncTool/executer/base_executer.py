import ast


class BaseExecuter:
    """基础执行器类"""
    
    def __init__(self, func_call_list: list[str], initial_config: dict):
        """
        初始化执行器
        
        Args:
            func_call_list: 函数调用字符串列表
            initial_config: 初始配置字典
        """
        self.func_call_list = func_call_list
        self.initial_config = initial_config
        self._init_config()
    
    def _init_config(self):
        """
        初始化配置
        
        子类可以重写此方法来处理初始配置
        """
        pass
    
    def _execute_funcs(self, func_call_list: list[str]):
        """
        执行函数调用列表
        
        Args:
            func_call_list: 函数调用字符串列表
        
        Raises:
            NotImplementedError: 子类必须实现此方法
        """
        raise NotImplementedError

    def _execute_safe_method_call(self, func_call: str, method_mapping: dict):
        """Execute a whitelisted method call with literal-only arguments."""
        try:
            tree = ast.parse(func_call.strip(), mode="eval")
        except SyntaxError as exc:
            raise ValueError(f"Invalid function-call syntax: {func_call}") from exc

        if not isinstance(tree.body, ast.Call) or not isinstance(tree.body.func, ast.Name):
            raise ValueError(f"Only direct function calls are allowed: {func_call}")

        func_name = tree.body.func.id
        if func_name.startswith("_") or "__" in func_name or func_name not in method_mapping:
            raise ValueError(f"Function call {func_name} is not allowed.")

        instance_name = method_mapping[func_name]
        target_instance = getattr(self, instance_name, None)
        if target_instance is None:
            raise ValueError(f"Executor instance {instance_name} is not available.")

        method = getattr(target_instance, func_name, None)
        if method is None or not callable(method):
            raise ValueError(f"Function call {func_name} is not callable.")

        args = [ast.literal_eval(arg) for arg in tree.body.args]
        kwargs = {}
        for keyword in tree.body.keywords:
            if keyword.arg is None:
                raise ValueError("Expanded keyword arguments are not allowed.")
            kwargs[keyword.arg] = ast.literal_eval(keyword.value)

        return method(*args, **kwargs)

    def export_config(self) -> dict:
        """
        导出当前配置
        
        Returns:
            dict: 当前配置字典
        
        Raises:
            NotImplementedError: 子类必须实现此方法
        """
        raise NotImplementedError
