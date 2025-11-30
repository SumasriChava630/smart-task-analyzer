from datetime import date, timedelta
from django.test import TestCase
from .models import Task
from .scoring import compute_priority_score


class ScoringTests(TestCase):
    def test_overdue_task_has_higher_score_than_future(self):
        today = date.today()
        overdue = Task.objects.create(
            title="Overdue",
            due_date=today - timedelta(days=1),
            estimated_hours=2,
            importance=5,
        )
        future = Task.objects.create(
            title="Future",
            due_date=today + timedelta(days=7),
            estimated_hours=2,
            importance=5,
        )

        score_overdue = compute_priority_score(overdue)
        score_future = compute_priority_score(future)

        self.assertGreater(score_overdue, score_future)
