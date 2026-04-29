import pandas as pd
from modules.cleaner import ChatCleaner
from modules.analyzer import SentimentAnalyzer
from modules.visualizer import DashboardGenerator
import os

def main():
    print("--- 啟動社交數據挖掘 Agent ---")
    input_file = "data/sample_chat.csv"
    output_dir = "output"
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 1. 數據清洗
    cleaner = ChatCleaner(input_file)
    df = cleaner.process()
    print(f"數據清洗完成，共處理 {len(df)} 條訊息。")

    # 2. 情緒與話題分析
    analyzer = SentimentAnalyzer()
    df = analyzer.enrich_data(df)
    print("AI 語義分析完成。")

    # 3. 自動化可視化
    viz = DashboardGenerator(df, output_dir)
    viz.generate_report()
    print(f"報告已生成至: {output_dir}/dashboard.png")

if __name__ == "__main__":
    main()
