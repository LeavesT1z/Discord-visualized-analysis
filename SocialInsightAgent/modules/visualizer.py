import matplotlib.pyplot as plt
import seaborn as sns
import os

class DashboardGenerator:
    def __init__(self, df, output_path):
        self.df = df
        self.output_path = output_path

    def generate_report(self):
        plt.figure(figsize=(10, 6))
        sns.countplot(data=self.df, x='sentiment_label', palette='viridis')
        plt.title('Social Data Sentiment Distribution')
        plt.xlabel('Sentiment')
        plt.ylabel('Message Count')
        
        report_file = os.path.join(self.output_path, "dashboard.png")
        plt.savefig(report_file)
        plt.close()
