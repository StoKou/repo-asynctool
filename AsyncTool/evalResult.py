import os
import json
import csv
import argparse
import sys
import warnings
from typing import List, Dict, Any
from eval.utils import compute_f1score_func, compute_f1score_params, check_config
from eval.utils_check import eval_extract_file_content, eval_extract_task_content, check_func_call, check_execute_result, classify_result, check_class_instance
from executerPool import ExecuterPool
from constants.executer_config import EXECUTER_CONFIG_MAPPING
import pandas as pd

# 忽略SyntaxWarning警告
warnings.filterwarnings("ignore", category=SyntaxWarning)

class EvalResult:
    """评估结果处理类"""
    
    def __init__(self, save_path: str = None):
        """
        初始化评估结果类
        
        Args:
            save_path: 保存路径
        """
        self.save_path = save_path
        
        # 初始化各种准确率相关的属性
        self.acc_config = []
        self.acc_task = []
        self.acc_final = []
        self.func_f1score = []
        self.param_f1score = []
        
        # 初始化细粒度指标
        self.acc_config_all = []
        self.acc_task_all = []
        self.acc_final_all = []
        
        # 初始化结果存储
        self.result_json = []
        
        # 初始化处理过程
        self.process_list = []

    def compute_acc(self, task_list: List[Dict[str, Any]]) -> Dict[str, List[int]]:
        """
        计算准确率函数
        
        Args:
            task_list: 任务列表
            
        Returns:
            Dict: 包含acc_config、acc_task、acc_final、func_f1score、param_f1score、
                  acc_config_all、acc_task_all、acc_final_all的评估结果
        """
        acc_length = len(task_list)
        
        # 初始化参数，初始化为0，长度为acc_length
        acc_config = [0] * acc_length
        acc_task = [0] * acc_length
        acc_final = [0] * acc_length
        func_f1score = [0.0] * acc_length  
        param_f1score = [0.0] * acc_length  
        
        # 初始化细粒度指标
        acc_config_all = []
        acc_task_all = []
        acc_final_all = []
        
        # 初始化process_list
        process_list = []
        
        for index, task_item in enumerate(task_list):
            flag_task = True
            flag_config = True
            
            # 初始化process_list_item
            process_list_item = {
                'id': task_item.get('id', ''),
                'sub_task': []
            }
            
            # 从task_item中提取任务数据
            task_data = eval_extract_task_content(task_item)
            
            # 获取task_data长度
            task_data_length = len(task_data)
            
            # 初始化细粒度跟踪列表
            acc_config_all_item = [0] * task_data_length
            acc_task_all_item = [0] * task_data_length
            
            # 初始化当前任务的F1分数累计值
            task_func_f1_sum = 0.0
            task_param_f1_sum = 0.0
            task_count = len(task_data)
            
            for index_task_data, task in enumerate(task_data):
                # 初始化当前子任务的flag
                current_task_flag = True
                current_config_flag = True
                
                # 初始化process_list_sub_item
                process_list_sub_item = {
                    'id': task.get('id', '')
                }
                
                # 先计算f1-score
                try:
                    func_f1 = compute_f1score_func(task.get('model_response', []), task.get('ground_truth', []))
                    param_f1 = compute_f1score_params(task.get('model_response', []), task.get('ground_truth', []))
                    task_func_f1_sum += func_f1
                    task_param_f1_sum += param_f1
                except Exception as e:
                    warning = f"F1 calculation failed for task {task.get('id', '')}: {e}"
                    warnings.warn(warning)
                    process_list_sub_item['f1_error'] = warning
                
                # 评估任务完成性
                try:
                    # 首先调用check_func_call检查
                    func_check_result = check_func_call(
                        task.get('ground_truth', []), 
                        task.get('model_response', [])
                    )
                    
                    # 把check_func_call返回结果添加到process_list_sub_item中
                    process_list_sub_item['check_func_call'] = func_check_result

                    # 再调用check_execute_result检查执行结果
                    try:    
                        involved_class = task['involved_class']
                        initial_config = task['initial_config']
                        
                        # 获取对应的handler配置
                        if involved_class in EXECUTER_CONFIG_MAPPING:
                            handler_config = EXECUTER_CONFIG_MAPPING[involved_class]
                            
                            # 创建两个handler实例
                            gt_handler = handler_config.executer_handler(task['ground_truth'], initial_config)
                            mr_handler = handler_config.executer_handler(task['model_response'], initial_config)
                            
                            # 执行ground_truth和model_response得到结果
                            gt_results = gt_handler._execute_funcs(task['ground_truth'])
                            mr_results = mr_handler._execute_funcs(task['model_response'])
                            
                            # 将结果转换为JSON格式进行比较
                            from eval.utils import transform_func_to_json
                            gt_json = transform_func_to_json(task['ground_truth'])
                            mr_json = transform_func_to_json(task['model_response'])
                            
                            # 调用check_execute_result检查执行结果
                            execute_check_result = check_execute_result(gt_json, mr_json)
                            
                            # 把check_execute_result返回结果添加到process_list_sub_item中
                            process_list_sub_item['check_execute_result'] = execute_check_result
                            
                            if not execute_check_result.get('valid', False):
                                current_task_flag = False
                                flag_task = False
                        else:
                            current_task_flag = False
                            flag_task = False
                            process_list_sub_item['check_execute_result'] = {
                                'valid': False,
                                'reason': f'involved_class {involved_class} 不在EXECUTER_CONFIG_MAPPING中'
                            }
                    except Exception as e:
                        current_task_flag = False
                        flag_task = False
                        process_list_sub_item['check_execute_result'] = {
                            'valid': False,
                            'reason': f'check_execute_result处理过程中出错: {e}'
                        }
                        
                except Exception as e:
                    current_task_flag = False
                    flag_task = False
                    process_list_sub_item['check_func_call'] = {
                        'valid': False,
                        'error': str(e),
                        'reason': f'check_func_call处理过程中出错: {e}'
                    }
                
                # 如果当前子任务正确，设置acc_task_all_item对应位置为1
                if current_task_flag:
                    acc_task_all_item[index_task_data] = 1
                
                # 评估配置完成度
                try:
                    # 取出involved_class和initial_config
                    involved_class = task['involved_class']
                    initial_config = task['initial_config']
                    
                    # 调用check_class_instance函数
                    class_instance_check_result = check_class_instance(
                        involved_class,
                        initial_config,
                        task['ground_truth'],
                        task['model_response']
                    )
                    
                    # 把结果添加到process_list_sub_item
                    process_list_sub_item['check_class_instance'] = class_instance_check_result
                    
                    if not class_instance_check_result.get('valid', False):
                        current_config_flag = False
                        flag_config = False
                    
                except Exception as e:
                    current_config_flag = False
                    flag_config = False
                    process_list_sub_item['check_class_instance'] = {
                        'valid': False,
                        'error': str(e),
                        'reason': f'check_class_instance处理过程中出错: {e}'
                    }
                
                # 如果当前子任务配置正确，设置acc_config_all_item对应位置为1
                if current_config_flag:
                    acc_config_all_item[index_task_data] = 1
                
                # 遍历完一个index_task_data，把process_list_sub_item添加到sub_task的列表当中
                process_list_item['sub_task'].append(process_list_sub_item)
            
            # 遍历完成task_data后，添加到总列表中
            acc_task_all.append(acc_task_all_item)
            acc_config_all.append(acc_config_all_item)
            
            # 计算acc_final_all_item
            acc_final_all_item = [1 if acc_config_all_item[i] == 1 and acc_task_all_item[i] == 1 else 0 
                                  for i in range(task_data_length)]
            acc_final_all.append(acc_final_all_item)
            
            # 计算当前任务的平均F1分数
            if task_count > 0:
                func_f1score[index] = task_func_f1_sum / task_count
                param_f1score[index] = task_param_f1_sum / task_count
            
            # 只有task的每一个任务都通过评估，才修改对应的参数
            if flag_task:
                acc_task[index] = 1
            if flag_config:
                acc_config[index] = 1
            
            # 只有在acc_config和acc_task都为1的情况下，acc_final才为1
            if acc_config[index] == 1 and acc_task[index] == 1:
                acc_final[index] = 1
            
            # 遍历完task_data，把process_list_item添加到process_list
            process_list.append(process_list_item)
        
        return {
            'acc_config': acc_config,
            'acc_task': acc_task,
            'acc_final': acc_final,
            'func_f1score': func_f1score,  
            'param_f1score': param_f1score,
            'acc_config_all': acc_config_all,
            'acc_task_all': acc_task_all,
            'acc_final_all': acc_final_all,

        },process_list


    def eval_process(self, file_path: str) -> List[Dict[str, Any]]:
        """
        评估过程主函数
        
        Args:
            file_path: 结果文件路径
            
        Returns:
            List[Dict]: 包含每个分类的class和acc结果的列表
        """
        # 读取文件内容
        task_list = eval_extract_file_content(file_path)
        
        # 对结果进行分类
        classified_results = classify_result(task_list)
        
        # 对每个分类分别计算准确率
        result = []
        for classification in classified_results:
            class_name = classification['class']
            class_task_list = classification['list']
            
            # 计算当前分类的准确率
            acc_result, process_list = self.compute_acc(class_task_list)
            
            result.append({
                'class': class_name,    
                'acc': acc_result,
                'process_list': process_list
            })
        
        # 将结果保存到实例变量中
        self.result_json = result
        return result

    def save_result(self, result_json: List[Dict[str, Any]] = None, save_path: str = None):
        """
        保存评估结果
        
        Args:
            result_json: 评估结果列表，如果为None则使用实例变量
            save_path: 保存路径，如果为None则使用实例变量
        """
        if result_json is None:
            result_json = self.result_json
        if save_path is None:
            save_path = self.save_path
            
        if not save_path:
            raise ValueError("保存路径不能为空")
            
        # 保存完整结果 - 首先取出所有acc内容，拼接形成完整的list
        all_acc_data = {
            'acc_config': [],
            'acc_task': [],
            'acc_final': [],
            'func_f1score': [],
            'param_f1score': [],
            'acc_config_all': [],
            'acc_task_all': [],
            'acc_final_all': []
        }
        
        # 拼接所有分类的数据
        for result_item in result_json:
            acc_data = result_item['acc']
            for key in ['acc_config', 'acc_task', 'acc_final', 'func_f1score', 'param_f1score']:
                all_acc_data[key].extend(acc_data[key])
            # 拼接细粒度指标
            all_acc_data['acc_config_all'].extend(acc_data['acc_config_all'])
            all_acc_data['acc_task_all'].extend(acc_data['acc_task_all'])
            all_acc_data['acc_final_all'].extend(acc_data['acc_final_all'])
        
        # 保存每个指标的完整数据为CSV文件
        for key, values in all_acc_data.items():
            if key not in ['acc_config_all', 'acc_task_all', 'acc_final_all']:
                csv_filename = os.path.join(save_path, f"{key}.csv")
                with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(['index', 'value'])  # 写入表头
                    for index, value in enumerate(values):
                        writer.writerow([index, value])
        
        # 计算细粒度指标的统计信息
        total_num_all = 0
        for acc_task_item in all_acc_data['acc_task_all']:
            total_num_all += len(acc_task_item)

        # 计算true_num_all
        true_num_all_task = 0
        for acc_task_item in all_acc_data['acc_task_all']:
            true_num_all_task += sum(acc_task_item)

        true_num_all_config = 0
        for acc_config_item in all_acc_data['acc_config_all']:
            true_num_all_config += sum(acc_config_item)

        true_num_all_final = 0
        for acc_final_item in all_acc_data['acc_final_all']:
            true_num_all_final += sum(acc_final_item)

        # 计算细粒度准确率
        acc_task_all_rate = true_num_all_task / total_num_all if total_num_all > 0 else 0
        acc_config_all_rate = true_num_all_config / total_num_all if total_num_all > 0 else 0
        acc_final_all_rate = true_num_all_final / total_num_all if total_num_all > 0 else 0

        # 保存细粒度指标
        self._save_detailed_metrics(all_acc_data, save_path)
        
        # 计算指标并保存result.csv
        self._save_result_csv(all_acc_data, result_json, save_path, 
                             acc_task_all_rate, acc_config_all_rate, acc_final_all_rate,
                             true_num_all_task, total_num_all)

        self._save_process_list(result_json, save_path)

    def _save_process_list(self, result_json: List[Dict[str, Any]], save_path: str):
        """保存处理过程的私有方法"""
        process_list = []
        for result_item in result_json:
            process_list.append(result_item['process_list'])
        
        # 在保存JSON时确保正确处理特殊字符
        try:
            with open(os.path.join(save_path, 'process_list.json'), 'w', encoding='utf-8') as f:
                json.dump(process_list, f, ensure_ascii=False, indent=4, default=str)
        except Exception as e:
            # 如果直接保存失败，尝试清理数据后再保存
            cleaned_process_list = self._clean_process_list_data(process_list)
            with open(os.path.join(save_path, 'process_list.json'), 'w', encoding='utf-8') as f:
                json.dump(cleaned_process_list, f, ensure_ascii=False, indent=4)

    def _clean_process_list_data(self, process_list):
        """清理process_list中可能导致JSON序列化问题的数据"""
        def clean_dict(obj):
            if isinstance(obj, dict):
                return {k: clean_dict(v) for k, v in obj.items()}
            elif isinstance(obj, list):
                return [clean_dict(item) for item in obj]
            elif isinstance(obj, str):
                # 替换可能导致问题的转义序列
                return obj.replace('\\', '\\\\')
            else:
                return obj
        
        return clean_dict(process_list)

    def _save_detailed_metrics(self, all_acc_data: Dict, save_path: str):
        """保存细粒度指标的私有方法"""
        # acc_task_all细粒度保存 - 宽格式
        if all_acc_data['acc_task_all']:
            # 获取最大的子任务数量来确定列数
            max_subtasks = max(len(item) for item in all_acc_data['acc_task_all'])
            
            # 创建列名
            columns = ['index'] + [f'value{i+1}' for i in range(max_subtasks)]
            
            # 创建数据
            acc_task_all_data = []
            for index, acc_task_item in enumerate(all_acc_data['acc_task_all']):
                row = [index] + acc_task_item + [-1] * (max_subtasks - len(acc_task_item))  # 用-1填充短的列表
                acc_task_all_data.append(row)
            
            acc_task_all_df = pd.DataFrame(acc_task_all_data, columns=columns)
            acc_task_all_df.to_csv(os.path.join(save_path, 'acc_task_all.csv'), index=False)

        # acc_config_all细粒度保存 - 宽格式
        if all_acc_data['acc_config_all']:
            # 获取最大的子任务数量来确定列数
            max_subtasks = max(len(item) for item in all_acc_data['acc_config_all'])
            
            # 创建列名
            columns = ['index'] + [f'value{i+1}' for i in range(max_subtasks)]
            
            # 创建数据
            acc_config_all_data = []
            for index, acc_config_item in enumerate(all_acc_data['acc_config_all']):
                row = [index] + acc_config_item + [-1] * (max_subtasks - len(acc_config_item))  # 用-1填充短的列表
                acc_config_all_data.append(row)
            
            acc_config_all_df = pd.DataFrame(acc_config_all_data, columns=columns)
            acc_config_all_df.to_csv(os.path.join(save_path, 'acc_config_all.csv'), index=False)

        # acc_final_all细粒度保存 - 宽格式
        if all_acc_data['acc_final_all']:
            # 获取最大的子任务数量来确定列数
            max_subtasks = max(len(item) for item in all_acc_data['acc_final_all'])
            
            # 创建列名
            columns = ['index'] + [f'value{i+1}' for i in range(max_subtasks)]
            
            # 创建数据
            acc_final_all_data = []
            for index, acc_final_item in enumerate(all_acc_data['acc_final_all']):
                row = [index] + acc_final_item + [-1] * (max_subtasks - len(acc_final_item))  # 用-1填充短的列表
                acc_final_all_data.append(row)
            
            acc_final_all_df = pd.DataFrame(acc_final_all_data, columns=columns)
            acc_final_all_df.to_csv(os.path.join(save_path, 'acc_final_all.csv'), index=False)

    def _save_result_csv(self, all_acc_data: Dict, result_json: List, save_path: str,
                        acc_task_all_rate: float, acc_config_all_rate: float, acc_final_all_rate: float,
                        true_num_all_task: int, total_num_all: int):
        """保存result.csv的私有方法"""
        try:
            # 读取config.json获取模型信息
            config_path = os.path.join(save_path, 'config.json')
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            model_name = config.get('runner', {}).get('model_name', 'unknown_model')
            
            result_csv_path = os.path.join(save_path, 'result.csv')
            
            with open(result_csv_path, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                
                # 写入表头
                headers = ['model_name', 'class', 'avg_func_f1score', 'avg_param_f1score', 'acc_task', 'acc_config', 'acc_final', 'true_num', 'total_num', 'acc_task_all', 'acc_config_all', 'acc_final_all', 'true_num_all', 'total_num_all']
                writer.writerow(headers)
                
                # 第一行：写入所有acc内容的计算结果
                def calculate_metrics(acc_data):
                    total_count = len(acc_data['acc_config']) if acc_data['acc_config'] else 0
                    if total_count == 0:
                        return [0.0, 0.0, 0.0, 0.0, 0.0, 0, 0]
                    
                    avg_func_f1 = sum(acc_data['func_f1score']) / total_count
                    avg_param_f1 = sum(acc_data['param_f1score']) / total_count
                    acc_task = sum(acc_data['acc_task']) / total_count
                    acc_config = sum(acc_data['acc_config']) / total_count
                    acc_final = sum(acc_data['acc_final']) / total_count
                    
                    # 计算true_num和total_num
                    true_num = sum(acc_data['acc_final'])  # 完全正确的数量
                    total_num = total_count  # 总数量
                    
                    return [avg_func_f1, avg_param_f1, acc_task, acc_config, acc_final, true_num, total_num]
                
                # 写入总体结果
                overall_metrics = calculate_metrics(all_acc_data)
                overall_row = [model_name, 'overall'] + [f"{metric:.4f}" if i < 5 else str(int(metric)) for i, metric in enumerate(overall_metrics)] + [f"{acc_task_all_rate:.4f}", f"{acc_config_all_rate:.4f}", f"{acc_final_all_rate:.4f}", str(true_num_all_task), str(total_num_all)]
                writer.writerow(overall_row)
                
                # 写入每个分类的结果
                for result_item in result_json:
                    class_name = result_item['class']
                    acc_data = result_item['acc']
                    
                    # 计算当前分类的细粒度指标
                    class_total_num_all = 0
                    for acc_task_item in acc_data['acc_task_all']:
                        class_total_num_all += len(acc_task_item)

                    class_true_num_all_task = 0
                    for acc_task_item in acc_data['acc_task_all']:
                        class_true_num_all_task += sum(acc_task_item)

                    class_true_num_all_config = 0
                    for acc_config_item in acc_data['acc_config_all']:
                        class_true_num_all_config += sum(acc_config_item)

                    class_true_num_all_final = 0
                    for acc_final_item in acc_data['acc_final_all']:
                        class_true_num_all_final += sum(acc_final_item)

                    class_acc_task_all_rate = class_true_num_all_task / class_total_num_all if class_total_num_all > 0 else 0
                    class_acc_config_all_rate = class_true_num_all_config / class_total_num_all if class_total_num_all > 0 else 0
                    class_acc_final_all_rate = class_true_num_all_final / class_total_num_all if class_total_num_all > 0 else 0
                    
                    class_metrics = calculate_metrics(acc_data)
                    class_row = [model_name, class_name] + [f"{metric:.4f}" if i < 5 else str(int(metric)) for i, metric in enumerate(class_metrics)] + [f"{class_acc_task_all_rate:.4f}", f"{class_acc_config_all_rate:.4f}", f"{class_acc_final_all_rate:.4f}", str(class_true_num_all_task), str(class_total_num_all)]
                    writer.writerow(class_row)
                    
        except Exception as e:
            print(f"保存 result.csv 时出错: {e}", file=sys.stderr)
            raise

    def eval_all(self, file_path: str = None):
        """
        完整的评估流程
        
        Args:
            file_path: 评估文件路径，如果为None则使用实例变量save_path
        """
        if file_path is None:
            file_path = self.save_path
            
        if not file_path:
            raise ValueError("文件路径不能为空")
            
        result = self.eval_process(file_path)
        self.save_result(result, file_path)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Evaluate an AsyncTool result directory.")
    parser.add_argument(
        "--save-path",
        required=True,
        help="Path to the timestamped result directory generated by AsyncTool/runner.py.",
    )
    args = parser.parse_args()

    evaluator = EvalResult(args.save_path)
    evaluator.eval_all()
