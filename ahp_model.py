# ahp_model.py 层次分析法 数学建模通用模板
import numpy as np

def ahp_weight(matrix):
    # 求特征值、特征向量
    eig_val, eig_vec = np.linalg.eig(matrix)
    max_eig = np.max(eig_val.real)
    pos = np.where(eig_val.real == max_eig)[0][0]
    
    # 归一化权重
    weight = eig_vec[:, pos].real
    weight = weight / np.sum(weight)
    return np.round(weight, 4)

if __name__ == "__main__":
    # 示例：3个指标两两比较矩阵，可自行修改
    judge_matrix = np.array([
        [1,   2,   3],
        [1/2, 1,   2],
        [1/3, 1/2, 1]
    ])
    w = ahp_weight(judge_matrix)
    print("各指标权重：", w)
