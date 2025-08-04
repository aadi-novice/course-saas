from django.http import HttpResponse
from django.shortcuts import render
from visits.models import PageVisit

def home_page_view(request,*args, **kwargs):
    """
    Render the home page of the application.
    """
    qs = PageVisit.objects.all()
    query_set = PageVisit.objects.filter(path=request.path)
    my_context = {
        "my_text": "This is my text",
        "query_set": query_set.count(),
        "qs": qs.count(),
    }
    path = request.path
    print("Path:", path)
    html_template = "home.html"  
    PageVisit.objects.create(path=request.path)
    return render(request, html_template, context=my_context)