from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import Libro
from django.urls import reverse
from django.contrib.auth.decorators import login_required

def home(request):
        return HttpResponse("Benvenuti nella Biblioteca Django!")

def lista_libri(request):
    libri= Libro.objects.all()
    return render(request, 'biblioteca/lista.html', {'libri':libri})


def dettaglio_libro(request, id):
    libro = Libro.objects.get(id=id)
    return HttpResponse(
        f"<h1>{libro.titolo}</h1>"
        f"<p>Autore: {libro.autore}</p>"
    )

def catalogo(request):
    libri=Libro.objects.all()
    return render(request, 'biblioteca/catalogo.html', {'libri': libri,'totalelibri': len(libri)})

@login_required
def aggiungilibro(request):
     if request.method =='POST':
          Libro.objects.create(
               titolo=request.POST['titolo'],
               autore=request.POST['autore'],
               anno=int(request.POST['anno'])
          )
          return redirect('lista')
     return render(request, 'biblioteca/aggiungi.html')


@login_required
def modificalibro(request, id):
     libro = Libro.objects.get(id=id)
     if request.method=='POST':
          libro.titolo=request.POST['titolo']
          libro.autore=request.POST['autore']
          libro.anno=int(request.POST['anno'])
          libro.save()
          return redirect('lista')
     return render(request, 'biblioteca/modifica.html', {'libro':libro})

@login_required
def eliminalibro(request, id):
     Libro.objects.get(id=id).delete()
     return redirect('lista')

def debug_csrf(request):
    print("CSRF_COOKIE:", request.META.get('HTTP_X_CSRFTOKEN'))
    print("Session:", request.session.session_key)
    return render(request, 'login.html')