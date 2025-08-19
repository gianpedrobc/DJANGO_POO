from django.shortcuts import render,redirect

# Create your views here.
def inicio(request):
    return render (request,'inicio.html')

def sobre(request):
    return render (request,'sobre.html')
def redirecionar(request):
    return redirect ('inicio')
def produto(request,id):
    return render (request,'produto.html')
def bemvindo(request):
    return render (request, 'bemvindo.html',{'id':id})
   