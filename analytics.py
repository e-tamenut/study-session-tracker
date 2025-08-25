import datetime
from collections import defaultdict

class Analytics:
    def __init__(self, sessions):
        self.sessions = sessions

    def get_todays_sessions(self):
        """Get all completed sessions from today"""
        today = datetime.date.today()
        return [session for session in self.sessions
                if (session.start_time.date() == today and
                    session.end_time is not None)]
    
    def toal_hours_today(self):
        """Calculate total study time for today as flaot hours"""
        total = datetime.timedelta()
        for session in self.get_todays_sessions():
            total += session.calculate_duration()
        return total.total_seconds() / 3600
    
    def hours_by_subject_today(self):
        """Return dict of subject: hours for today"""
        subjects = defaultdict(datetime.timedelta)
        for session in self.get_todays_sessions():
            subjects[session.subject] += session.calculate_duration()

        return {subject: duration.total_seconds() / 3600
                for subject, duration in subjects.items()}
    
    def get_last_n_days(self, days=7):
        """Get sessions from last N days"""
        cutoff_date = datetime.date.today() - datetime.timedelta(days=days-1)
        return [session for session in self.sessions
                if (session.start_time.date() >= cutoff_date and
                    session.end_time is not None)]
    
    def weekly_hours_by_subject(self):
        """Get subject breakdown for past 7 days"""
        subjects = defaultdict(datetime.timedelta)
        for session in self.get_last_n_days(7):
            subjects[session.subject] += session.calculate_duration()

        return {subject: duration.total_seconds() / 3600
                for subject, duration in subjects.items()}
    
