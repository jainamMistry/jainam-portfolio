import logging
from pathlib import Path

from django.conf import settings
from django.contrib import messages
from django.contrib.staticfiles import finders
from django.core.cache import cache
from django.core.mail import EmailMessage
from django.http import FileResponse, HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET, require_http_methods

from . import content
from .forms import ContactForm

logger = logging.getLogger(__name__)

RESUME_STATIC_PATH = "files/" + content.PROFILE["resume_filename"]
CONTACT_LIMIT = 5          # messages ...
CONTACT_WINDOW = 60 * 60   # ... per hour per IP


def _resume_path():
    """Locate the resume PDF in static source dirs, falling back to STATIC_ROOT."""
    found = finders.find(RESUME_STATIC_PATH)
    if found:
        return Path(found)
    candidate = Path(settings.STATIC_ROOT) / RESUME_STATIC_PATH
    return candidate if candidate.is_file() else None


def _client_ip(request):
    fwd = request.META.get("HTTP_X_FORWARDED_FOR")
    return (fwd.split(",")[0].strip() if fwd else request.META.get("REMOTE_ADDR", "unknown"))


def _is_ajax(request):
    return (
        request.headers.get("x-requested-with") == "XMLHttpRequest"
        or "application/json" in request.headers.get("accept", "")
    )


def index(request):
    context = {
        "about": content.ABOUT,
        "experience": content.EXPERIENCE,
        "skills": content.SKILLS,
        "projects": content.PROJECTS,
        "project_filters": content.PROJECT_FILTERS,
        "education": content.EDUCATION,
        "achievements": content.ACHIEVEMENTS,
        "nav": content.NAV,
        "form": ContactForm(),
    }
    return render(request, "index.html", context)


@require_http_methods(["GET", "POST"])
def contact(request):
    if request.method == "GET":
        return redirect("/#contact")

    ajax = _is_ajax(request)
    ip = _client_ip(request)
    key = f"contact-throttle:{ip}"
    count = cache.get(key, 0)

    def fail(errors, status=400, message="Please fix the highlighted fields."):
        if ajax:
            return JsonResponse({"ok": False, "message": message, "errors": errors}, status=status)
        messages.error(request, message)
        return redirect("/#contact")

    if count >= CONTACT_LIMIT:
        return fail({}, 429, "Too many messages sent recently. Please email me directly instead.")

    form = ContactForm(request.POST)
    if not form.is_valid():
        errors = {f: [str(e) for e in errs] for f, errs in form.errors.items()}
        if "__all__" in errors:  # honeypot tripped: pretend nothing special happened
            errors = {"message": ["Your message could not be sent."]}
        return fail(errors)

    msg = form.save()
    cache.set(key, count + 1, CONTACT_WINDOW)

    try:
        EmailMessage(
            subject=f"[Portfolio] {msg.subject}",
            body=f"From: {msg.name} <{msg.email}>\n\n{msg.message}",
            to=[settings.CONTACT_RECIPIENT],
            reply_to=[msg.email],
        ).send(fail_silently=False)
        msg.email_sent = True
        msg.save(update_fields=["email_sent"])
    except Exception:  # noqa: BLE001 - message is already stored; don't lose it
        logger.exception("Contact email delivery failed for message %s", msg.pk)

    success = "Thanks — your message has been received. I'll get back to you soon."
    if ajax:
        return JsonResponse({"ok": True, "message": success})
    messages.success(request, success)
    return redirect("/#contact")


@require_GET
def resume_download(request):
    path = _resume_path()
    if path is None:
        return render(request, "resume_missing.html", status=404)
    response = FileResponse(open(path, "rb"), content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{content.PROFILE["resume_filename"]}"'
    return response


@require_GET
def robots_txt(request):
    lines = ["User-agent: *", "Allow: /", "Disallow: /admin/", f"Sitemap: {request.build_absolute_uri('/')}"]
    return HttpResponse("\n".join(lines) + "\n", content_type="text/plain")


def page_not_found(request, exception=None):
    return render(request, "404.html", status=404)
