// Rasm topilmasa, standart rasmni ko'rsatish
document.addEventListener('DOMContentLoaded', function () {
    const images = document.querySelectorAll('img[data-fallback]');
    images.forEach(function (img) {
        img.addEventListener('error', function () {
            img.src = img.dataset.fallback;
        });
    });

    // Product kartochkalariga bosilganda sahifaga o'tish
    const cards = document.querySelectorAll('.product-card');
    cards.forEach(function (card) {
        const link = card.querySelector('a');
        if (link) {
            card.addEventListener('click', function () {
                window.location.href = link.getAttribute('href');
            });
        }
    });
});