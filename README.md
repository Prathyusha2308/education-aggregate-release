# Education Aggregate Release

Publish counts and mean scores for synthetic, disjoint student cohorts with at least three distinct students. A fixed output schema contains only cohort, count, and mean score. The program rejects repeated student IDs and invalid score bounds.

Run `python demo.py` with Python 3.12 or later. The demo verifies that North releases one row with three students and a mean of 80, that South is suppressed, and that student ID, email, and individual scores are excluded. See [captured output](example-output.txt).

This demonstration applies a small-group release rule to one snapshot. Repeated and overlapping releases would require additional privacy review and controls.
