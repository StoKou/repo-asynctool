import json
import time
from copy import deepcopy


class BaseHandler:
    def __init__(self, model_name, temperature=0.7, base_url=None, api_key=None) -> None:
        self.model_name = model_name
        self.temperature = temperature
        self.base_url = base_url
        self.api_key = api_key

    def inference(self, messages: list[dict]) -> dict:
        """
        简化的推理方法，只处理基本的聊天对话
        
        Args:
            messages: 消息列表，格式如 [{"role": "user", "content": "Hello"}]
            
        Returns:
            dict: 包含模型响应和元数据的字典
        """
        api_response, query_latency = self._query(messages)
        model_response_data = self._parse_query_response(api_response)
        
        return {
            "response": model_response_data["model_responses"],
            "input_tokens": model_response_data["input_token"],
            "output_tokens": model_response_data["output_token"],
            "latency": query_latency,
        }

    def _query(self, messages: list[dict]):
        """
        调用模型API获取响应
        子类需要实现此方法
        """
        raise NotImplementedError

    def _parse_query_response(self, api_response) -> dict:
        """
        解析API响应
        子类需要实现此方法
        """
        raise NotImplementedError

