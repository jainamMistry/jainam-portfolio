from .content import PROFILE


def site(request):
    return {"profile": PROFILE}
