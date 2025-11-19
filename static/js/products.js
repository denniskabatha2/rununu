// Products filtering and comparison

let compareList = [];

// Filter products
document.addEventListener('DOMContentLoaded', function() {
    const brandFilters = document.querySelectorAll('.brand-filter');
    const priceRange = document.getElementById('priceRange');
    const has5G = document.getElementById('has5G');
    
    if (brandFilters) {
        brandFilters.forEach(filter => {
            filter.addEventListener('change', applyFilters);
        });
    }
    
    if (priceRange) {
        priceRange.addEventListener('input', function() {
            const formattedPrice = parseInt(this.value).toLocaleString();
            document.getElementById('priceValue').textContent = 'KES ' + formattedPrice + '+';
            applyFilters();
        });
    }
    
    if (has5G) {
        has5G.addEventListener('change', applyFilters);
    }
    
    // Add to compare buttons
    document.querySelectorAll('.add-to-compare').forEach(btn => {
        btn.addEventListener('click', function() {
            const productId = this.dataset.productId;
            toggleCompare(productId);
        });
    });
});

function applyFilters() {
    const brand = document.querySelector('.brand-filter:checked')?.value || '';
    const maxPrice = document.getElementById('priceRange')?.value || 200000;
    const has5G = document.getElementById('has5G')?.checked || false;
    
    let url = '/api/products?';
    if (brand) url += `brand=${brand}&`;
    if (maxPrice < 200000) url += `max_price=${maxPrice}&`;
    if (has5G) url += `5g=true&`;
    
    fetch(url)
        .then(response => response.json())
        .then(products => {
            displayProducts(products);
        });
}

function displayProducts(products) {
    const grid = document.getElementById('productsGrid');
    if (!grid) return;
    
    grid.innerHTML = '';
    
    products.forEach(product => {
        const col = document.createElement('div');
        col.className = 'col-md-4 mb-4 product-item';
        col.innerHTML = `
            <div class="card h-100 product-card">
                <img src="${product.image_url || 'https://via.placeholder.com/300x400?text=' + product.model}" 
                     class="card-img-top" alt="${product.model}">
                <div class="card-body">
                    <span class="badge bg-secondary mb-2">${product.brand}</span>
                    <h5 class="card-title">${product.model}</h5>
                    <p class="text-primary fw-bold fs-5">KES ${Math.round(product.price).toLocaleString()}</p>
                    <div class="d-flex gap-2">
                        <a href="/product/${product.id}" class="btn btn-primary flex-fill">View</a>
                        <button class="btn btn-outline-primary add-to-compare" data-product-id="${product.id}">
                            <i class="bi bi-plus-circle"></i>
                        </button>
                    </div>
                </div>
            </div>
        `;
        grid.appendChild(col);
    });
}

function toggleCompare(productId) {
    const index = compareList.indexOf(productId);
    
    if (index > -1) {
        compareList.splice(index, 1);
    } else {
        if (compareList.length >= 3) {
            alert('You can compare up to 3 products at a time.');
            return;
        }
        compareList.push(productId);
    }
    
    updateCompareButton();
}

function updateCompareButton() {
    let compareBtn = document.getElementById('compareButton');
    
    if (compareList.length > 0) {
        if (!compareBtn) {
            compareBtn = document.createElement('a');
            compareBtn.id = 'compareButton';
            compareBtn.className = 'btn btn-primary position-fixed bottom-0 end-0 m-3';
            compareBtn.style.zIndex = '1000';
            document.body.appendChild(compareBtn);
        }
        
        const ids = compareList.join(',');
        compareBtn.href = `/compare?ids=${ids}`;
        compareBtn.innerHTML = `<i class="bi bi-arrow-left-right"></i> Compare (${compareList.length})`;
    } else if (compareBtn) {
        compareBtn.remove();
    }
}
