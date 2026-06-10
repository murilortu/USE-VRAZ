// Carrinho — atualizar contador via AJAX
document.querySelectorAll('.btn-add-cart').forEach(btn => {
  btn.addEventListener('click', async function(e) {
    e.preventDefault();
    const produtoId = this.dataset.produtoId;
    const csrfToken = document.cookie
      .split('; ')
      .find(row => row.startsWith('csrftoken='))
      ?.split('=')[1];

    try {
      const response = await fetch(`/carrinho/adicionar/${produtoId}/`, {
        method: 'POST',
        headers: {
          'X-CSRFToken': csrfToken,
          'X-Requested-With': 'XMLHttpRequest',
        },
      });
      const data = await response.json();

      // Atualiza contador do carrinho
      const cartCount = document.querySelector('.cart-count');
      if (cartCount) {
        cartCount.textContent = data.total;
      } else {
        const cartIcon = document.querySelector('.nav-cart');
        if (cartIcon) {
          const span = document.createElement('span');
          span.className = 'cart-count';
          span.textContent = data.total;
          cartIcon.appendChild(span);
        }
      }

      // Mostra notificação
      showNotification(data.mensagem);
    } catch (err) {
      console.error('Erro ao adicionar ao carrinho:', err);
    }
  });
});

// Notificação toast
function showNotification(msg) {
  const toast = document.createElement('div');
  toast.style.cssText = `
    position: fixed; bottom: 32px; right: 32px;
    background: #0e0e0e; color: #fff;
    padding: 16px 24px; font-size: 13px;
    letter-spacing: .05em; z-index: 9999;
    animation: fadeIn .3s ease;
  `;
  toast.textContent = msg;
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), 3000);
}

// Animação fade
const style = document.createElement('style');
style.textContent = `
  @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
`;
document.head.appendChild(style);