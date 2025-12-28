from django.http import HttpResponse


def hello(request):
    return HttpResponse('<h1> Hii , This is the first django project! </h1>')