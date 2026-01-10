from django.shortcuts import render

# Create your views here.
def home(request):
    Details = {
        'Title': 'Employee Details',
        'Message': 'Welcome to the Employee Portal',
        'Employees' : [
            {'Name': 'Alice', 'Gender' : 'Male', 'Salary': 50000, 'Position': 'Developer'},
            {'Name': 'Bob', 'Gender' : 'Male', 'Salary': 45000, 'Position': 'Designer'},
            {'Name': 'Charlie', 'Gender' : 'Male', 'Salary': 60000, 'Position': 'Manager'},
            {'Name': 'Diana', 'Gender' : 'Female', 'Salary': 48000, 'Position': 'Tester'},
            {'Name': 'Ethan', 'Gender' : 'Male', 'Salary': 42000, 'Position': 'Support'},
        ]
    }
    return render(request, 'home.html', Details)

def login(request):
    return render(request, 'login.html')

def register(request):
    emp = {'Name': 'Ethan', 'Gender' : 'Male', 'Salary': 42000, 'Position': 'Support'}
    return render(request, 'register.html', emp)

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def pagenotfound(request, pagename):
    return render(request, 'pagenotfound.html', {'pagename': pagename})
    # page = {'pagename': pagename}
    # return render(request, 'pagenotfound.html', page)