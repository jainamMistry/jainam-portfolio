import tempfile
from pathlib import Path
from unittest import mock

from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import ContactMessage

VALID = {"name": "Recruiter", "email": "hr@example.com", "subject": "Backend role", "message": "We would like to talk about a role."}


class PageTests(TestCase):
    def test_home_renders_all_sections(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)
        for s in ["id=\"about\"", "id=\"experience\"", "id=\"skills\"", "id=\"projects\"", "id=\"education\"", "id=\"contact\"", "Jainam Mistry", "audit.maareva.co.in"]:
            self.assertContains(r, s)

    def test_blog_routes_gone(self):
        for u in ["/blog", "/blogpost/x", "/search/", "/categories/"]:
            self.assertEqual(self.client.get(u).status_code, 404)

    def test_404_template(self):
        self.assertContains(self.client.get("/nope/"), "Not found", status_code=404)

    def test_robots(self):
        self.assertContains(self.client.get("/robots.txt"), "Disallow: /admin/")


class ResumeTests(TestCase):
    def test_download_is_real_pdf(self):
        r = self.client.get(reverse("resume"))
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r["Content-Type"], "application/pdf")
        self.assertIn('filename="Jainam_Mistry_Resume.pdf"', r["Content-Disposition"])
        self.assertTrue(b"".join(r.streaming_content).startswith(b"%PDF"))

    def test_missing_file_fallback(self):
        with mock.patch("home.views._resume_path", return_value=None):
            r = self.client.get(reverse("resume"))
        self.assertContains(r, "temporarily unavailable", status_code=404)


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class ContactTests(TestCase):
    def setUp(self):
        cache.clear()

    def test_valid_ajax_saves_and_emails(self):
        r = self.client.post(reverse("contact"), VALID, HTTP_X_REQUESTED_WITH="XMLHttpRequest")
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.json()["ok"])
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].reply_to, ["hr@example.com"])

    def test_invalid_returns_errors_and_saves_nothing(self):
        r = self.client.post(reverse("contact"), {**VALID, "email": "bad", "message": "short"}, HTTP_X_REQUESTED_WITH="XMLHttpRequest")
        self.assertEqual(r.status_code, 400)
        self.assertFalse(r.json()["ok"])
        self.assertIn("email", r.json()["errors"])
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_honeypot_blocks_bots(self):
        r = self.client.post(reverse("contact"), {**VALID, "website": "http://spam"}, HTTP_X_REQUESTED_WITH="XMLHttpRequest")
        self.assertEqual(r.status_code, 400)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_csrf_enforced(self):
        from django.test import Client
        r = Client(enforce_csrf_checks=True).post(reverse("contact"), VALID)
        self.assertEqual(r.status_code, 403)

    def test_non_js_post_redirects_with_message(self):
        r = self.client.post(reverse("contact"), VALID, follow=True)
        self.assertContains(r, "your message has been received")

    def test_email_failure_still_saved_and_honest(self):
        with mock.patch("home.views.EmailMessage.send", side_effect=OSError("smtp down")):
            r = self.client.post(reverse("contact"), VALID, HTTP_X_REQUESTED_WITH="XMLHttpRequest")
        self.assertTrue(r.json()["ok"])
        self.assertFalse(ContactMessage.objects.get().email_sent)

    def test_throttle(self):
        for _ in range(5):
            self.client.post(reverse("contact"), VALID, HTTP_X_REQUESTED_WITH="XMLHttpRequest")
        r = self.client.post(reverse("contact"), VALID, HTTP_X_REQUESTED_WITH="XMLHttpRequest")
        self.assertEqual(r.status_code, 429)
