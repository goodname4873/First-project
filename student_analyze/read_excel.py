import pandas as pd

def read_excel_file(file_path):
    """读取Excel文件并显示内容"""
    try:
        # 读取Excel文件
        df = pd.read_excel(file_path)
        
        print("文件读取成功！")
        print(f"数据形状: {df.shape}")
        print("\n数据预览:")
        print(df.head())
        
        print("\n列名:")
        print(df.columns.tolist())
        
        print("\n数据类型:")
        print(df.dtypes)
        
        print("\n基本统计信息:")
        print(df.describe())
        
        return df
        
    except FileNotFoundError:
        print(f"错误: 找不到文件 {file_path}")
    except Exception as e:
        print(f"读取文件时出错: {e}")
        
if __name__ == "__main__":
    # 读取demo.xlsx文件
    file_path = "demo.xlsx"
    df = read_excel_file(file_path)
    
    if df is not None:
        print("\n列名详细:")
        for i, col in enumerate(df.columns):
            print(f"{i}: {col}")
        
        print(f"\n第一行数据详细:")
        for col in df.columns:
            print(f"{col}: {df.iloc[0][col]}")
        
        print(f"\n前5行重要字段:")
        important_cols = ['序列号', '学号', '姓名', '登录时间', '毕业时间', '成绩']
        for col in important_cols:
            if col in df.columns:
                print(f"\n{col}:")
                print(df[col].head())