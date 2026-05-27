import os
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Optional
import traceback

import requests
from openai import OpenAI
from tqdm import tqdm

from handler.base_handler import BaseHandler


class OSSHandler(BaseHandler):
    def __init__(self, model_name, temperature=0.7, base_url=None, api_key=None, dtype="bfloat16") -> None:
        super().__init__(model_name, temperature, base_url, api_key)
        self.model_name_huggingface = model_name
        self.dtype = dtype
        self.temperature = temperature
        # vllm配置
        self.vllm_host = os.getenv("VLLM_ENDPOINT", "localhost")
        self.vllm_port = os.getenv("VLLM_PORT", "8000")
        
        if base_url is None:
            self.base_url = f"http://{self.vllm_host}:{self.vllm_port}/v1"
        else:
            self.base_url = base_url
            
        self.client = OpenAI(base_url=self.base_url, api_key=api_key or "EMPTY")

    def inference(self, messages: list[dict]) -> dict:
        """
        简化的推理方法，适配父类接口
        """
        # 格式化消息
        formatted_prompt = self._format_prompt(messages, [])
        
        # 调用API
        api_response, query_latency = self._query_prompting({"formatted_prompt": formatted_prompt})
        
        # 解析响应
        model_response_data = self._parse_query_response_prompting(api_response)
        
        return {
            "response": model_response_data["model_responses"],
            "input_tokens": model_response_data["input_token"],
            "output_tokens": model_response_data["output_token"],
            "latency": query_latency,
        }

    def _query(self, messages: list[dict]):
        """实现父类的_query方法"""
        formatted_prompt = self._format_prompt(messages, [])
        return self._query_prompting({"formatted_prompt": formatted_prompt})

    def _parse_query_response(self, api_response) -> dict:
        """实现父类的_parse_query_response方法"""
        return self._parse_query_response_prompting(api_response)

    def batch_inference(self, test_entries: list[dict], max_workers: int = 10) -> list[dict]:
        """
        简化的批量推理方法，直接使用多线程
        """
        results = []
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            with tqdm(total=len(test_entries), desc=f"批量推理 {self.model_name}") as pbar:
                futures = []
                
                # 提交所有任务
                for test_case in test_entries:
                    future = executor.submit(self._multi_threaded_inference, test_case)
                    futures.append(future)

                # 收集结果
                for future in futures:
                    result = future.result()
                    results.append(result)
                    pbar.update()

        return results

    def _multi_threaded_inference(self, test_case):
        """多线程推理包装器"""
        try:
            messages = test_case.get("messages", [])
            api_response, query_latency = self._query(messages)
            model_response_data = self._parse_query_response(api_response)
            
            return {
                "id": test_case.get("id", "unknown"),
                "result": model_response_data["model_responses"],
                "input_tokens": model_response_data["input_token"],
                "output_tokens": model_response_data["output_token"],
                "latency": query_latency,
            }
        except Exception as e:
            print(f"推理过程中发生错误: {str(e)}")
            traceback.print_exc()
            return {
                "id": test_case.get("id", "unknown"),
                "result": f"推理过程中发生错误: {str(e)}",
                "error": str(e),
            }

    def _format_prompt(self, messages, function):
        """
        格式化提示词，子类需要实现
        """
        raise NotImplementedError("OSS模型应实现自己的提示词格式化")

    def _query_prompting(self, inference_data: dict):
        """
        调用API进行推理
        """
        formatted_prompt = inference_data["formatted_prompt"]
        
        start_time = time.time()
        api_response = self.client.completions.create(
            model=self.model_name_huggingface,
            temperature=self.temperature,
            prompt=formatted_prompt,
            max_tokens=4096,
            timeout=72000,
        )
        end_time = time.time()

        return api_response, end_time - start_time

    def _parse_query_response_prompting(self, api_response) -> dict:
        """
        解析API响应，子类可以重写
        """
        return {
            "model_responses": api_response.choices[0].text,
            "input_token": api_response.usage.prompt_tokens,
            "output_token": api_response.usage.completion_tokens,
        } 