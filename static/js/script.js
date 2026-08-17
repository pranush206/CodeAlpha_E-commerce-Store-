/**
 * ShopEase E-Commerce Frontend Interactive Script
 */

document.addEventListener('DOMContentLoaded', () => {
  initMobileMenu();
  initToastContainer();
  initAddToCartAJAX();
  initQuantityControls();
  initCheckoutValidation();
});

/**
 * Get Django CSRF Token from cookie
 */
function getCookie(name) {
  let cookieValue = null;
  if (document.cookie && document.cookie !== '') {
    const cookies = document.cookie.split(';');
    for (let i = 0; i < cookies.length; i++) {
      const cookie = cookies[i].trim();
      if (cookie.substring(0, name.length + 1) === (name + '=')) {
        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
        break;
      }
    }
  }
  return cookieValue;
}

/**
 * Mobile Navigation Drawer Toggle
 */
function initMobileMenu() {
  const hamburgerBtn = document.getElementById('hamburgerBtn');
  const mobileNav = document.getElementById('mobileNav');

  if (hamburgerBtn && mobileNav) {
    hamburgerBtn.addEventListener('click', () => {
      mobileNav.classList.toggle('open');
    });
  }
}

/**
 * Toast Notification Helper
 */
function initToastContainer() {
  if (!document.getElementById('toastContainer')) {
    const container = document.createElement('div');
    container.id = 'toastContainer';
    container.className = 'toast-container';
    document.body.appendChild(container);
  }
}

function showToast(message, icon = '✓') {
  const container = document.getElementById('toastContainer');
  if (!container) return;

  const toast = document.createElement('div');
  toast.className = 'toast';
  toast.innerHTML = `
    <span style="font-size: 1.1rem; color: #60a5fa;">${icon}</span>
    <span>${message}</span>
  `;

  container.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(10px)';
    toast.style.transition = 'all 0.3s ease';
    setTimeout(() => toast.remove(), 300);
  }, 3500);
}

/**
 * AJAX Add to Cart
 */
function initAddToCartAJAX() {
  document.addEventListener('click', async (e) => {
    const btn = e.target.closest('.ajax-add-cart');
    if (!btn) return;

    e.preventDefault();
    const productId = btn.dataset.productId;
    const qtyInput = document.getElementById(`qty-input-${productId}`) || document.getElementById('productQtyInput');
    const quantity = qtyInput ? qtyInput.value : 1;

    const csrftoken = getCookie('csrftoken');
    const formData = new FormData();
    formData.append('quantity', quantity);

    try {
      btn.disabled = true;
      const response = await fetch(`/cart/add/${productId}/`, {
        method: 'POST',
        headers: {
          'X-CSRFToken': csrftoken,
          'X-Requested-With': 'XMLHttpRequest'
        },
        body: formData
      });

      if (response.ok) {
        const data = await response.json();
        if (data.status === 'success') {
          updateCartBadge(data.cart_count);
          showToast(data.message, '✓');
        }
      }
    } catch (err) {
      console.error('Error adding to cart:', err);
    } finally {
      btn.disabled = false;
    }
  });
}

/**
 * Update Cart Badge counter in Header
 */
function updateCartBadge(count) {
  const badge = document.getElementById('cartBadgeCount');
  if (badge) {
    badge.textContent = count;
  }
}

/**
 * Quantity Selector Controls (+ / -)
 */
function initQuantityControls() {
  document.addEventListener('click', async (e) => {
    const decBtn = e.target.closest('.btn-qty-dec');
    const incBtn = e.target.closest('.btn-qty-inc');

    if (decBtn) {
      const input = decBtn.parentNode.querySelector('.qty-input');
      if (input && parseInt(input.value) > 1) {
        input.value = parseInt(input.value) - 1;
        triggerCartUpdateIfCartPage(input);
      }
    }

    if (incBtn) {
      const input = incBtn.parentNode.querySelector('.qty-input');
      if (input) {
        input.value = parseInt(input.value) + 1;
        triggerCartUpdateIfCartPage(input);
      }
    }
  });

  // Handle direct input change on cart page
  document.addEventListener('change', (e) => {
    if (e.target.classList.contains('cart-qty-input')) {
      triggerCartUpdateIfCartPage(e.target);
    }
  });
}

/**
 * Trigger Cart Quantity AJAX update on Cart page
 */
async function triggerCartUpdateIfCartPage(input) {
  if (!input.classList.contains('cart-qty-input')) return;

  const productId = input.dataset.productId;
  const quantity = input.value;
  const csrftoken = getCookie('csrftoken');

  const formData = new FormData();
  formData.append('quantity', quantity);

  try {
    const response = await fetch(`/cart/update/${productId}/`, {
      method: 'POST',
      headers: {
        'X-CSRFToken': csrftoken,
        'X-Requested-With': 'XMLHttpRequest'
      },
      body: formData
    });

    if (response.ok) {
      const data = await response.json();
      if (data.status === 'success') {
        updateCartBadge(data.cart_count);
        
        // Update item line total
        const lineTotalEl = document.getElementById(`item-total-${productId}`);
        if (lineTotalEl) lineTotalEl.textContent = `$${data.item_total}`;

        // Update order summary values
        const subtotalEl = document.getElementById('cartSubtotal');
        if (subtotalEl) subtotalEl.textContent = `$${data.subtotal}`;

        const shippingEl = document.getElementById('cartShipping');
        if (shippingEl) shippingEl.textContent = parseFloat(data.shipping_cost) === 0 ? 'FREE' : `$${data.shipping_cost}`;

        const grandTotalEl = document.getElementById('cartGrandTotal');
        if (grandTotalEl) grandTotalEl.textContent = `$${data.grand_total}`;

        if (data.cart_count === 0) {
          window.location.reload();
        }
      }
    }
  } catch (err) {
    console.error('Error updating cart quantity:', err);
  }
}

/**
 * Checkout Form Client-side Validation
 */
function initCheckoutValidation() {
  const form = document.getElementById('checkoutForm');
  if (!form) return;

  form.addEventListener('submit', (e) => {
    let valid = true;
    const requiredInputs = form.querySelectorAll('[required]');

    requiredInputs.forEach(input => {
      const errorMsg = input.parentNode.querySelector('.form-error');
      if (!input.value.trim()) {
        valid = false;
        input.style.borderColor = 'var(--badge-discount)';
        if (errorMsg) errorMsg.textContent = 'This field is required.';
      } else {
        input.style.borderColor = 'var(--border-color)';
        if (errorMsg) errorMsg.textContent = '';
      }
    });

    // Basic email check
    const emailInput = document.getElementById('email');
    if (emailInput && emailInput.value.trim()) {
      const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
      if (!emailPattern.test(emailInput.value.trim())) {
        valid = false;
        emailInput.style.borderColor = 'var(--badge-discount)';
        const errorMsg = emailInput.parentNode.querySelector('.form-error');
        if (errorMsg) errorMsg.textContent = 'Please enter a valid email address.';
      }
    }

    if (!valid) {
      e.preventDefault();
      showToast('Please fix the errors before placing your order.', '⚠️');
    }
  });
}
