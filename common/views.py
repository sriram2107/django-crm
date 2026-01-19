from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

@login_required
def userprofile_change(request):
    return HttpResponse("User profile feature disabled.")
