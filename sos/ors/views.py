from django.http import HttpResponse
from django.shortcuts import render, redirect
from .service.user_service import UserService


def test_ors(request):
    return HttpResponse('<h1> Test Ors </h1>')


def welcome(request):
    return render(request, 'welcome.html')


def test_user_signup(request):
    # print(request.GET.get('firstName'))
    # print(request.GET.get('lastName'))
    # print(request.GET.get('loginId'))
    # print(request.GET.get('password'))
    # print(request.GET.get('dob'))
    # print(request.GET.get('address'))

    print(request.POST.get('firstName'))
    print(request.POST.get('lastName'))
    print(request.POST.get('loginId'))
    print(request.POST.get('password'))
    print(request.POST.get('dob'))
    print(request.POST.get('address'))

    return render(request, 'registration.html')


def user_signup(request):
    message = ""
    if request.method == "POST":
        data = {}
        data['firstName'] = request.POST.get('firstName')
        data['lastName'] = request.POST.get('lastName')
        data['loginId'] = request.POST.get('loginId')
        data['password'] = request.POST.get('password')
        data['dob'] = request.POST.get('dob')
        data['address'] = request.POST.get('address')
        service = UserService()
        service.add(data)
        message = "User Registered Successfully..!!"
    return render(request, 'registration.html', {'message': message})


def user_signin(request):
    message = ''
    if request.method == "POST":
        loginId = request.POST.get('loginId')
        password = request.POST.get('password')
        service = UserService()
        user_data = service.auth(loginId, password)
        if len(user_data) != 0:
            request.session['firstName'] = user_data[0].get('firstName')
            return redirect('/ors/welcome')
            # return render(request, 'welcome.html', {'firstName': user_data[0].get('firstName')})
        else:
            message = 'login & password is invalid'
    return render(request, 'login.html', {'message': message})


def logout(request):
    request.session['firstName'] = None
    return redirect('/ors/signin')


def test_list(request):
    list = [
        {"id": 1, "firstName": "abc", "lastName": "aaa", "email": "abc@gmail.com", "password": "12345"},
        {"id": 2, "firstName": "xyz", "lastName": "aaa", "email": "abc@gmail.com", "password": "12345"},
        {"id": 3, "firstName": "pqr", "lastName": "aaa", "email": "abc@gmail.com", "password": "12345"}
    ]
    return render(request, "testlist.html", {"list": list})


def user_list(request):
    params = {}
    params['pageNo'] = 1
    params['pageSize'] = 5

    if request.method == "POST":
        if request.POST['operation'] == "next":
            params['pageNo'] = int(request.POST['pageNo'])
            params['pageNo'] += 1
        if request.POST['operation'] == "previous":
            params['pageNo'] = int(request.POST['pageNo'])
            params['pageNo'] -= 1

    service = UserService()
    list = service.search(params)
    return render(request, "userlist.html", {"list": list, 'pageNo': params['pageNo']})
