from django.shortcuts import render

# Create your views here.
def account_view(request):
    return render(request, './account.html')

def basket_view(request):
    return render(request, './basket.html')

def base_view(request):
    return render(request, './base.html')