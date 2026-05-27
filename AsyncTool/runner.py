import os
import datetime
import sys
import re
import json
from constants.model_config import MODEL_CONFIG_MAPPING_OFFICIAL, LOCAL_MODEL_CONFIG_MAPPING, OPENROUTER_MODEL_CONFIG_MAPPING
from constants.baseClass import ExecuteFunc, ToolResponses, ToolResponseStatus
from constants.historyClass import HistoryType, HistorySimple, HistoryDetail, HistoryValid
from historyManager import HistoryManager
from extractManager import ExtractManager
from executerProcess import executerProcess
from executerPool import ExecuterPool
from dotenv import load_dotenv
from prompt import SINGLE_FUNCTION_SYSTEM_PROMPT_WITHOUT_FUNC_DOC, QUERY_PROMPT
from constants.executer_config import EXECUTER_CONFIG_MAPPING
from constants.category_mapping import MULTI_TURN_FUNC_DOC_FILE_MAPPING
from utils import load_config, load_query_from_file
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed, TimeoutError
import concurrent.futures
import time

load_dotenv()
# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def create_handler(model_name, temperature=0.7):
    """
    创建模型处理器实例
    
    Args:
        model_name (str): 模型名称
        temperature (float): 温度参数，默认0.7
    
    Returns:
        handler: 模型处理器实例
    """
    # 首先检查官方配置
    if model_name in MODEL_CONFIG_MAPPING_OFFICIAL:
        model_config = MODEL_CONFIG_MAPPING_OFFICIAL[model_name]
    # 如果官方配置中没有，再检查openrouter配置
    elif model_name in OPENROUTER_MODEL_CONFIG_MAPPING:
        model_config = OPENROUTER_MODEL_CONFIG_MAPPING[model_name]
    elif model_name in LOCAL_MODEL_CONFIG_MAPPING:
        model_config = LOCAL_MODEL_CONFIG_MAPPING[model_name]
    else:
        raise ValueError(f"不支持的模型: {model_name}。请检查模型名称是否在 MODEL_CONFIG_MAPPING_OFFICIAL 或 MODEL_CONFIG_MAPPING 中")
    
    # 创建处理器实例，直接使用配置中的API密钥
    handler = model_config.model_handler(
        model_name=model_config.model_name,
        temperature=temperature,
        base_url=model_config.base_url,
        api_key=model_config.api_key
    )
    
    return handler

def get_func_content(ground_truth, involved_class, func_filter=True):
    """
    根据involved_class获取对应的multi_turn_func_doc文件内容
    
    Args:
        ground_truth (list): 包含函数调用的真实答案列表
        involved_class (str): 类名，如 "GorillaFileSystem", "MathAPI" 等
        func_filter (bool): 是否过滤函数，True时只返回ground_truth中出现的函数，False时返回所有函数
    
    Returns:
        list: 函数定义列表，如果文件不存在或类名不匹配则返回None
    """
    # 检查involved_class是否在映射中
    if involved_class not in MULTI_TURN_FUNC_DOC_FILE_MAPPING:
        return None
    
    # 获取对应的文件名
    filename = MULTI_TURN_FUNC_DOC_FILE_MAPPING[involved_class]
    
    # 构建文件路径
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # format：tools的格式全部统一
    file_path = os.path.join(current_dir, "constants/func_doc", filename)
    
    try:
        # 读取所有函数定义
        all_functions = []
        with open(file_path, 'r', encoding='utf-8') as f:
            file_lines = f.readlines()
            for line in file_lines:
                line = line.strip()
                if line:  # 跳过空行
                    all_functions.append(json.loads(line))
        
        # 如果不需要过滤，直接返回所有函数
        if not func_filter:
            return all_functions
        
        # 从ground_truth中提取函数名称
        func_names = set()
        for gt_item in ground_truth:
            # 使用正则表达式提取函数名 (匹配函数名直到第一个括号)
            match = re.match(r'^([a-zA-Z_][a-zA-Z0-9_]*)\s*\(', gt_item.strip())
            if match:
                func_names.add(match.group(1))
        
        # 过滤出ground_truth中出现的函数
        filtered_functions = []
        for func in all_functions:
            if func.get('name') in func_names:
                filtered_functions.append(func)
        
        return filtered_functions
        
    except FileNotFoundError:
        print(f"文件未找到: {file_path}")
        return None
    except Exception as e:
        print(f"读取文件时出错: {e}")
        return None


class Runner:
    def __init__(self, config_path="config.yaml"):
        """
        初始化Runner类，从配置文件读取参数
        
        Args:
            config_path: 配置文件路径，默认为"config.yaml"
        """
        # 加载配置
        self.config = load_config(config_path)
        if self.config is None:
            raise ValueError("无法加载配置文件")
        
        runner_config = self.config.get('runner', {})
        
        # 从配置文件中获取参数
        self.runner_input_path = runner_config.get('input_path')
        self.runner_model_name = runner_config.get('model_name')
        self.runner_temperature = runner_config.get('temperature', 0.7)
        self.is_local = runner_config.get('is_local', False)  # 添加is_local参数
        self.runner_parallel_num = runner_config.get('parallel_num', 1) 
        self.runner_max_interact_epoch = runner_config.get('max_interact_epoch', 20)
        self.runner_task_nums = runner_config.get('task_nums', -1)
        self.min_time = runner_config.get('min_time', 1)
        self.max_time = runner_config.get('max_time', 1)
        self.runner_save_path_dir = runner_config.get('save_path_dir', "./results")
        self.runner_filter_func = runner_config.get('filter_func', True)
        # 添加多线程配置
        self.max_workers = runner_config.get('max_workers', 4)  # 默认4个线程
        self.timeout_seconds = runner_config.get('timeout_seconds', 60) # 单个操作的超时时间
        # 验证必需参数
        if not self.runner_input_path:
            raise ValueError("配置文件中缺少必需参数: runner.input_path")
        if not self.runner_model_name:
            raise ValueError("配置文件中缺少必需参数: runner.model_name")
        
        self.modelHandler = self._init_ModelHandler()
        self.SYSTEM_PROMPT_WITHOUT_FUNC_DOC = self._init_SYSTEM_PROMPT()
        self.executerProcess = self._init_executerProcess()
        self.historyManager = self._init_historyManager()
        
        # 添加线程锁用于历史记录管理
        self.history_lock = threading.Lock()
    
    def _init_ModelHandler(self):
        """初始化模型处理器"""
        return create_handler(self.runner_model_name,self.runner_temperature)
    
    def _init_SYSTEM_PROMPT(self):
        """初始化系统提示"""
        return SINGLE_FUNCTION_SYSTEM_PROMPT_WITHOUT_FUNC_DOC
    
    def _init_executerPool(self):
        """初始化执行器池"""
        return ExecuterPool()
    
    def _init_executerProcess(self):
        """初始化执行器进程"""
        return executerProcess(min_time=self.min_time, max_time=self.max_time)
    
    def _init_historyManager(self):
        """初始化历史管理器，传入模型名称和保存路径"""
        # 创建带时间戳的文件夹路径
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        timestamped_save_path = os.path.join(self.runner_save_path_dir, timestamp)
        
        # 确保目录存在
        os.makedirs(timestamped_save_path, exist_ok=True)
        
        # 保存带时间戳的路径供后续使用
        self.timestamped_save_path = timestamped_save_path
        
        return HistoryManager(save_path=timestamped_save_path, model_name=self.runner_model_name)
    
    def run_one_task(self, query, executerPool, modelHandler, extractManager, executerProcess):
        """
        运行单个任务
        
        Args:
            query: 查询数据
            executerPool: 执行器池
            modelHandler: 模型处理器
            extractManager: 提取管理器
            executerProcess: 执行器进程
            
        Returns:
            dict: 包含历史记录的字典
        """
            
        current_input_token_count = []
        current_output_token_count = []
        current_latency = []
        current_model_response = []
        current_interaction_log = []
        inference_data = []
        
        # 增加初始化current_model_response_extract
        current_model_response_extract = []
        
        # 获取所有函数文档内容
        functions = []
        for example in query['raw_data']:
            ground_truth = example['ground_truth']
            involved_classes = example['involved_classes']
            
            for involved_class in involved_classes:
                func_doc = get_func_content(ground_truth, involved_class, func_filter=self.runner_filter_func)
                if func_doc:
                    functions.extend(func_doc)
        
        # 使用 .format() 方法格式化系统提示
        functions_json = json.dumps(functions, ensure_ascii=False)
        CURRENT_SYSTEM_PROMPT = self.SYSTEM_PROMPT_WITHOUT_FUNC_DOC.format(function_list=functions_json)
        CURRENT_QUERY_PROMPT = QUERY_PROMPT.format(tasks_list=query['question'])

        # 添加初始记录和模型输入
        current_interaction_log.append({
            "role": "system",
            "content": CURRENT_SYSTEM_PROMPT
        })
        current_interaction_log.append({
            "role": "user",
            "content": CURRENT_QUERY_PROMPT
        })
        
        inference_data.append({
            "role": "system",
            "content": CURRENT_SYSTEM_PROMPT
        })
        inference_data.append({
            "role": "user",
            "content": CURRENT_QUERY_PROMPT
        })
        
        # 获取id
        test_id = query['id']
        
        count = 0
        while True:
            
            # 根据is_local判断调用方式
            if self.is_local:
                # 本地模型调用方式，添加超时控制
                try:
                    # 使用线程池为本地推理设置超时
                    with concurrent.futures.ThreadPoolExecutor() as model_executor:
                        model_future = model_executor.submit(modelHandler.inference, inference_data)
                        result = model_future.result(timeout=self.timeout_seconds)
                    model_response = result['response']
                    input_token = result['input_tokens']
                    output_token = result['output_tokens']
                    query_latency = result['latency']
                except concurrent.futures.TimeoutError:
                    current_interaction_log.append({
                        "role": "handler_log",
                        "content": f"Model inference timeout at iteration {count}",
                        "error": f"模型推理超时，已执行 {count} 轮",
                    })
                    break
                except Exception as e:
                    current_interaction_log.append({
                        "role": "handler_log",
                        "content": f"Model inference error at iteration {count}",
                        "error": str(e),
                    })
                    break
            else:
                # 在线模型调用方式，同样添加超时控制
                try:
                    with concurrent.futures.ThreadPoolExecutor() as model_executor:
                        model_future = model_executor.submit(modelHandler.inference, inference_data)
                        result = model_future.result(timeout=self.timeout_seconds)
                    model_response = result['response']
                    input_token = result['input_tokens']
                    output_token = result['output_tokens']
                    query_latency = result['latency']
                except concurrent.futures.TimeoutError:
                    current_interaction_log.append({
                        "role": "handler_log",
                        "content": f"Model inference timeout at iteration {count}",
                        "error": f"模型推理超时，已执行 {count} 轮",
                    })
                    break
                except Exception as e:
                    current_interaction_log.append({
                        "role": "handler_log",
                        "content": f"Model inference error at iteration {count}",
                        "error": str(e),
                    })
                    break
            
            # 更新log
            current_input_token_count.append(input_token)
            current_output_token_count.append(output_token)
            current_latency.append(query_latency)
            current_model_response.append(model_response)
            current_interaction_log.append({
                "role": "assistant",
                "content": model_response
            })
            inference_data.append({
                "role": "assistant",
                "content": model_response
            })
            
            # 解析模型输出
            try:
                extract_model_response = extractManager.input_extract(model_response)
                
                if extract_model_response and extract_model_response.functions:
                    extract_model_response_func = extract_model_response.functions[0]
                    extract_model_response_v2 = {
                        "id": extract_model_response_func.id,
                        "func": extract_model_response_func.func
                    }
                    current_interaction_log.append({
                        "role": "handler_log",
                        "content": "Successfully decoded model response.",
                        "model_response_extract": extract_model_response_v2,
                    })
                    
                    # 将extract_model_response_v2添加到current_model_response_extract中
                    # 检查是否已存在相同id的条目
                    existing_entry = None
                    for entry in current_model_response_extract:
                        if extract_model_response_v2["id"] in entry:
                            existing_entry = entry
                            break
                    
                    if existing_entry:
                        # 如果已存在相同id，将func添加到对应的列表中
                        existing_entry[extract_model_response_v2["id"]].append(extract_model_response_v2["func"])
                    else:
                        # 如果不存在相同id，创建新的条目
                        new_entry = {extract_model_response_v2["id"]: [extract_model_response_v2["func"]]}
                        current_model_response_extract.append(new_entry)
                    
                    # 判断是否为空
                    if not extract_model_response.functions:
                        current_interaction_log.append({
                            "role": "handler_log",
                            "content": "Empty response from the model.",
                            "model_response_extract": extract_model_response_v2,
                        })
                        break
                else:
                    current_interaction_log.append({
                        "role": "handler_log",
                        "content": "Empty response from the model.",
                        "model_response_extract": {},
                    })
                    break
                    
            except Exception as e:
                current_interaction_log.append({
                    "role": "handler_log",
                    "content": "Error decoding the model response.",
                    "error": str(e),
                })
                break
            
            # 执行模型输入
            execute_results = executerProcess.process_ExecuteFunc(extract_model_response_func)
            
            tool_responses_wait = []
            tool_responses_finished = []
            tool_response = ''
            
            try:
                for execute_result in execute_results.responses:
                    if execute_result.status == ToolResponseStatus.FINISHED:
                        # 补充信息
                        execute_result.id = extractManager.mark2id(execute_result.id_mark)
                        execute_result.func = extractManager.mark2func(execute_result.func_mark)
                        
                        tool_response_result = None
                        with concurrent.futures.ThreadPoolExecutor() as exec_executor:
                            exec_future = exec_executor.submit(
                                executerPool.execute_func, execute_result.id, [execute_result.func]
                            )
                            try:
                                tool_response_result = exec_future.result(timeout=self.timeout_seconds)
                            except concurrent.futures.TimeoutError:
                                tool_response_result = ["Function execution timed out."]
                                current_interaction_log.append({
                                    "role": "handler_log",
                                    "content": f"Function execution timeout for {execute_result.func}",
                                    "error": f"函数执行超时: {execute_result.func}",
                                })
                        
                        tool_responses_finished.append({
                            "role": "tool",
                            "id": execute_result.id,
                            "function name": str(execute_result.func),
                            "response": str(tool_response_result[0]) if tool_response_result else ""
                        })
                        
                    elif execute_result.status == ToolResponseStatus.WAIT:
                        tool_response_content = '{"wait": "The current function is being executed."}'
                        tool_responses_wait.append({
                            "role": "tool",
                            "content": tool_response_content
                        })
                else:
                    # 如果for循环正常结束（没有break），继续处理响应
                    # 拼接格式为'{},{},{}'
                    response_parts = []
                    for tool_response_wait in tool_responses_wait:
                        response_parts.append(json.dumps(tool_response_wait, ensure_ascii=False))
                    
                    for tool_response_finished in tool_responses_finished:
                        response_parts.append(json.dumps(tool_response_finished, ensure_ascii=False))
                    
                    tool_response = ','.join(response_parts)
                    
                    # 更新log
                    current_interaction_log.append({
                        "role": "user",
                        "content": tool_response
                    })
                    inference_data.append({
                        "role": "user",
                        "content": tool_response
                    })
                    
                    count += 1
                    force_stop = False
                    if count > self.runner_max_interact_epoch:
                        force_stop = True
                    
                    if force_stop:
                        break
                    
                    # 继续下一轮循环
                    continue
                
                # 如果for循环被break中断（超时），跳出while循环
                break
                
            except Exception as e:
                current_interaction_log.append({
                    "role": "handler_log",
                    "content": "Error executing functions.",
                    "error": str(e),
                })
                break
        
        # 构造valid_examples
        # 将raw_data转换为json格式
        raw_data_list = []
        for example in query['raw_data']:  # 修改：直接遍历raw_data列表
            example_json = {
                'id': example['id'],  # 修改：使用字典访问
                'question': example['question'],  # 修改：使用字典访问
                'involved_classes': example['involved_classes'],  # 修改：使用字典访问
                'ground_truth': example['ground_truth'],  # 修改：使用字典访问
                'initial_config': example['initial_config'],  # 修改：使用字典访问
                'final_config': example['final_config']  # 修改：使用字典访问
            }
            
            # 保留原始字段不在下面六个选项的其他字段内容
            for key, value in example.items():
                if key not in ['id', 'question', 'involved_classes', 'ground_truth', 'initial_config', 'final_config']:
                    example_json[key] = value
            
            raw_data_list.append(example_json)
        valid_examples = {
            'raw_data': raw_data_list,
            'valid_data': {
                'current_model_response_extract': current_model_response_extract
            }
        }
        
        return {
            'history_simple': {
                "id": test_id,
                "result": current_model_response,
                "input_token_count": current_input_token_count,
                "output_token_count": current_output_token_count,
                "latency": current_latency,
                "interaction_log": {
                    "current_interaction_log": current_interaction_log,
                    "inference_data": inference_data
                },
            },
            'history_detail': {
                "id": test_id
            },
            'history_valid': {
                "id": test_id,
                "valid": valid_examples
            }
        }
    
    def process_single_task(self, task_index, query):
        """
        处理单个任务的线程函数
        
        Args:
            task_index: 任务索引
            query: 查询数据
            
        Returns:
            dict: 包含任务结果的字典
        """
        try:
            # 步骤1: 创建ExecuterPool
            executerPool = self._init_executerPool()
            
            # 步骤2: 遍历raw_data，创建执行器
            for example in query['raw_data']:
                # 从initial_config中提取involved_class的配置内容
                class_name = example['involved_classes'][0] if example['involved_classes'] else ""
                
                # 先判断initial_config是否为空，为空直接使用空字典
                if not example['initial_config']:
                    class_config = {}
                else:
                    class_config = example['initial_config'].get(class_name, {})
                
                executerPool.add_executer(
                    id=example['id'],
                    executer_name=class_name,
                    initial_config=class_config
                )
            
            # 步骤3: 为每个线程创建独立的模型处理器和其他组件
            modelHandler = self._init_ModelHandler()
            extractManager = ExtractManager()
            executerProcess = self._init_executerProcess()

            # 步骤4: 调用run_one_task函数
            result = self.run_one_task(query, executerPool, modelHandler, extractManager, executerProcess)
            return {
                'task_index': task_index,
                'result': result,
                'success': True,
                'error': None
            }
        except Exception as e:
            import traceback
            traceback.print_exc()
            return {
                'task_index': task_index,
                'result': None,
                'success': False,
                'error': f"任务 {task_index} 执行失败: {str(e)}"
            }
    
    def save_task_result(self, task_result):
        """
        保存单个任务的结果
        
        Args:
            task_result: 任务结果字典
        """
        if not task_result['success']:
            print(f"任务 {task_result['task_index']} 执行失败: {task_result['error']}")
            return
        
        result = task_result['result']
        
        # 使用线程锁保护历史记录操作
        with self.history_lock:
            # 添加简单历史记录
            simple_history = HistorySimple(
                id=result['history_simple']['id'],
                result=result['history_simple']['result'],
                input_token_count=result['history_simple']['input_token_count'],
                output_token_count=result['history_simple']['output_token_count'],
                latency=result['history_simple']['latency'],
                interaction_log=result['history_simple']['interaction_log']
            )
            self.historyManager.add_history(HistoryType.SIMPLE, simple_history)
            
            # 添加详细历史记录
            detail_history = HistoryDetail(id=result['history_detail']['id'])
            self.historyManager.add_history(HistoryType.DETAIL, detail_history)
            
            # 添加有效历史记录
            valid_history = HistoryValid(
                id=result['history_valid']['id'], 
                valid=result['history_valid']['valid']
            )
            self.historyManager.add_history(HistoryType.VALID, valid_history)
    
    def run(self):
        """运行主函数 - 多线程版本"""
        print(f"开始运行，使用 {self.max_workers} 个线程")
        start_time = time.time()
        
        # 直接从文件加载查询数据
        data = load_query_from_file(self.runner_input_path)
        
        # 判断runner_run_nums
        if self.runner_task_nums < 0:
            self.runner_task_nums = len(data)
        
        total_tasks = self.runner_task_nums
        
        # 创建增强的配置信息，包含运行时信息
        enhanced_config = self.config.copy()
        
        # 添加运行时信息
        run_info = {
            "timestamp": datetime.datetime.now().strftime("%Y%m%d_%H%M%S"),
            "start_time": datetime.datetime.now().isoformat(),
            "total_tasks": total_tasks,
            "actual_task_nums": self.runner_task_nums,
            "max_workers": self.max_workers,
            "save_path": self.timestamped_save_path,
            "model_name": self.runner_model_name,
            "model_result_dir": self.historyManager.safe_model_name,
            "max_interact_epoch": self.runner_max_interact_epoch,
            "parallel_num": self.runner_parallel_num,
            "is_local": self.is_local
        }
        
        enhanced_config["run_info"] = run_info
        
        # 保存增强的配置文件到时间戳文件夹
        config_save_path = os.path.join(self.timestamped_save_path, "config.json")
        try:
            with open(config_save_path, 'w', encoding='utf-8') as f:
                json.dump(enhanced_config, f, ensure_ascii=False, indent=2)
            print(f"配置文件已保存到: {config_save_path}")
        except Exception as e:
            print(f"保存配置文件时出错: {e}")
        
        print(f"总共需要处理 {total_tasks} 个任务")
        
        # 使用线程池执行任务，移除总体超时控制
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # 提交所有任务
            future_to_task = {
                executor.submit(self.process_single_task, i, query): i 
                for i, query in enumerate(data[:self.runner_task_nums])
            }
            
            completed_tasks = 0
            task_results = []
            
            try:
                for future in as_completed(future_to_task):
                    task_index = future_to_task[future]
                    try:
                        task_result = future.result()
                        task_results.append((task_index, task_result))
                        
                    except Exception as e:
                        print(f"任务 {task_index} 执行时捕获到未处理的异常: {e}")
                        failed_result = {
                            'task_index': task_index,
                            'result': None,
                            'success': False,
                            'error': f'Unhandled exception in task: {str(e)}'
                        }
                        task_results.append((task_index, failed_result))
                        import traceback
                        traceback.print_exc()
                    
                    finally:
                        completed_tasks += 1
                        print(f"已处理 {completed_tasks}/{total_tasks} 个任务 (任务 {task_index})")
                        
            except KeyboardInterrupt:
                print("\n检测到中断信号，正在取消未完成的任务...")
                for future in future_to_task:
                    if not future.done():
                        future.cancel()
                print("所有未完成的任务已取消。")
            
            # 按照任务索引顺序排序并保存结果
            print("正在保存已完成任务的结果...")
            task_results.sort(key=lambda x: x[0])
            for task_index, task_result in task_results:
                self.save_task_result(task_result)
        
        # 保存历史记录
        print("保存历史记录...")
        self.historyManager.save_history()
        
        end_time = time.time()
        total_time = end_time - start_time
        
        # 确保至少有一个任务被处理，以避免除以零的错误
        processed_task_count = len(task_results)
        if processed_task_count == 0:
            print("没有任务被处理。")
            return
            
        # 更新配置文件，添加完成时间和性能信息
        enhanced_config["run_info"]["end_time"] = datetime.datetime.now().isoformat()
        enhanced_config["run_info"]["total_time_seconds"] = total_time
        enhanced_config["run_info"]["average_time_per_task"] = total_time / processed_task_count
        enhanced_config["run_info"]["completed_tasks"] = processed_task_count
        
        # 重新保存配置文件，包含完成信息
        try:
            with open(config_save_path, 'w', encoding='utf-8') as f:
                json.dump(enhanced_config, f, ensure_ascii=False, indent=2)
            print(f"最终配置文件已更新: {config_save_path}")
        except Exception as e:
            print(f"更新配置文件时出错: {e}")
        
        print(f"所有任务完成，总耗时: {total_time:.2f} 秒")
        print(f"平均每个任务耗时: {total_time/processed_task_count:.2f} 秒")


def main():
    """Run AsyncTool with config.yaml."""
    print("AsyncTool runner started.")
    
    try:
        runner = Runner(config_path="config.yaml")
        runner.run()
        
    except Exception as e:
        print(f"AsyncTool runner failed: {e}")
        import traceback
        traceback.print_exc()
        raise
    
    print("AsyncTool runner finished.")


if __name__ == "__main__":
    main()
