import os
import time
from openai import OpenAI, RateLimitError
from handler.base_handler import BaseHandler

def retry_with_backoff(error_type, max_retries=3, base_delay=1):
    """简单的重试装饰器"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except error_type as e:
                    if attempt == max_retries - 1:
                        raise e
                    time.sleep(base_delay * (2 ** attempt))
            return func(*args, **kwargs)
        return wrapper
    return decorator

class OpenRouterHandler(BaseHandler):
    def __init__(self, model_name, temperature=0.7, base_url="https://openrouter.ai/api/v1", api_key=None) -> None:
        super().__init__(model_name, temperature, base_url, api_key)
        # 优先使用传入的api_key，其次使用环境变量
        api_key_to_use = self.api_key or os.getenv("OPENROUTER_API_KEY")
        if not api_key_to_use:
            raise ValueError("OpenRouter API密钥未设置。请设置环境变量 OPENROUTER_API_KEY 或在配置中提供 api_key")
        
        self.client = OpenAI(
            api_key=api_key_to_use,
            base_url=self.base_url
        )

    @retry_with_backoff(error_type=RateLimitError)
    def _query(self, messages: list[dict]):
        """调用OpenRouter API"""
        start_time = time.time()
        
        # OpenRouter 支持大多数模型的 temperature 参数
        api_response = self.client.chat.completions.create(
            messages=messages,
            model=self.model_name,
            temperature=self.temperature,
        )
        
        end_time = time.time()
        return api_response, end_time - start_time

    def _parse_query_response(self, api_response) -> dict:
        """解析OpenRouter API响应"""
        return {
            "model_responses": api_response.choices[0].message.content,
            "input_token": api_response.usage.prompt_tokens,
            "output_token": api_response.usage.completion_tokens,
        }
