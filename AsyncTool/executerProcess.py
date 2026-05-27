from dataclasses import dataclass, field
from typing import Optional, List
from constants.baseClass import ExecuteFunc, ToolResponse, ToolResponses, ToolResponseStatus
from constants.graphClass import GraphCollector, ReturnGraphList, ReturnGraphNode


class executerProcess:
    def __init__(self, min_time: int = 1, max_time: int = 2):
        """初始化executerProcess"""
        self.min_time = min_time
        self.max_time = max_time
        self.graph_collector = GraphCollector(min_time=min_time, max_time=max_time)
    
    def process_ExecuteFunc(self, execute_func: ExecuteFunc) -> ToolResponses:
        """处理ExecuteFunc，返回ToolResponses"""
        try:
            tool_responses = ToolResponses(responses=[])
            
            # 先调用update_tasks
            update_results = self.graph_collector.update_tasks()
            
            if update_results and update_results.nodes:
                # 把返回结果填充到ToolResponse
                for node in update_results.nodes:
                    finished_response = ToolResponse(
                        id="",  # 从update_tasks返回的节点没有id信息
                        id_mark=node.id_mark,
                        func="",  # 从update_tasks返回的节点没有func信息
                        func_mark=node.func_mark,
                        status=ToolResponseStatus.FINISHED,
                        response=""
                    )
                    tool_responses.responses.append(finished_response)
            
            # 再调用add_graph_task_or_func
            self.graph_collector.add_graph_task_or_func(execute_func.id_mark, execute_func.func_mark)
            
            # 调用get_func_time查看时间
            func_time = self.graph_collector.get_func_time(execute_func.func_mark)
            
            if func_time is not None:
                # 创建ToolResponse
                if func_time == 0:
                    # 时间为0，状态为FINISHED
                    tool_response = ToolResponse(
                        id=execute_func.id,
                        id_mark=execute_func.id_mark,
                        func=execute_func.func,
                        func_mark=execute_func.func_mark,
                        status=ToolResponseStatus.FINISHED,
                        response=""
                    )
                else:
                    # 时间>0，状态为WAIT
                    tool_response = ToolResponse(
                        id=execute_func.id,
                        id_mark=execute_func.id_mark,
                        func=execute_func.func,
                        func_mark=execute_func.func_mark,
                        status=ToolResponseStatus.WAIT,
                        response=""
                    )
                
                tool_responses.responses.append(tool_response)
            
            return tool_responses
            
        except Exception as e:
            print(f"Error in process_ExecuteFunc: {e}")
            # 返回空的ToolResponses
            return ToolResponses(responses=[])


