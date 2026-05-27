import re
import ast
from typing import List, Tuple, Set

def extract_func(func_list: List[str]) -> List[str]:
    """
    从函数调用列表中提取函数名
    """
    func_names = []
    
    for func_call in func_list:
        # 直接使用ast解析函数调用
        tree = ast.parse(func_call.strip(), mode='eval')
        if isinstance(tree.body, ast.Call):
            if isinstance(tree.body.func, ast.Name):
                func_names.append(tree.body.func.id)
    
    return func_names

def compute_f1score_func(model_response: List[str], ground_truth: List[str]) -> float:
    """
    计算两个函数列表的F1分数
    """
    funcs1 = set(extract_func(model_response))
    funcs2 = set(extract_func(ground_truth))
    
    if len(funcs1) == 0 and len(funcs2) == 0:
        return 1.0
    
    intersection = funcs1.intersection(funcs2)
    
    if len(funcs1) == 0:
        precision = 0.0
    else:
        precision = len(intersection) / len(funcs1)
    
    if len(funcs2) == 0:
        recall = 0.0
    else:
        recall = len(intersection) / len(funcs2)
    
    if precision + recall == 0:
        return 0.0
    
    f1_score = 2 * (precision * recall) / (precision + recall)
    return f1_score

def extract_params(func_list: List[str]) -> List[Tuple[str, str, str]]:
    """
    提取函数名、参数名、参数值的三元组
    """
    params_list = []
    
    for func_call in func_list:
        # 直接使用ast解析函数调用
        tree = ast.parse(func_call.strip(), mode='eval')
        if isinstance(tree.body, ast.Call):
            if isinstance(tree.body.func, ast.Name):
                func_name = tree.body.func.id
                
                # 解析关键字参数
                for keyword in tree.body.keywords:
                    param_name = keyword.arg
                    # 将参数值转换为字符串表示
                    param_value = ast.unparse(keyword.value) if hasattr(ast, 'unparse') else _ast_to_string(keyword.value)
                    params_list.append((func_name, param_name, param_value))
                
                # 解析位置参数（如果需要的话）
                for i, arg in enumerate(tree.body.args):
                    param_value = ast.unparse(arg) if hasattr(ast, 'unparse') else _ast_to_string(arg)
                    params_list.append((func_name, f"arg_{i}", param_value))
    
    return params_list

def compute_f1score_params(model_response: List[str], ground_truth: List[str]) -> float:
    """
    计算两个参数列表的F1分数
    """
    params1 = set(extract_params(model_response))
    params2 = set(extract_params(ground_truth))
    
    if len(params1) == 0 and len(params2) == 0:
        return 1.0
    
    intersection = params1.intersection(params2)
    
    if len(params1) == 0:
        precision = 0.0
    else:
        precision = len(intersection) / len(params1)
    
    if len(params2) == 0:
        recall = 0.0
    else:
        recall = len(intersection) / len(params2)
    
    if precision + recall == 0:
        return 0.0
    
    f1_score = 2 * (precision * recall) / (precision + recall)
    return f1_score

def check_config(config1: dict, config2: dict) -> dict:
    """
    检查两个配置是否完全相同
    """
    import json
    
    # 将字典转换为JSON字符串进行比较，确保键的顺序一致
    try:
        config1_str = json.dumps(config1, sort_keys=True)
        config2_str = json.dumps(config2, sort_keys=True)
        is_same = config1_str == config2_str
    except (TypeError, ValueError):
        # 如果无法序列化，直接比较字典
        is_same = config1 == config2
        return {'valid': False}
    if is_same:
        return {'valid': True}
    else:
        return {'valid': False}

def _ast_to_string(node):
    """
    将AST节点转换为字符串表示（用于Python < 3.9的兼容性）
    """
    if isinstance(node, ast.Constant):
        return repr(node.value)
    elif isinstance(node, ast.Str):  # Python < 3.8
        return repr(node.s)
    elif isinstance(node, ast.Num):  # Python < 3.8
        return str(node.n)
    elif isinstance(node, ast.List):
        elements = [_ast_to_string(elt) for elt in node.elts]
        return '[' + ', '.join(elements) + ']'
    elif isinstance(node, ast.Name):
        return node.id
    else:
        try:
            return repr(ast.literal_eval(node))
        except (ValueError, SyntaxError):
            return ast.unparse(node) if hasattr(ast, 'unparse') else repr(node)

def transform_func_to_json(func_list: List[str]) -> List[dict]:
    """
    将函数调用字符串列表转换为JSON格式的字典列表
    
    Args:
        func_list: 函数调用字符串列表，如 ['func(a=1, b="test")', 'other_func(x=2)']
    
    Returns:
        JSON格式的字典列表，如 [{"func_name": "func", "params": {"a": 1, "b": "test"}}, ...]
    """
    json_list = []
    
    for func_call in func_list:
        try:
            # 使用ast解析函数调用
            tree = ast.parse(func_call.strip(), mode='eval')
            if isinstance(tree.body, ast.Call):
                if isinstance(tree.body.func, ast.Name):
                    func_name = tree.body.func.id
                    params = {}
                    
                    # 解析关键字参数
                    for keyword in tree.body.keywords:
                        param_name = keyword.arg
                        # 评估参数值
                        try:
                            param_value = ast.literal_eval(keyword.value)
                        except (ValueError, SyntaxError):
                            # 如果无法评估，使用字符串表示
                            param_value = ast.unparse(keyword.value) if hasattr(ast, 'unparse') else _ast_to_string(keyword.value)
                        params[param_name] = param_value
                    
                    # 解析位置参数
                    for i, arg in enumerate(tree.body.args):
                        try:
                            param_value = ast.literal_eval(arg)
                        except (ValueError, SyntaxError):
                            param_value = ast.unparse(arg) if hasattr(ast, 'unparse') else _ast_to_string(arg)
                        params[f"arg_{i}"] = param_value
                    
                    json_list.append({
                        "func_name": func_name,
                        "params": params
                    })
        except (SyntaxError, ValueError) as e:
            # 如果解析失败，跳过这个函数调用
            continue
    
    return json_list
