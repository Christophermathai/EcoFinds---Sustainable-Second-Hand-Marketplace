document.addEventListener('DOMContentLoaded', () => {
    // Search Debounce
    const searchInput = document.querySelector('.search-form input[name="q"]');
    if (searchInput) {
        let debounceTimer;
        searchInput.addEventListener('input', () => {
            clearTimeout(debounceTimer);
            debounceTimer = setTimeout(() => {
                searchInput.form.submit();
            }, 500); // 500ms delay
        });
    }

    // Add to Cart via Fetch
    const addToCartForms = document.querySelectorAll('form[action*="/cart/add/"]');
    addToCartForms.forEach(form => {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();
            const url = form.action;
            const csrfToken = form.querySelector('input[name="csrfmiddlewaretoken"]').value;

            try {
                const response = await fetch(url, {
                    method: 'POST',
                    headers: {
                        'X-CSRFToken': csrfToken,
                        'X-Requested-With': 'XMLHttpRequest'
                    }
                });

                if (response.ok) {
                    // Maybe show a success message or update a cart icon
                    alert('Item added to cart!');
                } else {
                    alert('Failed to add item to cart.');
                }
            } catch (error) {
                console.error('Error:', error);
                alert('An error occurred.');
            }
        });
    });

    // Confirmation Modals
    const deleteButtons = document.querySelectorAll('.btn-danger');
    deleteButtons.forEach(button => {
        button.addEventListener('click', (e) => {
            if (!confirm('Are you sure you want to perform this action?')) {
                e.preventDefault();
            }
        });
    });
});