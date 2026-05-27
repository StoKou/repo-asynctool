import os
import yaml
import re
import json
import ast

def format_load(raw_data: str, start_character: str = '', end_character: str = ''):
    """Format the raw data into the format that can be evaluated.

    Args:
        raw_data (str): The raw data.
        start_character (str, optional): The start character. Defaults to '', if using it, the string will be sliced from the first start_character.
        end_character (str, optional): The end character. Defaults to '', if using it, the string will be sliced to the last end_character.

    Returns:
        str: The formatted data.
    """
    if type(raw_data) != str:
        # the data has been evaluated
        return raw_data
    if "```json" in raw_data:
        raw_data = raw_data[raw_data.find("```json") + len("```json"):]
        raw_data = raw_data.strip("`")
    if start_character != '':
        raw_data = raw_data[raw_data.find(start_character):]
    if end_character != '':
        raw_data = raw_data[:raw_data.rfind(end_character) + len(end_character)]
    successful_parse = False
    try:
        data = ast.literal_eval(raw_data)
        successful_parse = True
    except Exception as e:
        pass
    try:
        if not successful_parse:
            data = json.loads(raw_data)
        successful_parse = True
    except Exception as e:
        pass
    try:
        if not successful_parse:
            data = json.loads(raw_data.replace("\'", "\""))
        successful_parse = True
    except Exception as e:
        pass

    if not successful_parse:
        try:
            # 使用正则表达式匹配JSON对象
            json_pattern = r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}'
            matches = re.findall(json_pattern, raw_data)
            if matches:
                # 取最后一个匹配的JSON
                json_candidate = matches[-1]
                data = json.loads(json_candidate)
                successful_parse = True
        except Exception as e:
            pass
    
    if not successful_parse:
        raise Exception("Cannot parse raw data")
    return data

def load_query_from_file(file_path: str) -> list:
        """
        从文件中加载查询
        """
        file_path = os.path.join(file_path)
        with open(file_path, 'r', encoding='utf-8') as f:
            data_list = json.load(f)
        return data_list

def load_config(config_path="config.yaml"):
    """
    加载配置文件
    
    Args:
        config_path (str): 配置文件路径
    
    Returns:
        dict: 配置字典
    """
    try:
        if not os.path.isabs(config_path):
            cwd_config_path = os.path.abspath(config_path)
            if os.path.exists(cwd_config_path):
                config_path = cwd_config_path
            else:
                current_dir = os.path.dirname(os.path.abspath(__file__))
                config_path = os.path.join(current_dir, config_path)
        
        with open(config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
        return config
    except FileNotFoundError:
        print(f"配置文件未找到: {config_path}")
        return None
    except Exception as e:
        print(f"加载配置文件时出错: {e}")
        return None

def bfcl_func_to_JSON(func_call):
    """
    将函数调用格式转换为JSON格式
    
    Args:
        func_call (str): 函数调用格式，如 'cd(folder="scientific_data")'
    
    Returns:
        str: JSON格式的字符串，如果解析失败返回None
    """
    try:
        # 使用正则表达式解析函数调用
        # 匹配函数名和参数部分
        pattern = r'^(\w+)\((.*)\)$'
        match = re.match(pattern, func_call.strip())
        
        if not match:
            return None
        
        func_name = match.group(1)
        params_str = match.group(2).strip()
        
        # 解析参数
        params = {}
        if params_str:
            # 处理参数字符串，支持键值对格式
            # 使用更复杂的正则来处理参数
            param_pattern = r'(\w+)\s*=\s*([^,]+)'
            param_matches = re.findall(param_pattern, params_str)
            
            for param_name, param_value in param_matches:
                param_value = param_value.strip()
                
                # 处理不同类型的参数值
                if param_value.startswith('"') and param_value.endswith('"'):
                    # 字符串值，去掉引号
                    params[param_name] = param_value[1:-1]
                elif param_value.startswith("'") and param_value.endswith("'"):
                    # 字符串值，去掉单引号
                    params[param_name] = param_value[1:-1]
                elif param_value.lower() == 'true':
                    # 布尔值true
                    params[param_name] = True
                elif param_value.lower() == 'false':
                    # 布尔值false
                    params[param_name] = False
                elif param_value.isdigit():
                    # 整数
                    params[param_name] = int(param_value)
                else:
                    # 尝试解析为浮点数，否则当作字符串
                    try:
                        params[param_name] = float(param_value)
                    except ValueError:
                        params[param_name] = param_value
        
        # 构建JSON结构（移除id字段）
        result = {
            "func_name": func_name,
            "params": params
        }
        
        # 返回JSON字符串，使用转义字符
        return json.dumps(result, separators=(',', ': ')).replace('"', '\\"')
        
    except Exception as e:
        print(f"解析函数调用时出错: {e}")
        return None

def bfcl_JSON_to_func(json_str):
    """
    将JSON格式转换为函数调用格式
    
    Args:
        json_str (str): JSON格式的字符串，如 '{"id": "file_0", "func_name": "cd", "params": {"folder": "scientific_data"}}'
                       或带转义字符的格式
    
    Returns:
        dict: 包含id和func的字典，如 {"id": "file_0", "func": "cd(folder=\"scientific_data\")"}，如果解析失败返回None
    """
    try:
        # 处理带转义字符的JSON字符串
        if '\\\"' in json_str:
            json_str = json_str.replace('\\"', '"')
        
        # 解析JSON
        data = json.loads(json_str)
        
        # 验证必要字段
        if not all(key in data for key in ['func_name', 'params']):
            return None
        
        id_value = data.get('id', '')
        func_name = data['func_name']
        params = data['params']
        
        # 构建参数字符串
        param_strings = []
        for param_name, param_value in params.items():
            if isinstance(param_value, str):
                # 字符串参数需要加单引号，不使用双引号避免转义字符
                param_strings.append(f"{param_name}='{param_value}'")
            elif isinstance(param_value, bool):
                # 布尔值转换为小写字符串
                param_strings.append(f'{param_name}={str(param_value).lower()}')
            elif isinstance(param_value, (int, float)):
                # 数字直接转换
                param_strings.append(f'{param_name}={param_value}')
            else:
                # 其他类型转为字符串并加单引号
                param_strings.append(f"{param_name}='{str(param_value)}'")
        
        # 构建函数调用格式
        if param_strings:
            func_call = f"{func_name}({', '.join(param_strings)})"
        else:
            func_call = f"{func_name}()"
        
        return {"id": id_value, "func": func_call}
        
    except json.JSONDecodeError as e:
        print(f"JSON解析错误: {e}")
        return None
    except Exception as e:
        print(f"转换JSON到函数调用时出错: {e}")
        return None

def is_subsequence(subsequence, sequence):
    """
    判断subsequence是否为sequence的子序列（保持顺序）
    先将列表中的每个函数调用转换为JSON格式再进行比较
    
    Args:
        subsequence (list): 待检查的子序列，包含函数调用字符串
        sequence (list): 主序列，包含函数调用字符串
    
    Returns:
        bool: 如果subsequence是sequence的子序列则返回True，否则返回False
    """
    if not subsequence:
        return True
    if not sequence:
        return False
    
    # 将函数调用转换为JSON格式
    sub_json = [bfcl_func_to_JSON(func) for func in subsequence]
    seq_json = [bfcl_func_to_JSON(func) for func in sequence]
    
    # 过滤掉转换失败的项
    sub_json = [item for item in sub_json if item is not None]
    seq_json = [item for item in seq_json if item is not None]
    
    i = 0  # sub_json的指针
    j = 0  # seq_json的指针
    
    while i < len(sub_json) and j < len(seq_json):
        if sub_json[i] == seq_json[j]:
            i += 1
        j += 1
    
    return i == len(sub_json)

def is_subsequence_unordered(subset, full_set):
    """
    判断subset是否为full_set的无序子序列（不需要保持顺序，但subset中的每个元素都要在full_set中找到）
    先将列表中的每个函数调用转换为JSON格式再进行比较
    
    Args:
        subset (list): 待检查的子集，包含函数调用字符串
        full_set (list): 完整集合，包含函数调用字符串
    
    Returns:
        bool: 如果subset的所有元素都在full_set中则返回True，否则返回False
    """
    if not subset:
        return True
    if not full_set:
        return False
    
    # 将函数调用转换为JSON格式
    subset_json = [bfcl_func_to_JSON(func) for func in subset]
    full_set_json = [bfcl_func_to_JSON(func) for func in full_set]
    
    # 过滤掉转换失败的项
    subset_json = [item for item in subset_json if item is not None]
    full_set_json = [item for item in full_set_json if item is not None]
    
    # 创建full_set_json的副本，避免修改原列表
    full_set_copy = full_set_json.copy()
    
    for item in subset_json:
        if item in full_set_copy:
            full_set_copy.remove(item)  # 移除匹配的元素，避免重复计算
        else:
            return False
    
    return True
