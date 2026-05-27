import ast
import json
from typing import List, Dict, Any
import json
import os
import re
from eval.utils import transform_func_to_json
def is_subsequence(subsequence: List[Dict[str, Any]], sequence: List[Dict[str, Any]]) -> bool:
    """
    判断subsequence是否为sequence的子序列（保持顺序）
    直接比较JSON格式的数据
    
    Args:
        subsequence: 待检查的子序列，包含JSON格式的函数调用
        sequence: 主序列，包含JSON格式的函数调用
    
    Returns:
        如果subsequence是sequence的子序列则返回True，否则返回False
    """
    if not subsequence:
        return True
    if not sequence:
        return False
    
    i = 0  # subsequence的指针
    j = 0  # sequence的指针
    
    while i < len(subsequence) and j < len(sequence):
        if subsequence[i] == sequence[j]:
            i += 1
        j += 1
    
    return i == len(subsequence)

def is_subsequence_unordered(subset: List[Dict[str, Any]], full_set: List[Dict[str, Any]]) -> bool:
    """
    判断subset是否为full_set的无序子序列（不需要保持顺序，但subset中的每个元素都要在full_set中找到）
    直接比较JSON格式的数据
    
    Args:
        subset: 待检查的子集，包含JSON格式的函数调用
        full_set: 完整集合，包含JSON格式的函数调用
    
    Returns:
        如果subset的所有元素都在full_set中则返回True，否则返回False
    """
    if not subset:
        return True
    if not full_set:
        return False
    
    # 创建full_set的副本，避免修改原列表
    full_set_copy = full_set.copy()
    
    for item in subset:
        if item in full_set_copy:
            full_set_copy.remove(item)  # 移除匹配的元素，避免重复计算
        else:
            return False
    
    return True

def check_execute_result(ground_truth: List[Dict[str, Any]], model_response: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    检查执行结果，参考response_coverage的逻辑计算ground_truth在model_response中的覆盖率
    
    Args:
        ground_truth: 真实答案的JSON格式函数调用列表
        model_response: 模型响应的JSON格式函数调用列表
    
    Returns:
        检查结果字典，包含valid字段和详细信息
    """
    try:
        # 如果ground_truth为空，直接返回True
        if not ground_truth:
            return {
                'valid': True,
                'matched_count': 0,
                'total_count': 0,
                'coverage': 1.0,
                'reason': 'ground_truth为空'
            }
        
        # 如果model_response为空但ground_truth不为空，返回False
        if not model_response:
            return {
                'valid': False,
                'matched_count': 0,
                'total_count': len(ground_truth),
                'coverage': 0.0,
                'unmatched_items': ground_truth,
                'reason': 'model_response为空但ground_truth不为空'
            }
        
        # 参考response_coverage的逻辑，检查ground_truth是否为model_response的子序列
        model_idx = 0
        matched_count = 0
        matched_items = []
        unmatched_items = []
        
        for gt_item in ground_truth:
            found = False
            # 从当前位置开始在model_response中查找匹配项
            while model_idx < len(model_response):
                if model_response[model_idx] == gt_item:
                    matched_count += 1
                    matched_items.append(gt_item)
                    found = True
                    model_idx += 1
                    break
                model_idx += 1
            
            if not found:
                unmatched_items.append(gt_item)
        
        # 计算覆盖率
        coverage = matched_count / len(ground_truth)
        
        # 判断是否完全覆盖
        if matched_count == len(ground_truth):
            return {
                'valid': True,
                'matched_count': matched_count,
                'total_count': len(ground_truth),
                'coverage': coverage,
                'matched_items': matched_items
            }
        else:
            return {
                'valid': False,
                'matched_count': matched_count,
                'total_count': len(ground_truth),
                'coverage': coverage,
                'matched_items': matched_items,
                'unmatched_items': unmatched_items,
                'reason': f'覆盖率为{coverage:.2f}，有{len(unmatched_items)}个项未匹配'
            }
            
    except Exception as e:
        return {
            'valid': False,
            'error': str(e),
            'reason': f'处理过程中出错: {e}'
        }
def classify_result(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    对items进行分类，根据involved_class进行分组
    如果raw_data里面有多个元素，则将所有元素的involved_class拼接作为分类键
    
    Args:
        items: 包含各个item的列表
    
    Returns:
        分类结果列表，每个元素包含class和list字段
    """
    # 用于存储分类结果的字典
    classification_dict = {}
    
    # 遍历所有items
    for item in items:
        # 获取valid.raw_data
        valid_data = item.get('valid', {})
        raw_data = valid_data.get('raw_data', [])
        
        # 收集raw_data中所有元素的involved_classes
        all_involved_classes = []
        for raw_item in raw_data:
            involved_classes = raw_item.get('involved_classes', [])
            all_involved_classes.extend(involved_classes)
        
        # 使用#拼接所有involved_classes作为分类键
        class_key = '#'.join(all_involved_classes)
        
        # 如果这个分类还不存在，创建新的分类
        if class_key not in classification_dict:
            classification_dict[class_key] = []
        
        # 将整个item添加到对应分类中（而不是raw_data）
        classification_dict[class_key].append(item)
    
    # 转换为所需的格式
    result = []
    for class_name, class_items in classification_dict.items():
        result.append({
            'class': class_name,
            'list': class_items
        })
    
    return result
def eval_extract_file_content(file_path):
    """
    输入一个文件路径，输出一个list
    1. 读取文件路径下的config.json文件，读取model_name
    2. 拼接成为新路径，读取新路径下面的result_valid.json文件
    3. 读取items里面的所有内容，返回一个list
    """
    try:
        # 读取config.json文件
        config_path = os.path.join(file_path, 'config.json')
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        # 修改：从runner对象中读取model_name
        model_name = config.get('runner', {}).get('model_name', '')
        safe_model_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", model_name).strip("_") or "unknown"
        
        # 拼接新路径
        new_path = os.path.join(file_path, safe_model_name, 'result_valid.json')
        
        # 读取result_valid.json文件
        with open(new_path, 'r', encoding='utf-8') as f:
            result_data = json.load(f)
        
        # 提取items里面的内容
        items = result_data.get('items', [])
        return items
        
    except Exception as e:
        print(f"读取文件时出错: {e}")
        return []

def eval_extract_task_content(json_obj)->List[Dict[str, Any]]:
    """
    输入一个json对象，根据raw_data和valid_data提取相同id的内容
    封装成为{id：id，ground_truth:ground_truth，model_response：current_model_response_extract，
             initial_config: initial_config, involved_class: involved_classes[0]}
    返回一个长度和raw_data相同长度的list
    """
    try:
        valid_data = json_obj.get('valid', {})
        raw_data = valid_data.get('raw_data', [])
        current_model_response_extract = valid_data.get('valid_data', {}).get('current_model_response_extract', [])
        
        result_list = []
        
        # 创建model_response的映射字典，方便查找
        model_response_dict = {}
        for response_item in current_model_response_extract:
            for key, value in response_item.items():
                model_response_dict[key] = value
        
        # 遍历raw_data，提取对应的内容
        for raw_item in raw_data:
            item_id = raw_item.get('id', '')
            ground_truth = raw_item.get('ground_truth', [])
            model_response = model_response_dict.get(item_id, [])
            
            # 新增：提取initial_config和involved_classes的第一个元素
            initial_config = raw_item.get('initial_config', {})
            involved_classes = raw_item.get('involved_classes', [])
            involved_class = involved_classes[0] if involved_classes else ''
            
            result_item = {
                'id': item_id,
                'ground_truth': ground_truth,
                'model_response': model_response,
                'initial_config': initial_config,
                'involved_class': involved_class
            }
            result_list.append(result_item)
        
        return result_list
        
    except Exception as e:
        print(f"处理JSON数据时出错: {e}")
        return []

def check_func_call(ground_truth: List[str], model_response: List[str]) -> Dict[str, Any]:
    """
    检查函数调用，判断ground_truth中的所有函数调用是否都在model_response中出现
    
    Args:
        ground_truth: 真实答案的函数调用列表
        model_response: 模型响应的函数调用列表
    
    Returns:
        检查结果字典，包含valid字段和详细信息
    """
    # 导入transform_func_to_json函数
    import sys
    import os
    sys.path.append(os.path.dirname(__file__))
    # from utils import transform_func_to_json
    
    try:
        # 首先调用transform_func_to_json进行转化
        gt_json = transform_func_to_json(ground_truth)
        mr_json = transform_func_to_json(model_response)
        
        # 如果ground_truth为空，直接返回True
        if not gt_json:
            return {'valid': True, 'reason': 'ground_truth为空'}
        
        # 如果model_response为空但ground_truth不为空，返回False
        if not mr_json:
            return {'valid': False, 'reason': 'model_response为空但ground_truth不为空'}
        
        # 使用双指针进行判断
        i = 0  # ground_truth的指针
        j = 0  # model_response的指针
        matched_items = []
        unmatched_items = []
        
        while i < len(gt_json):
            gt_item = gt_json[i]
            found = False
            
            # 从当前位置开始在model_response中查找匹配项
            while j < len(mr_json):
                mr_item = mr_json[j]
                
                # 检查func_name和params是否完全匹配
                if (gt_item.get('func_name') == mr_item.get('func_name') and 
                    gt_item.get('params') == mr_item.get('params')):
                    matched_items.append(gt_item)
                    found = True
                    j += 1  # 移动model_response指针
                    break
                j += 1
            
            if not found:
                unmatched_items.append(gt_item)
                # 重置j指针，为下一个ground_truth项从头开始搜索
                j = 0
            
            i += 1  # 移动ground_truth指针
        
        # 判断是否所有ground_truth中的项都找到了匹配
        if len(unmatched_items) == 0:
            return {
                'valid': True,
                'matched_count': len(matched_items),
                'total_count': len(gt_json),
                'matched_items': matched_items
            }
        else:
            return {
                'valid': False,
                'matched_count': len(matched_items),
                'total_count': len(gt_json),
                'matched_items': matched_items,
                'unmatched_items': unmatched_items,
                'reason': f'有{len(unmatched_items)}个项未匹配'
            }
            
    except Exception as e:
        return {
            'valid': False,
            'error': str(e),
            'reason': f'处理过程中出错: {e}'
        }

def check_class_instance(involved_class: str, initial_config: dict, ground_truth: list, model_response: list) -> Dict[str, Any]:
    """
    检查类实例是否相等
    
    Args:
        involved_class: 涉及的类名
        initial_config: 初始配置
        ground_truth: 真实答案的函数调用列表
        model_response: 模型响应的函数调用列表
    
    Returns:
        检查结果字典，包含valid字段和详细信息
    """
    try:
        from constants.executer_config import EXECUTER_CONFIG_MAPPING
        
        if involved_class not in EXECUTER_CONFIG_MAPPING:
            return {
                'valid': False,
                'reason': f'involved_class {involved_class} 不在EXECUTER_CONFIG_MAPPING中',
                'gt_class_instance': None,
                'mr_class_instance': None
            }
        
        handler_config = EXECUTER_CONFIG_MAPPING[involved_class]
        
        # 创建两个handler实例
        gt_handler = handler_config.executer_handler(ground_truth, initial_config)
        mr_handler = handler_config.executer_handler(model_response, initial_config)
        
        # 执行函数调用
        gt_handler._execute_funcs(ground_truth)
        mr_handler._execute_funcs(model_response)
        
        # 取出两个handler的class_instance进行比较
        gt_class_instance = gt_handler.class_instance
        mr_class_instance = mr_handler.class_instance
        
        # 将class_instance转换为字符串形式以便保存
        gt_class_instance_str = str(gt_class_instance)
        mr_class_instance_str = str(mr_class_instance)
        
        # 检查class_instance是否相等
        if gt_class_instance == mr_class_instance:
            return {
                'valid': True,
                'gt_class_instance': gt_class_instance_str,
                'mr_class_instance': mr_class_instance_str
            }
        else:
            return {
                'valid': False,
                'reason': 'class_instance不相等',
                'gt_class_instance': gt_class_instance_str,
                'mr_class_instance': mr_class_instance_str
            }
            
    except Exception as e:
        return {
            'valid': False,
            'error': str(e),
            'reason': f'处理过程中出错: {e}',
            'gt_class_instance': None,
            'mr_class_instance': None
        }
