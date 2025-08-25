import datetime
import uuid

class StudySession:
    def __init__(self, subject, start_time, notes, end_time=None):
        self.id = str(uuid.uuid4()) # Generate unique ID
        self.subject = subject
        self.start_time = start_time
        self.end_time = end_time
        self.notes = notes
        self.created_at = datetime.datetime.now()
        self.updated_at = datetime.datetime.now()

    def end_session(self, end_time, notes):
        self.end_time = end_time # Store when session ended
        if notes:   # Update notes if provided   
            self.notes = notes 
        self.updated_at = datetime.datetime.now() # Track when modified 

    def calculate_duration(self):
        if self.end_time is None: 
            return None # Session still active, no duration yet
        return self.end_time - self.start_time
    
    def duration_minutes(self):
        """Get duration in minutes for JSON storage"""
        duration = self.calculate_duration()
        if duration is None:
            return None
        return duration.total_seconds() / 60

    def to_dict(self):
        return {
            "id": self.id,
            "subject": self.subject,
            "start_time": self.start_time.isoformat(),
            "end_time": self.end_time.isoformat() if self.end_time else None,
            "duration_minutes": self.duration_minutes(),
            "notes": self.notes,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }
    
    def validate(self):
        """Validate session data according to schema rules"""
        errors = []

        # Subject validation
        if not self.subject or len(self.subject.strip()) == 0:
            errors.append("Subject is required")
        elif len(self.subject) > 50:
            errors.append("Subject must be 50 characters or less")

        # Notes validation
        if len(self.notes) > 500:
            errors.append("Notes must be 500 characters or less")

        # Time validation
        if self.end_time and self.end_time <= self.start_time:
            errors.append("End time mst be after start time")

        return errors

    @classmethod
    def from_dict(cls, data):
        # Create session with basic data
        session = cls(
            subject=data["subject"],
            start_time=datetime.datetime.fromisoformat(data["start_time"]),
            notes=data["notes"],
            end_time=datetime.datetime.fromisoformat(data["end_time"]) if data["end_time"] else None
        )
        
        # Set the ID and timestamps from saved data
        session.id = data["id"]
        session.created_at = datetime.datetime.fromisoformat(data["created_at"])
        session.updated_at = datetime.datetime.fromisoformat(data["updated_at"])
        
        return session

