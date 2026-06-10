#!/usr/bin/env python
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'use_vras.settings')
django.setup()

from django.conf import settings
import mercadopago

# Inicializar SDK
sdk = mercadopago.SDK(settings.MERCADOPAGO_ACCESS_TOKEN)

# Criar preferência de teste SEM auto_return
preference_data = {
    'items': [
        {
            'title': 'Produto de Teste',
            'quantity': 1,
            'unit_price': 100.00,
            'currency_id': 'BRL',
        }
    ],
    'payer': {
        'email': 'test@example.com',
        'first_name': 'Test User',
    },
    'back_urls': {
        'success': 'http://127.0.0.1:8000/sucesso/',
        'failure': 'http://127.0.0.1:8000/erro/',
        'pending': 'http://127.0.0.1:8000/pendente/',
    },
}

try:
    result = sdk.preference().create(preference_data)
    print("Status:", result.get('status'))
    print("\nResultado completo:")
    import json
    print(json.dumps(result, indent=2, default=str))
    
    if result.get('status') in [200, 201]:
        resp = result.get('response', {})
        print("\n✅ Sucesso!")
        print(f"Preference ID: {resp.get('id')}")
        print(f"Init Point: {resp.get('init_point')}")
    else:
        print(f"\n❌ Erro: {result.get('response', result)}")
except Exception as e:
    import traceback
    print(f"ERRO: {e}")
    traceback.print_exc()


