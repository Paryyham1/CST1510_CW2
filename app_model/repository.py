"""repository.py - one GitHub repository, as an object."""

import pandas as pd


class Repository:
    """One row of the records table: a GitHub repository."""

    def __init__(self, name, language, stars, forks, open_issues, size):
        self.name = name
        self.language = language
        self.stars = stars
        self.forks = forks
        self.open_issues = open_issues
        self.size = size

    @classmethod
    def from_row(cls, row):
        """Build a Repository from one row of the records table."""
        language = None if pd.isna(row["language"]) else row["language"]
        return cls(
            name=row["name"],
            language=language,
            stars=int(row["stars"]),
            forks=int(row["forks"]),
            open_issues=int(row["open_issues"]),
            size=int(row["size"]),
        )

    def popularity(self):
        """A simple score: stars plus forks."""
        return self.stars + self.forks

    def is_popular(self, minimum=1000):
        """True if the repository has at least `minimum` stars."""
        return self.stars >= minimum

    def summary(self):
        """One readable line about the repository."""
        language = self.language if self.language else "unknown language"
        return f"{self.name} ({language}): {self.stars} stars, {self.forks} forks"