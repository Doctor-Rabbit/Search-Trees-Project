"""Data model for one course schedule record."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ScheduleItem:
    """Represents one row from the course schedule CSV file."""

    subject: str
    catalog: str
    section: str
    component: str
    session: str
    min_units: str
    units: str
    total_enrolled: str
    enrollment_capacity: str
    instructor: str
    room_capacity: str
    room: str
    meeting_start: str
    meeting_end: str
    days: str
    start_date: str
    end_date: str
    term: str
    campus: str
    class_number: str
    total_credits: str
    duplicate_flag: str = ""
    full_flag: str = ""
    over_flag: str = ""

    @classmethod
    def from_csv_row(cls, row: dict) -> "ScheduleItem":
        """Create a ScheduleItem from a csv.DictReader row."""
        cleaned = {key.strip().lstrip("\ufeff"): (value or "").strip() for key, value in row.items()}
        return cls(
            subject=cleaned.get("Subject", ""),
            catalog=cleaned.get("Catalog", ""),
            section=cleaned.get("Section", ""),
            component=cleaned.get("Component", ""),
            session=cleaned.get("Session", ""),
            min_units=cleaned.get("MinUnits", ""),
            units=cleaned.get("Units", ""),
            total_enrolled=cleaned.get("TotEnrl", ""),
            enrollment_capacity=cleaned.get("CapEnrl", ""),
            instructor=cleaned.get("Instructor", ""),
            room_capacity=cleaned.get("Capacity", ""),
            room=cleaned.get("Room", ""),
            meeting_start=cleaned.get("Mtg Start", ""),
            meeting_end=cleaned.get("Mtg End", ""),
            days=cleaned.get("Days", ""),
            start_date=cleaned.get("Start Date", ""),
            end_date=cleaned.get("End Date", ""),
            term=cleaned.get("Term", ""),
            campus=cleaned.get("Campus", ""),
            class_number=cleaned.get("Class Nbr", ""),
            total_credits=cleaned.get("Total Credits", ""),
            duplicate_flag=cleaned.get("DUP", ""),
            full_flag=cleaned.get("FULL", ""),
            over_flag=cleaned.get("OVER", ""),
        )

    @property
    def key(self) -> str:
        """Return the unique search key used in the tree maps."""
        return f"{self.subject}-{self.catalog}-{self.section}-{self.class_number}".upper()

    def matches_subject(self, subject: str) -> bool:
        """Return True when this course belongs to the requested subject."""
        return self.subject.upper() == subject.strip().upper()

    def summary(self) -> str:
        """Return a concise one-line display string."""
        instructor = self.instructor if self.instructor else "TBA"
        time = "TBA"
        if self.days or self.meeting_start or self.meeting_end:
            time = f"{self.days} {self.meeting_start}-{self.meeting_end}".strip()
        return (
            f"{self.key:<22} {self.component:<4} "
            f"Enrolled: {self.total_enrolled}/{self.enrollment_capacity:<4} "
            f"Room: {self.room or 'TBA':<6} Time: {time:<24} Instructor: {instructor}"
        )

    def detailed(self) -> str:
        """Return a detailed multi-line display string."""
        return (
            f"Key: {self.key}\n"
            f"Course: {self.subject} {self.catalog}, Section {self.section}\n"
            f"Component: {self.component}, Session: {self.session}\n"
            f"Instructor: {self.instructor or 'TBA'}\n"
            f"Enrollment: {self.total_enrolled}/{self.enrollment_capacity}\n"
            f"Room: {self.room or 'TBA'} | Room Capacity: {self.room_capacity}\n"
            f"Meeting: {self.days or 'TBA'} {self.meeting_start or 'TBA'} - {self.meeting_end or 'TBA'}\n"
            f"Dates: {self.start_date} - {self.end_date}\n"
            f"Campus: {self.campus}, Term: {self.term}, Credits: {self.total_credits}"
        )
