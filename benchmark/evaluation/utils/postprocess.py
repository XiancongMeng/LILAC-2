import os
import re
import pandas as pd
import numpy as np

def _safe_filename(name: str) -> str:
    """
    将模型名/tech等转换为安全文件名：
    - 替换 / \ : * ? " < > | 空白 为 -
    - 去除首尾空格
    """
    name = name.strip()
    name = re.sub(r'[\/\\:\*\?"<>\|\s]+', '-', name)
    # 防止出现重复的连字符
    name = re.sub(r'-{2,}', '-', name)
    return name

def post_average(metric_file, tech, complex, frequent):
    # 读入并去重
    df = pd.read_csv(metric_file, index_col=False)
    df = df.drop_duplicates(['Dataset'])

    # 计算数值列均值并追加 "Average" 行
    mean_row = df.select_dtypes(include=[np.number]).mean().round(3)
    new_row = (
        pd.DataFrame([['Average']], columns=['Dataset'])
        .join(pd.DataFrame([mean_row.values], columns=mean_row.index))
    )
    df = pd.concat([df, new_row], ignore_index=True)

    # 目标目录：基础 result/，按需叠加 complex / frequent 子目录
    base_dir = os.path.join("..", "..", "result")
    if complex != 0:
        base_dir = os.path.join(base_dir, "complex")
    if frequent != 0:
        base_dir = os.path.join(base_dir, "frequent")

    # 确保目录存在
    os.makedirs(base_dir, exist_ok=True)

    # 文件名安全化
    safe_tech = _safe_filename(tech)
    output_path = os.path.join(base_dir, f"{safe_tech}.csv")

    # 写出（横版）
    df.to_csv(output_path, index=False)

    # 再转置为纵版覆盖写出（保留与原实现一致的行为）
    transposed_df = pd.read_csv(output_path).transpose()
    transposed_df.to_csv(output_path)
