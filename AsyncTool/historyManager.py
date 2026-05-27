import json
import os
import re
from datetime import datetime
from typing import Union
from constants.historyClass import (
    HistoryType, 
    HistorySimple, 
    HistoryDetail, 
    HistoryValid,
    HistorySimpleCollection,
    HistoryDetailCollection,
    HistoryValidCollection
)

class HistoryManager:
    def __init__(self, save_path: str = "./results", model_name: str = "unknown"):
        """
        初始化HistoryManager，创建三种类型的历史记录集合和保存路径
        
        Args:
            save_path: 保存文件的基础路径，默认为当前目录下的results文件夹
            model_name: 模型名称，用于创建子目录
        """
        self.simple_collection = HistorySimpleCollection(items=[])
        self.detail_collection = HistoryDetailCollection(items=[])
        self.valid_collection = HistoryValidCollection(items=[])
        self.base_save_path = save_path
        self.model_name = model_name
        self.safe_model_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", model_name).strip("_") or "unknown"
        
        # 确保基础保存路径存在
        os.makedirs(save_path, exist_ok=True)
        print(f"基础保存路径已初始化: {save_path}")
        
        # 创建模型目录
        self.save_path = os.path.join(save_path, self.safe_model_name)
        print(f"实际保存路径设置为: {self.save_path}")
    
    def add_history(self, history_type: HistoryType, data: Union[HistorySimple, HistoryDetail, HistoryValid]):
        """
        根据历史记录类型添加数据到相应的集合中
        
        Args:
            history_type: 历史记录类型（HistoryType.SIMPLE, DETAIL, 或 VALID）
            data: 对应类型的历史记录数据
        """
        if history_type == HistoryType.SIMPLE:
            if isinstance(data, HistorySimple):
                self.simple_collection.items.append(data)
                # print(f"已添加简单历史记录: ID={data.id}")
            else:
                raise TypeError("当历史记录类型为SIMPLE时，数据必须是HistorySimple类型")
        
        elif history_type == HistoryType.DETAIL:
            if isinstance(data, HistoryDetail):
                self.detail_collection.items.append(data)
                # print(f"已添加详细历史记录: ID={data.id}")
            else:
                raise TypeError("当历史记录类型为DETAIL时，数据必须是HistoryDetail类型")
        
        elif history_type == HistoryType.VALID:
            if isinstance(data, HistoryValid):
                self.valid_collection.items.append(data)
                # print(f"已添加有效历史记录: ID={data.id}")
            else:
                raise TypeError("当历史记录类型为VALID时，数据必须是HistoryValid类型")
        
        else:
            raise ValueError(f"不支持的历史记录类型: {history_type}")
    
    def save_history(self):
        """
        根据保存路径分别保存三种类型的历史记录
        保存为result_simple.json, result_detail.json, result_valid.json
        
        Returns:
            dict: 包含保存结果的字典，键为文件类型，值为保存路径或错误信息
        """
        # 确保保存目录存在
        os.makedirs(self.save_path, exist_ok=True)
        
        save_results = {}
        
        print(f"正在保存到目录: {self.save_path}")
        print(f"模型名称: {self.model_name}")
        print(f"模型目录名称: {self.safe_model_name}")
        
        # 保存简单历史记录
        try:
            simple_file_path = os.path.join(self.save_path, "result_simple.json")
            simple_data = {
                "type": "simple",
                "count": len(self.simple_collection.items),
                "items": []
            }
            
            for item in self.simple_collection.items:
                simple_data["items"].append({
                    "id": item.id,
                    "result": item.result,
                    "input_token_count": item.input_token_count,
                    "output_token_count": item.output_token_count,
                    "latency": item.latency,
                    "interaction_log": item.interaction_log
                })
            
            with open(simple_file_path, 'w', encoding='utf-8') as f:
                json.dump(simple_data, f, ensure_ascii=False, indent=2)
            
            save_results["simple"] = simple_file_path
            print(f"简单历史记录已保存到: {simple_file_path}")
            
        except Exception as e:
            save_results["simple"] = f"保存失败: {str(e)}"
            print(f"保存简单历史记录时出错: {e}")
        
        # 保存详细历史记录
        try:
            detail_file_path = os.path.join(self.save_path, "result_detail.json")
            detail_data = {
                "type": "detail",
                "count": len(self.detail_collection.items),
                "items": []
            }
            
            for item in self.detail_collection.items:
                detail_data["items"].append({
                    "id": item.id
                })
            
            with open(detail_file_path, 'w', encoding='utf-8') as f:
                json.dump(detail_data, f, ensure_ascii=False, indent=2)
            
            save_results["detail"] = detail_file_path
            print(f"详细历史记录已保存到: {detail_file_path}")
            
        except Exception as e:
            save_results["detail"] = f"保存失败: {str(e)}"
            print(f"保存详细历史记录时出错: {e}")
        
        # 保存有效历史记录
        try:
            valid_file_path = os.path.join(self.save_path, "result_valid.json")
            valid_data = {
                "type": "valid",
                "count": len(self.valid_collection.items),
                "items": []
            }
            
            for item in self.valid_collection.items:
                valid_data["items"].append({
                    "id": item.id,
                    "valid": item.valid
                })
            
            with open(valid_file_path, 'w', encoding='utf-8') as f:
                json.dump(valid_data, f, ensure_ascii=False, indent=2)
            
            save_results["valid"] = valid_file_path
            print(f"有效历史记录已保存到: {valid_file_path}")
            
        except Exception as e:
            save_results["valid"] = f"保存失败: {str(e)}"
            print(f"保存有效历史记录时出错: {e}")
        
        return save_results
    
    def get_collection_summary(self):
        """
        获取所有集合的摘要信息
        
        Returns:
            dict: 包含各类型历史记录数量的字典
        """
        return {
            "simple_count": len(self.simple_collection.items),
            "detail_count": len(self.detail_collection.items),
            "valid_count": len(self.valid_collection.items)
        }
    
    def print_summary(self):
        """打印当前所有历史记录集合的摘要信息"""
        summary = self.get_collection_summary()
        print(f"\n=== HistoryManager 摘要 ===")
        print(f"模型名称: {self.model_name}")
        print(f"基础保存路径: {self.base_save_path}")
        print(f"实际保存路径: {self.save_path}")
        print(f"简单历史记录数量: {summary['simple_count']}")
        print(f"详细历史记录数量: {summary['detail_count']}")
        print(f"有效历史记录数量: {summary['valid_count']}")
        print(f"总计: {sum(summary.values())} 条历史记录")
