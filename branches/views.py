from django.shortcuts import render
from .forms import signupForm

from django.core.mail import send_mail
from .forms import EmailForm


from .models import branch
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome HOME")


def loginverify(request):
    uname=request.POST('username')
    if uname=="":
        print("sorry")
        return HttpResponse("sorry")
    else:
        return HttpResponse(uname)
def signup(request):
    if request.method=='POST':
        form=signupForm(request.POST)
        if form.is_valid():
            form.save()
            # print(form.cleaned_data['username'])
            # #s1=branch(name=form.cleaned_data['username'])
            # #s1.save()
            # s1=branch.objects.filter(name=form.cleaned_data['username']).exists()
            # print(s1)
            # if s1:
            #     return HttpResponse("success")
            # else:
            #     return HttpResponse("Crendtials does not match")
            # return HttpResponse("success")
        else:
            HttpResponse("sorry")
    s=signupForm()
    return render(request,'branches/signup.html',{'form':s})
def email_view(request):
    if request.method == 'POST':
        form = EmailForm(request.POST)
        if form.is_valid():
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']
            
            send_mail(
                subject,
                message,
                "iswaryadoddipatla0@gmail.com",
                ["iswaryadoddipatla503@gmail.com"],
                fail_silently=False,
            )
            return HttpResponse("<h1>Email Sent Successfully!</h1>")
    else:
        form = EmailForm()
    
    return render(request, 'email_form.html', {'form': form})



import requests
def users_view(request):
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    users = response.json()

    context = {
        "users": users
    }
    return render(request, "users.html", context)