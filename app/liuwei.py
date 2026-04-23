import numpy as np
from tensorflow.keras.models import load_model

class ModelLiuWei:
    def __init__(self, model_path: str):
        # 加载 HDF5 格式的 Keras 模型
        self.model = load_model(model_path)
    
    def liuwei(self, features: list) -> dict:
        """返回固定的姓名和性别（模型加载但未使用预测结果）"""
        # 可忽略 features，直接返回固定响应
        return {
            "name": "liuwei",
            "gender": "男"
        }

# 全局单例，模型路径指向 .hdf5 文件
predictor = ModelLiuWei("app/model.hdf5")