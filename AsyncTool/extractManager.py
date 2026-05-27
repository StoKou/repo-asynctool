from dataclasses import dataclass
from typing import Optional, Any, Dict, List
import re
import time
from constants.baseClass import ExecuteFunc, ExecuteFuncs, ToolResponse, ToolResponses, ToolResponseStatus
import json
import random
import time
from utils import format_load

class ExtractManager:
    def __init__(self):
        """初始化ExecuteFuncs、ToolResponses和计数器"""
        self.execute_funcs = ExecuteFuncs(functions=[])
        self.tool_responses = ToolResponses(responses=[])
        self.id_counter = 0
        self.func_counter = 0
    
    def id2mark(self, id: str) -> Optional[str]:
        """输入id,查询ExecuteFuncs的每一个元素，找到返回对应的id_mark"""
        try:
            for func in self.execute_funcs.functions:
                if func.id == id:
                    return func.id_mark
            return None
        except Exception:
            return None
    
    def mark2id(self, id_mark: str) -> Optional[str]:
        """输入id_mark，查找ExecuteFuncs，返回id"""
        try:
            for func in self.execute_funcs.functions:
                if func.id_mark == id_mark:
                    return func.id
            return None
        except Exception:
            return None
    
    def mark2func(self, func_mark: str) -> Optional[str]:
        """输入func_mark，查找ExecuteFuncs，返回func"""
        try:
            for func in self.execute_funcs.functions:
                if func.func_mark == func_mark:
                    return func.func
            return None
        except Exception:
            return None
    
    def func2mark(self, func: str) -> Optional[str]:
        """输入func，查找ExecuteFuncs，返回func_mark"""
        try:
            for func_obj in self.execute_funcs.functions:
                if func_obj.func == func:
                    return func_obj.func_mark
            return None
        except Exception:
            return None
    
    def get_id_mark(self, id: str) -> str:
        """输入id,使用当前时间+id_counter作为id_mark，然后加一"""
        try:
            current_time = str(int(time.time()))
            id_mark = f"{current_time}{self.id_counter}"
            self.id_counter += 1
            return id_mark
        except Exception:
            return None
    
    def get_func_mark(self, func: str) -> str:
        """输入func,使用当前时间+随机数+func_counter作为func_mark,然后加一"""
        try:
            current_time = str(int(time.time()))
            random_num = str(random.randint(100000, 999999))
            func_mark = f"{current_time}{random_num}{self.func_counter}"
            self.func_counter += 1
            return func_mark
        except Exception:
            return None
    
    def input_extract(self, input_data: str) -> Optional[ExecuteFuncs]:
        """提取任务内容并创建ExecuteFuncs"""
        try:
            data = format_load(input_data)
            
            # 验证必要字段
            if not all(key in data for key in ['id', 'func_name', 'params']):
                return None
            
            # 提取基本信息
            id = data['id']
            func_name = data['func_name']
            params = data['params']
            
            # 构建函数调用格式 func_name(params_name1=params_value1, params_name2=params_value2...)
            param_strings = []
            for param_name, param_value in params.items():
                if isinstance(param_value, str):
                    param_strings.append(f'{param_name}="{param_value}"')
                else:
                    param_strings.append(f'{param_name}={param_value}')
            
            func = f"{func_name}({', '.join(param_strings)})"
            
            # 生成id_mark和func_mark
            id_mark = self.get_id_mark(id)
            func_mark = self.get_func_mark(func)
            
            # 创建ExecuteFunc对象
            execute_func = ExecuteFunc(
                id=id,
                id_mark=id_mark,
                func=func,
                func_mark=func_mark
            )
            
            # 创建ExecuteFuncs对象
            execute_funcs = ExecuteFuncs(functions=[execute_func])
            
            # 添加到主ExecuteFuncs中
            self.execute_funcs.functions.append(execute_func)
            
            return execute_funcs
            
        except Exception as e:
            print(f"Error in input_extract: {e}")
            return None

    def output_format(self, tool_response: ToolResponse) -> Optional[Dict]:
        """根据ToolResponse的status返回不同格式的json"""
        try:
            if tool_response.status == ToolResponseStatus.WAIT:
                # status=0 (WAIT)
                return {
                    'role': 'tool',
                    'content': tool_response.response
                }
            elif tool_response.status == ToolResponseStatus.FINISHED:
                # status=1 (FINISHED)
                return {
                    'role': 'tool',
                    'tool call content': tool_response.func,
                    'response': tool_response.response
                }
            else:
                return None
                
        except Exception as e:
            print(f"Error in output_format: {e}")
            return None

