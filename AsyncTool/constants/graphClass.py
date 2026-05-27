from dataclasses import dataclass, field
from typing import List, Optional, Dict


# 返回图节点格式的数据类
@dataclass
class ReturnGraphNode:
    """返回图节点格式的数据类"""
    id_mark: str
    func_mark: str

@dataclass
class ReturnGraphList:
    """返回图列表格式的数据类"""
    nodes: List[ReturnGraphNode] = field(default_factory=list)

# 图函数节点格式的数据类
@dataclass
class GraphFuncNode:
    """图函数节点格式的数据类"""
    func_mark: str
    time: int
    over_status: bool

# 图任务节点格式的数据类
@dataclass
class GraphTaskNode:
    """图任务节点格式的数据类"""
    id_mark: str
    nodes: List[GraphFuncNode] = field(default_factory=list)
    
    def add_graph_func_node(self, func_mark: str, time: int, over_status: bool):
        """添加GraphFuncNode功能"""
        node = GraphFuncNode(func_mark=func_mark, time=time, over_status=over_status)
        self.nodes.append(node)
    
    def modify_func_time(self, func_mark: str, new_time: int):
        """修改GraphFuncNode的time功能"""
        for node in self.nodes:
            if node.func_mark == func_mark:
                node.time = new_time
                break
    
    def modify_func_over_status(self, func_mark: str, new_status: bool):
        """修改GraphFuncNode的over_status功能"""
        for node in self.nodes:
            if node.func_mark == func_mark:
                node.over_status = new_status
                break
    
    def check_task_status(self) -> bool:
        """按顺序遍历GraphNode节点，over_status全部为True返回True，否则返回False"""
        for node in self.nodes:
            if not node.over_status:
                return False
        return True
    
    def get_func_time(self, func_mark: str) -> Optional[int]:
        """检索找到然后返回时间"""
        for node in self.nodes:
            if node.func_mark == func_mark:
                return node.time
        return None
    
    def get_func_over_status(self, func_mark: str) -> Optional[bool]:
        """检索找到返回状态"""
        for node in self.nodes:
            if node.func_mark == func_mark:
                return node.over_status
        return None

# 图收集器格式的数据类
@dataclass
class GraphCollector:
    """图收集器格式的数据类"""
    tasks: List[GraphTaskNode] = field(default_factory=list)
    min_time: int = 1
    max_time: int = 2
    
    def _random_time(self, min_time: int, max_time: int) -> int:
        """私有函数，随机返回一个time"""
        import random
        return random.randint(min_time, max_time)
    
    def add_graph_task_or_func(self, id_mark: str, func_mark: str):
        """添加GraphTaskOrFunc功能"""
        # 查找是否存在对应的GraphTaskNode
        task_node = None
        for task in self.tasks:
            if task.id_mark == id_mark:
                task_node = task
                break
        
        # 如果id_mark不存在，创建新的GraphTaskNode
        if task_node is None:
            task_node = GraphTaskNode(id_mark=id_mark)
            self.tasks.append(task_node)
        
        # 检查func_mark是否已存在
        func_exists = any(node.func_mark == func_mark for node in task_node.nodes)
        
        # 如果func_mark不存在，添加新的GraphFuncNode
        if not func_exists:
            random_time = self._random_time(self.min_time, self.max_time)
            task_node.add_graph_func_node(func_mark=func_mark, time=random_time, over_status=False)
    
    def modify_graph_task_time(self, id_mark: str, func_mark: str, new_time: int):
        """修改GraphTaskTime"""
        for task in self.tasks:
            if task.id_mark == id_mark:
                task.modify_func_time(func_mark, new_time)
                break
    
    def modify_graph_task_over_status(self, id_mark: str, func_mark: str, new_status: bool):
        """修改GraphTaskOverStatus"""
        for task in self.tasks:
            if task.id_mark == id_mark:
                task.modify_func_over_status(func_mark, new_status)
                break
    
    def update_one_task(self, id_mark: str) -> Optional[ReturnGraphNode]:
        """更新一个任务"""
        for task in self.tasks:
            if task.id_mark == id_mark:
                for node in task.nodes:
                    if node.over_status:  # 已完成的函数跳过
                        continue
                    else:  # 未完成的函数
                        node.time -= 1
                        if node.time == 0:
                            node.over_status = True  # 时间到0时设为True表示完成
                            return ReturnGraphNode(id_mark=id_mark, func_mark=node.func_mark)
                break
        return None
    
    def update_tasks(self) -> Optional[ReturnGraphList]:
        """更新所有任务"""
        result_list = ReturnGraphList()
        
        for task in self.tasks:
            result = self.update_one_task(task.id_mark)
            if result:
                result_list.nodes.append(result)
        
        return result_list if result_list.nodes else None
    
    def check_one_task(self, id_mark: str) -> bool:
        """检查一个任务是否完成"""
        for task in self.tasks:
            if task.id_mark == id_mark:
                return task.check_task_status()
        return False
    
    def check_tasks(self) -> bool:
        """检查所有任务是否完成"""
        for task in self.tasks:
            if not task.check_task_status():
                return False
        return True
    
    def get_one_task_time(self, id_mark: str) -> Dict[str, int]:
        """获取一个任务的时间信息"""
        result = {}
        for task in self.tasks:
            if task.id_mark == id_mark:
                for node in task.nodes:
                    result[node.func_mark] = node.time
                break
        return result
    
    def get_one_task_over_status(self, id_mark: str) -> Dict[str, bool]:
        """获取一个任务的over_status信息"""
        result = {}
        for task in self.tasks:
            if task.id_mark == id_mark:
                for node in task.nodes:
                    result[node.func_mark] = node.over_status
                break
        return result
    
    def get_tasks_time(self) -> Dict[str, Dict[str, int]]:
        """获取所有任务的时间信息"""
        result = {}
        for task in self.tasks:
            result[task.id_mark] = self.get_one_task_time(task.id_mark)
        return result
    
    def get_tasks_over_status(self) -> Dict[str, Dict[str, bool]]:
        """获取所有任务的over_status信息"""
        result = {}
        for task in self.tasks:
            result[task.id_mark] = self.get_one_task_over_status(task.id_mark)
        return result
    
    def get_func_time(self, func_mark: str) -> Optional[int]:
        """根据func_mark查找所有任务的所有函数，返回对应的时间"""
        for task in self.tasks:
            for node in task.nodes:
                if node.func_mark == func_mark:
                    return node.time
        return None

