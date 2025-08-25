# Study Tracker - Design Notes

> **Project**: Study Session Tracker  
> **Date Started**: January 2025  
> **Purpose**: Technical architecture and implementation decisions

---

## Core System Architecture

### User Actions Flow Diagram
**Purpose**: Maps user interactions to system responses  
**Covers**: Starting, ending, and viewing sessions

![User Flow Diagram - Hand Drawn][img-user-flow]

**Technical Requirements Identified:**
- Input validation at each interaction point
- State persistence between command invocations
- Error handling for invalid operations
- Clear system feedback mechanisms

**Implementation Questions:**
- What happens if user forgets to end a session?
- How to handle invalid subject names?
- Should system auto-save after each action?
- File locking needed for concurrent access?

---

### Class Relationship Diagram
**Purpose**: Object-oriented design structure  
**Status**: Initial design - will evolve during implementation

![Class Relationship - Initial Design][img-class-v1]

**Class Responsibilities:**
- `StudySession`: Data container for individual sessions
- `StudyTracker`: Collection management and persistence layer
- `Analytics`: Statistical computation and reporting

**Future Architecture Considerations:**
- `Subject` class for categorization and validation
- `User` class for multi-user support
- `Config` class for user preferences and settings
- Abstract base classes for extensibility

---

### Session State Diagram
**Purpose**: Session lifecycle and state management  
**Covers**: Valid state transitions and triggers

![Session States - Lifecycle][img-session-states]

**State Definitions:**
- **INACTIVE**: No current session, ready for new session
- **ACTIVE**: Session running, timer active, data accumulating
- **PAUSED**: Session temporarily stopped (future enhancement)
- **COMPLETED**: Session ended, duration calculated, data persisted

**Edge Cases to Handle:**
- System crash during ACTIVE state
- Invalid state transitions
- Sessions spanning date boundaries
- Concurrent session attempts

---

## Technical Decisions Log

### Data Storage Implementation
```
Decision: JSON file-based persistence
Rationale: 
  + Human readable for debugging
  + No external dependencies
  + Simple serialization with Python
  - Not optimized for large datasets
  - No concurrent access control
  - Manual schema validation required

Alternative Considered: SQLite
Future Migration Path: If >1000 sessions, consider SQLite
```

### Time Management Strategy
```
Decision: Python datetime with UTC storage
Rationale:
  + Timezone aware calculations
  + Rich datetime arithmetic support
  + Standard library, no dependencies
  - More complex than Unix timestamps
  - Serialization requires custom handling

Implementation Notes:
- Store as ISO format strings in JSON
- Convert to datetime objects for calculations
- Handle timezone display in analytics
```

### User Interface Architecture
```
Decision: Command-line interface with argparse
Rationale:
  + Rapid development and testing
  + Focus on business logic over UI
  + Easy integration with automation tools
  - Less accessible than GUI
  - Requires terminal familiarity

Command Structure:
- start <subject> [--notes "text"]
- end [--notes "text"]  
- stats [--period day|week|month]
- list [--subject name] [--date YYYY-MM-DD]
```

---

## Implementation Roadmap

### Phase 1: Core Functionality (Week 1)
| Component | Priority | Estimated Effort | Dependencies |
|-----------|----------|------------------|--------------|
| StudySession Class | Critical | 2 hours | datetime |
| JSON Persistence | Critical | 3 hours | json, pathlib |
| Basic CLI Parser | High | 2 hours | argparse |
| Session Manager | High | 4 hours | StudySession |

### Phase 2: Analytics (Week 2)  
| Component | Priority | Estimated Effort | Dependencies |
|-----------|----------|------------------|--------------|
| Statistics Engine | Medium | 3 hours | collections |
| Data Visualization | Medium | 4 hours | matplotlib |
| Report Generation | Low | 2 hours | Analytics |

### Risk Mitigation Strategies
- **Data Loss Risk**: Implement backup before write operations
- **Invalid Data Risk**: JSON schema validation on load
- **Performance Risk**: Lazy loading for large datasets
- **Usability Risk**: Comprehensive help system and examples

---

## API Design Specifications

### StudySession Interface
```python
class StudySession:
    def __init__(self, subject: str, start_time: datetime, notes: str = "")
    def end_session(self, end_time: datetime, notes: str = "") -> None
    def calculate_duration(self) -> timedelta
    def to_dict(self) -> Dict[str, Any]
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'StudySession'
```

### StudyTracker Interface
```python
class StudyTracker:
    def start_session(self, subject: str, notes: str = "") -> StudySession
    def end_current_session(self, notes: str = "") -> Optional[StudySession]
    def get_sessions(self, **filters) -> List[StudySession]
    def save_data(self) -> None
    def load_data(self) -> None
```

---

## Data Schema Definition

### JSON Structure
```json
{
  "version": "1.0",
  "sessions": [
    {
      "id": "uuid-string",
      "subject": "string",
      "start_time": "ISO-8601-string",
      "end_time": "ISO-8601-string|null",
      "duration_minutes": "number|null",
      "notes": "string",
      "created_at": "ISO-8601-string",
      "updated_at": "ISO-8601-string"
    }
  ],
  "metadata": {
    "total_sessions": "number",
    "last_backup": "ISO-8601-string"
  }
}
```

### Validation Rules
- `subject`: Required, 1-50 characters, alphanumeric + spaces
- `start_time`: Required, valid ISO-8601 datetime
- `end_time`: Optional, must be after start_time if present
- `notes`: Optional, max 500 characters
- `duration_minutes`: Calculated field, positive number

---

## Testing Strategy

### Unit Test Coverage
- Session lifecycle operations
- Duration calculations with edge cases
- JSON serialization/deserialization
- Data validation and error handling

### Integration Test Scenarios
- Complete session workflow (start → end → save)
- Data persistence across application restarts
- Multiple sessions in sequence
- Error recovery from corrupted data

### Manual Test Cases
- User workflow testing with actual study sessions
- Performance testing with increasing data volume
- Edge case testing (system clock changes, etc.)

---

## Deployment and Maintenance

### File Structure Requirements
```
study_tracker/
├── src/
│   ├── session.py
│   ├── tracker.py
│   └── analytics.py
├── data/
│   └── sessions.json
├── tests/
│   └── test_*.py
├── docs/
│   └── user_guide.md
└── main.py
```

### Configuration Management
- Default data directory: `~/.study_tracker/`
- Configuration file: `config.json`
- Log file location: `~/.study_tracker/logs/`
- Backup rotation policy: Keep 7 daily backups

---

*Last Updated: [Date]*  
*Next Architecture Review: After Phase 1 completion*