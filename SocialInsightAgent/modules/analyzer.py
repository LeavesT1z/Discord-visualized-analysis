import random

class SentimentAnalyzer:
    def enrich_data(self, df):
        # 這裡模擬呼叫 LLM 或 NLP 模型進行情緒標註
        # 0: 負面, 1: 中性, 2: 正面
        df['sentiment'] = [random.choice([0, 1, 2]) for _ in range(len(df))]
        df['sentiment_label'] = df['sentiment'].map({0: 'Negative', 1: 'Neutral', 2: 'Positive'})
        return df
