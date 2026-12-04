"""Publish only approved aggregate fields for disjoint synthetic cohorts."""
import csv
import json
from collections import defaultdict
from pathlib import Path

def release(records, minimum=3):
    cohorts = defaultdict(list)
    seen = set()
    for row in records:
        if row['student_id'] in seen:
            raise ValueError('Repeated student')
        seen.add(row['student_id'])
        score = int(row['score'])
        if not 0 <= score <= 100:
            raise ValueError('Invalid score')
        cohorts[row['cohort']].append(score)
    return [{'cohort': cohort, 'count': len(scores), 'mean_score': round(sum(scores)/len(scores), 1)}
            for cohort, scores in sorted(cohorts.items()) if len(scores) >= minimum]

if __name__ == '__main__':
    with Path(__file__).with_name('students.csv').open() as source:
        output = release(csv.DictReader(source))
    assert output == [{'cohort': 'North', 'count': 3, 'mean_score': 80.0}]
    assert all(set(row) == {'cohort', 'count', 'mean_score'} for row in output)
    print(json.dumps(output, indent=2))
