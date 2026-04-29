import pandas as pd
import re

class ChatCleaner:
    def __init__(self, file_path):
        self.file_path = file_path

    def process(self):
        # 模擬讀取 CSV 數據
        df = pd.read_csv(self.file_path)
        # 簡單的正則清洗：去除內容中的表情符號
        df['content'] = df['content'].apply(lambda x: re.sub(r'\[.*?\]', '', str(x)))
        return df
