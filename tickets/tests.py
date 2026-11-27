from django.test import TestCase
from django.urls import reverse

from .models import Ticket


class TicketTests(TestCase):
    def test_create_ticket_has_new_status(self):
        response = self.client.post(
            reverse("ticket_create"),
            {"title": "Принтер істемейді", "description": "Қағаз кептелді", "priority": "high"},
        )
        ticket = Ticket.objects.get()
        self.assertRedirects(response, reverse("ticket_detail", args=[ticket.pk]))
        self.assertEqual(ticket.status, Ticket.Status.NEW)

    def test_short_title_is_rejected(self):
        response = self.client.post(
            reverse("ticket_create"),
            {"title": "abc", "description": "x", "priority": "low"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Ticket.objects.count(), 0)

    def test_list_page(self):
        Ticket.objects.create(title="Тест өтінімі", description="d")
        response = self.client.get(reverse("ticket_list"))
        self.assertContains(response, "Тест өтінімі")
        self.assertContains(response, "Жаңа")
