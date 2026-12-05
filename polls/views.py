from django.template import loader

from django.db.models import F
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from django.utils import timezone

from django.shortcuts import redirect

from datetime import datetime, timedelta

from .models import Response, Viewer

def index(request):
    return render(request, "index.html")

def authenticate(request):
    return render(request, "auth.html")

def detail(request):
    if "passkey" in request.POST:
        request.session["passkey"] = request.POST["passkey"]
    elif not "passkey" in request.session:
        return redirect("auth")
    
    if request.session["passkey"] != "chainrule":
        return HttpResponse("wrong passkey! you are not eanne!")

    viewer = Viewer.objects.first()
    viewer.save()

    response = viewer.currently_viewing_response
    if response == None:
        return redirect("renew", preserve_request=True)

    context = {
        "sender_name": response.sender_name,
        "response_data": response.response_data,
        "viewable_time": viewer.vieweable_time,
        "viewable": viewer.vieweable_time < timezone.now(),
        "responses_remain": Response.objects.filter(viewed=False).count() > 0, 
        "viewed_responses": Response.objects.filter(viewed=True).count(),
        "total_responses": Response.objects.count()
    }

    print(context)

    return render(request, "detail.html", context)

def renew(request):
    if not ("passkey" in request.POST or "passkey" in request.session):
        return redirect("auth")
    if request.session["passkey"] != "chainrule":
        return HttpResponse("wrong passkey! you are not eanne!")
    
    viewer = Viewer.objects.first()
    if viewer.vieweable_time > timezone.now():
        return HttpResponse("too hasty! wait until you can view another response!")

    response = Response.objects.filter(viewed=False).order_by('?').first()
    response.viewed = True
    response.save()

    viewer.currently_viewing_response = response
    viewer.vieweable_time = timezone.now() + timedelta(hours=24)
    viewer.save()
    return redirect("detail", preserve_request=True)

def vote(request):
    response = Response(sender_name=request.POST["sender_name"], response_data=request.POST["response_data"])
    response.save()
    return render(request, "done.html")