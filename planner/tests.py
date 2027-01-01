from django.test import TestCase
from django.utils.timezone import localdate
from .models import Task


class PlannerTests(TestCase):
    def test_workflow(self):
        data = dict(title="Read", category="Study", priority="High", due=localdate().isoformat())
        self.assertRedirects(self.client.post("/new/", data), "/")
        task = Task.objects.get()
        self.assertContains(self.client.get("/?view=Today"), "Read")
        self.client.post(f"/{task.pk}/edit/", dict(data, title="Write"))
        self.assertContains(self.client.get("/?q=write"), "Write")
        self.assertRedirects(self.client.post(f"/{task.pk}/toggle/"), "/")
        self.assertContains(self.client.get("/?view=Completed"), "Write")
        self.assertEqual(self.client.get(f"/{task.pk}/delete/").status_code, 405)
        self.client.post(f"/{task.pk}/delete/")
        self.assertFalse(Task.objects.exists())

    def test_invalid(self):
        self.assertContains(self.client.post("/new/", {}), "This field is required")
        self.assertFalse(Task.objects.exists())

    def test_examples(self):
        for _ in range(2):
            self.client.post("/examples/")
        self.assertEqual(Task.objects.count(), 5)
