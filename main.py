import datetime
from tracker import StudyTracker


def main():
    print("=== Study Session Tracker ===")
    tracker = StudyTracker()
    tracker.load_data()     # Load any existing sessions

    while True:
        print("\nCommands:")
        print("1. start - Begin new study session")
        print("2. end - End current session")
        print("3. status - Show current session")
        print("4. stats - View today's statistics")
        print("5. charts - Generate visualizations")
        print("6. quit - Save and exit")

        cmd = input("\n Enter command: ").lower().strip()

        match cmd:
            case "start":
                if tracker.has_active_session():
                    active = tracker.get_active_session()
                    print(f"Error: Already studying '{active.subject}'. End current session first.")
                else:
                    subject = input("Subject: ")
                    notes = input("Notes (optional): ")
                    tracker.start_session(subject, notes)

            case "end":
                notes = input("Final notes (optional): ")
                tracker.end_current_session(notes=notes)

            case "status":
                active = tracker.get_active_session()
                if active is None:
                    print("No active session")
                else:
                    print(f"Currently studying: {active.subject}")
                    print(f"Started: {active.start_time}")
                    print(f"Notes: {active.notes}")

            case "stats":
                print("\n=== Today's Study Stats ===")

                # Get today's session's only
                today = datetime.date.today()
                todays_sessions = []

                for session in tracker.sessions:
                    session_date = session.start_time.date()
                    if session_date == today and session.end_time is not None: # Only completed sessions
                        todays_sessions.append(session)
                
                if not todays_sessions:
                    print("No completed sessions today")
                else:
                    # Calculate total time
                    total_time = datetime.timedelta()
                    for session in todays_sessions:
                        total_time += session.calculate_duration()

                    print(f"Sessions completed: {len(todays_sessions)}")
                    print(f"Total study time: {total_time}")

                    # Show breakdown by subject
                    print("\nBy Subject")
                    subjects = {}
                    for session in todays_sessions:
                        if session.subject in subjects:
                            subjects[session.subject] += session.calculate_duration()
                        else:
                            subjects[session.subject] = session.calculate_duration()

                    for subject, duration in subjects.items():
                        print(f"    {subject}: {duration}")
            case "charts":
                from analytics import Analytics
                from visualizer import StudyVisualizer

                analytics = Analytics(tracker.sessions)
                visualizer = StudyVisualizer(analytics)

                chart_type = input("Chart type (today/weekly): ").lower()
                if chart_type == "today":
                    visualizer.plot_today_by_subject()
                elif chart_type == "weekly":
                    visualizer.plot_weekly_comparison()
                else:
                    print("Invalid chart type")

                    
            case "quit":
                tracker.save_data()
                print("Goodbye! Data saved.")
                break
            case _:
                print("Invalid command!")

if __name__ == "__main__":
    main()


