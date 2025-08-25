from session import StudySession
import datetime

class StudyTracker:
    def __init__(self, data_file="data/sessions.json"):
        # Initialize with empty session list
        # Store data file path
        self.data_file = data_file
        self.sessions = []

    def start_session(self, subject, notes=""):
        # Check if session already active
        for session in self.sessions:
            if session.end_time is None:
                print("Error: Session already active!")
                return 
        
        # Create new StudySession
        session = StudySession(subject, datetime.datetime.now(), notes)
        
        # Add to sessions list
        self.sessions.append(session)
        print(f"Started session: {subject}")   # just for user feedback
        
    def end_current_session(self, notes=""):
        # Find active session
        for session in self.sessions:
            if session.end_time is None:
                # End it with current time
                session.end_time = datetime.datetime.now()
                # Don't forget to update the notes!
                session.notes = notes
                print(f"Ended session: {session.subject}")
                return # Exit after finding session

        # Handle "no active session" error
        print("Error: No active session to end")

    def save_data(self):
        import json
        try:
            # Create the full schema structure
            data_structure = {
                "version": "1.0",
                "sessions": [session.to_dict() for session in self.sessions],
                "metadata": {
                    "total_sessions": len(self.sessions),
                    "last_backup": datetime.datetime.now().isoformat()
                }
            }

            with open(self.data_file, 'w') as f:
                json.dump(data_structure, f, indent=2)  # Prettier formatting

            print(f"Saved {len(self.sessions)} sessions")
        except Exception as e:
            print(f"Error saving: {e}")

    def load_data(self):
        import json
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            # Handle both old format (list) and new format (dict with schema)
            if isinstance(data, list):
                # Old format - just a list of sessions
                sessions_data = data
            else:
                # New format - extract sessions from schema
                sessions_data = data.get("sessions", [])
                # Could also use metadata here if needed
                # metadata = data.get("metadata", {})

            self.sessions = []
            for session_dict in sessions_data:
                session = StudySession.from_dict(session_dict)
                self.sessions.append(session)

            print(f"Loaded {len(self.sessions)} sessions")
            
        except FileNotFoundError:
            print("No existing data file found, starting fresh")
            self.sessions = []
        except Exception as e:
            print(f"Error loading: {e}")

    def get_active_session(self):
        """Find and return the currently active session, or None"""
        for session in self.sessions:
            if session.end_time is None:
                return session
        return None

    def has_active_session(self):
        """Check if there's currently an active session"""
        return self.get_active_session() is not None

# # Test save and load
# tracker = StudyTracker()
# tracker.start_session("Math", "Working on algebra")
# tracker.end_current_session("Finished exercises")
# tracker.save_data()

# # Load in new tracker
# new_tracker = StudyTracker()
# new_tracker.load_data()
# print(f"Subject: {new_tracker.sessions[0].subject}")
# print(f"Duration: {new_tracker.sessions[0].calculate_duration()}")
