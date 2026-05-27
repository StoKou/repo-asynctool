import os
from dataclasses import dataclass
from typing import Optional
from handler.api.openrouter import OpenRouterHandler
from handler.api.ds import DeepSeekHandler
from handler.local.qwen import QwenLocalHandler
from dotenv import load_dotenv

load_dotenv()

@dataclass
class ModelConfig:
    """Model configuration used by the benchmark runner."""
    model_name: str
    model_handler: type
    base_url: str
    api_key: Optional[str] = None
    temperature: float = 0.7


# Closed-source model API example.
MODEL_CONFIG_MAPPING_OFFICIAL = {
    "Deepseek-V3.1": ModelConfig(
        model_name="deepseek-chat",
        model_handler=DeepSeekHandler,
        base_url="https://api.deepseek.com",
        temperature=0.0,
        api_key=os.getenv("DEEPSEEK_API_KEY")
    ),
}


# OpenRouter API example.
OPENROUTER_MODEL_CONFIG_MAPPING = {
    "deepseek/deepseek-chat-v3.1:free": ModelConfig(
        model_name="deepseek/deepseek-chat-v3.1:free",
        model_handler=OpenRouterHandler,
        base_url="https://openrouter.ai/api/v1",
        temperature=0.0,
        api_key=os.getenv("OPENROUTER_API_KEY")
    ),
}


# Local vLLM OpenAI-compatible endpoint example.
LOCAL_MODEL_CONFIG_MAPPING = {
    "Qwen/Qwen2.5-7B-Instruct": ModelConfig(
        model_name="Qwen/Qwen2.5-7B-Instruct",
        model_handler=QwenLocalHandler, 
        base_url=os.getenv("VLLM_BASE_URL", "http://localhost:8000/v1"),
        temperature=0.0,
        api_key="EMPTY"
    ),
}
