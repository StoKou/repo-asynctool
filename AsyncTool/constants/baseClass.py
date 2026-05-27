from dataclasses import dataclass, field
from typing import List, Dict, Any
from enum import Enum


@dataclass
class DataExample:
    """数据示例格式的数据类"""
    id: str
    question: List[Dict[str, str]] = field(default_factory=list)
    involved_classes: List[str] = field(default_factory=list)
    ground_truth: List[str] = field(default_factory=list)
    initial_config: Dict[str, Any] = field(default_factory=dict)
    final_config:Dict[str, Any] = field(default_factory=dict)

@dataclass
class DataExamples:
    """数据示例列表格式的数据类"""
    examples: List[DataExample] = field(default_factory=list)

@dataclass
class ExecuteFunc:
    """执行函数格式的数据类"""
    id: str
    id_mark: str
    func: str
    func_mark: str



class ToolResponseStatus(Enum):
    """响应状态枚举"""
    WAIT = 0
    FINISHED = 1

@dataclass
class ToolResponse:
    """工具响应格式的数据类"""
    id: str
    id_mark: str
    func: str
    func_mark: str
    status: ToolResponseStatus
    response: str

@dataclass
class ExecuteFuncs:
    """执行函数列表格式的数据类"""
    functions: List[ExecuteFunc] = field(default_factory=list)

@dataclass
class ToolResponses:
    """工具响应列表格式的数据类"""
    responses: List[ToolResponse] = field(default_factory=list)
