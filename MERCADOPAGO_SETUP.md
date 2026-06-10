# 🛍️ Integração MercadoPago - Configuração

## O que foi implementado:

✅ Fluxo completo de pagamento (PIX e Cartão)
✅ Página de escolha de método de pagamento
✅ Integração com API do MercadoPago
✅ Páginas de sucesso/erro/pendente
✅ Campo para endereço de entrega
✅ Badge com contador de itens no carrinho

---

## 🔑 Como obter as credenciais do MercadoPago

### Passo 1: Criar conta no MercadoPago
1. Acesse [https://www.mercadopago.com.br](https://www.mercadopago.com.br)
2. Clique em "Criar Conta" (ou faça login se já tiver)
3. Escolha "Sou desenvolvedor"
4. Preencha seus dados

### Passo 2: Obter o Access Token
1. Entre no [Painel de Desenvolvedor](https://www.mercadopago.com.br/developers/pt-BR/guides/additional-content/your-integrations/credentials)
2. Vá para **Credenciais** > **Tokens de Acceso**
3. Você verá dois tokens:
   - **TEST**: Para testar a integração (começa com `TEST-`)
   - **PROD**: Para usar em produção (começa com `APP_`)
4. Copie o token TEST para começar

### Passo 3: Configurar no seu projeto
1. Abra o arquivo `.env` na raiz do projeto:
```bash
MERCADOPAGO_ACCESS_TOKEN=seu_token_aqui
```

2. Substitua `seu_token_aqui` pelo token que você copiou do MercadoPago

Exemplo:
```bash
MERCADOPAGO_ACCESS_TOKEN=TEST-1234567890abcdefghij
```

---

## 🧪 Modo de Teste (Sandbox)

O MercadoPago oferece um ambiente de teste para você testar pagamentos sem usar dinheiro real.

### Cartões de teste:

**Cartão Aprovado (Visa):**
- Número: `4111 1111 1111 1111`
- Vencimento: `11/25`
- CVV: `123`

**Cartão Recusado:**
- Número: `4000 0000 0000 0002`
- Vencimento: `11/25`
- CVV: `123`

### PIX de Teste:
- Use a mesma página de pagamento
- PIX será gerado automaticamente no ambiente de teste

---

## 🚀 Fluxo de Compra

1. **Cliente vai ao carrinho** → `/carrinho/`
2. **Clica "Finalizar Compra"** → `/pedidos/criar/` (POST)
3. **Sistema cria o pedido** → Redireciona para `/pedidos/{id}/pagamento/`
4. **Cliente escolhe PIX ou Cartão** → Preenche endereço
5. **Clica "Pagar"** → `/pedidos/{id}/processar/` (POST)
6. **Redireciona para MercadoPago** → Cliente paga
7. **MercadoPago redireciona para:**
   - ✅ `/pedidos/{id}/sucesso/` (Pagamento aprovado)
   - ❌ `/pedidos/{id}/erro/` (Pagamento recusado)
   - ⏳ `/pedidos/{id}/pendente/` (Pagamento pendente)

---

## 📝 Arquivos Criados/Modificados

### Models
- `pedidos/models.py` - Adicionados campos: `metodo_pagamento`, `mercadopago_id`

### Views
- `pedidos/views.py` - Adicionadas views: `pagamento()`, `processar_pagamento()`, `pagamento_sucesso()`, `pagamento_erro()`, `pagamento_pendente()`

### URLs
- `pedidos/urls.py` - Adicionadas rotas para as novas views

### Templates
- `templates/pedidos/pagamento.html` - Escolha de método de pagamento
- `templates/pedidos/sucesso.html` - Confirmação de pagamento
- `templates/pedidos/erro.html` - Erro no pagamento
- `templates/pedidos/pendente.html` - Pagamento pendente

### Configurações
- `.env` - Arquivo com variáveis de ambiente
- `use_vras/settings.py` - Configuração de MERCADOPAGO_ACCESS_TOKEN

---

## 🛠️ Próximos Passos

1. **Adicionar Webhook** (para receber notificações de pagamento)
2. **Email de Confirmação** (enviar email após pagamento)
3. **Admin Melhorado** (visualizar pagamentos no admin)
4. **Relatórios** (vendas, pagamentos pendentes, etc.)
5. **Integração com Logística** (rastreamento de pedidos)

---

## ⚠️ Notas Importantes

- O arquivo `.env` está no `.gitignore` (por segurança)
- Nunca compartilhe seu token de acesso
- Em produção, use o token PROD, não o TEST
- Configure os webhooks para receber notificações em tempo real

---

## 🆘 Suporte

Se tiver problemas:
1. Verifique se o token está correto em `.env`
2. Confira se o token é do tipo TEST (para desenvolvimento)
3. Veja a documentação: [https://www.mercadopago.com.br/developers](https://www.mercadopago.com.br/developers)

