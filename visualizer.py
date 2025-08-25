import matplotlib.pyplot as plt
import datetime

class StudyVisualizer:
    def __init__(self, analytics):
        self.analytics = analytics

    def plot_today_by_subject(self):
        """Create pie chart of today's study time by subject"""
        subjects_data = self.analytics.hours_by_subject_today()

        if not subjects_data:
            print("No data to visualize for today")
            return
        
        subjects = list(subjects_data.keys())
        hours = list(subjects_data.values())

        plt.figure(figsize=(8, 6))
        plt.pie(hours, labels=subjects, autopct='%1.1f%%', startangle=90)
        plt.title("Today's Study Time by Subject")
        plt.axis('equal')
        plt.tight_layout()
        plt.savefig('todays_study_breakdown.png')
        plt.show()
        print("Chart saved as 'todays_study_breakdown.png'")

    def plot_weekly_comparison(self):
        """Create bar chart comparing subjects over past week"""
        weekly_data = self.analytics.weekly_hours_by_subject()

        if not weekly_data:
            print("No weekly data to visualize")
            return
        
        subjects = list(weekly_data.keys())
        hours = list(weekly_data.values())
        
        plt.figure(figsize=(10, 6))
        bars = plt.bar(subjects, hours, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
        plt.title('Weekly Study Hours by Subject')
        plt.xlabel('Subject')
        plt.ylabel('Hours')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                    f'{height:.1f}h', ha='center', va='bottom')
        
        plt.tight_layout()
        plt.savefig('weekly_study_comparison.png')
        plt.show()
        print("Chart saved as 'weekly_study_comparison.png'")