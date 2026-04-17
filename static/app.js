const searchInput = document.getElementById("searchInput");
const productList = document.getElementById("productList");
const resultCount = document.getElementById("resultCount");
const emptyState = document.getElementById("emptyState");

let debounceTimer = null;

function formatMoney(value) {
    return new Intl.NumberFormat("de-DE", {
        style: "currency",
        currency: "EUR",
        maximumFractionDigits: 2
    }).format(value);
}

function renderProducts(products) {
    productList.innerHTML = "";

    products.forEach((product) => {
        const card = document.createElement("li");
        card.className = "product-card";

        card.innerHTML = `
            <div class="product-main">
                <p class="product-name">${product.product_name}</p>
                <p class="product-meta">${product.quantity} ${product.unit}</p>
                <p class="price-breakdown">
                    <span class="chip">Base ${formatMoney(product.price)}</span>
                    <span class="chip">Pfand ${formatMoney(product.pfand)}</span>
                    <span class="chip">Total ${formatMoney(product.total_price)}</span>
                </p>
            </div>
            <p class="price"><span class="price-label">Final Price</span>${formatMoney(product.total_price)}</p>
        `;

        productList.appendChild(card);
    });
}

async function fetchProducts(prefix = "") {
    try {
        const response = await fetch(`/api/search?q=${encodeURIComponent(prefix)}`);
        const data = await response.json();
        renderProducts(data.products);

        resultCount.textContent = `${data.count} products found`;
        emptyState.classList.toggle("hidden", data.count > 0);
    } catch (error) {
        resultCount.textContent = "Unable to load products.";
        emptyState.classList.remove("hidden");
        emptyState.textContent = "Something went wrong. Please try again.";
    }
}

searchInput.addEventListener("input", () => {
    const query = searchInput.value.trim();

    clearTimeout(debounceTimer);
    debounceTimer = setTimeout(() => {
        fetchProducts(query);
    }, 120);
});

fetchProducts();
