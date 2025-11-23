"""
Author: Montavius Spratley Burford
Course: CSC 223
Assignment: M6 - Maps and Hash Tables

This file defines the Schedule class.
It stores ScheduleItem objects in a dictionary (hash table)
and provides functions to search the schedule.
"""

import csv
from schedule_item import ScheduleItem


class Schedule:
    """
    The Schedule class stores all classes from the CSV file.

    Internally it uses a dictionary:
        key   -> string like "BIO_141_D01"
        value -> ScheduleItem object
    """

    def __init__(self) -> None:
        # Dictionary to hold all schedule items
        self._items = {}

    def add_entry(self, item: ScheduleItem) -> None:
        """
        Add a ScheduleItem to the dictionary.
        The key is built from the item itself.
        """
        key = item.get_key()
        self._items[key] = item

    def load_from_csv(self, filename: str) -> None:
        """
        Load schedule data from a CSV file.

        This uses csv.DictReader, so the CSV must have headers:
        Subject, Catalog, Section, Component, Session,
        Units, TotEnrl, CapEnrl, Instructor
        """
        with open(filename, encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)

            for row in reader:
                # Get string values and strip extra spaces
                subject = row["Subject"].strip()
                catalog = row["Catalog"].strip()
                section = row["Section"].strip()
                component = row["Component"].strip()
                session = row["Session"].strip()

                # Convert numeric fields to int
                units = int(row["Units"])
                tot_enrl = int(row["TotEnrl"])
                cap_enrl = int(row["CapEnrl"])

                instructor = row["Instructor"].strip()

                # Create a ScheduleItem object
                item = ScheduleItem(
                    subject=subject,
                    catalog=catalog,
                    section=section,
                    component=component,
                    session=session,
                    units=units,
                    tot_enrl=tot_enrl,
                    cap_enrl=cap_enrl,
                    instructor=instructor
                )

                # Store it in the dictionary
                self.add_entry(item)

    # ----------------- Printing functions -----------------

    def print_header(self) -> None:
        """
        Print the column headers one time.
        """
        header = (
            f"{'Subject':<7}"
            f"{'Catalog':<9}"
            f"{'Section':<9}"
            f"{'Component':<11}"
            f"{'Session':<9}"
            f"{'Units':>5}"
            f"{'TotEnrl':>9}"
            f"{'CapEnrl':>9}  "
            f"Instructor"
        )
        print(header)
        print("-" * len(header))

    def print_all(self) -> None:
        """
        Print every class in the schedule.
        """
        if not self._items:
            print("No classes loaded.")
            return

        self.print_header()
        for item in self._items.values():
            print(item.formatted())

    def print_list(self, items) -> None:
        """
        Print a list of ScheduleItem objects (used for search results).
        """
        if not items:
            print("No matching classes found.")
            return

        self.print_header()
        for item in items:
            print(item.formatted())

    # ----------------- Search functions -----------------

    def find_by_subject(self, subject: str):
        """
        Return all classes that match a given subject (ex: 'BIO').
        Uses a list comprehension.
        """
        subject = subject.strip().upper()
        return [item for item in self._items.values()
                if item.subject.upper() == subject]

    def find_by_subject_catalog(self, subject: str, catalog: str):
        """
        Return all classes that match both subject and catalog number
        (ex: 'BIO' and '141').
        """
        subject = subject.strip().upper()
        catalog = catalog.strip()
        return [item for item in self._items.values()
                if item.subject.upper() == subject and item.catalog == catalog]

    def find_by_instructor_last_name(self, last_name: str):
        """
        Return all classes taught by an instructor with a given last name.

        The instructor field looks like 'Last,First', so we split on comma.
        """
        last_name = last_name.strip().lower()
        return [item for item in self._items.values()
                if item.instructor.split(",")[0].strip().lower() == last_name]
