from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse


@login_required
def pagamento(request):
    return render(request, 'pagamentos/pagamento.html')


@login_required
def confirmacao(request):
    return render(request, 'pagamentos/confirmacao.html')


@csrf_exempt
def webhook(request):
    return HttpResponse(status=200)