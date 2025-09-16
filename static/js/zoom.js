// Simple click-to-zoom modal for product images
document.addEventListener('click', function (e) {
    const target = e.target;
    // Open modal when clicking an element with 'zoomable' class
    if (target.matches('.zoomable')) {
        openImageModal(target.src || target.dataset.src);
    }
    // Close modal when clicking the overlay or close button
    if (target.matches('.image-modal') || target.matches('.image-modal .close-btn')) {
        closeImageModal();
    }
});

function openImageModal(src) {
    let modal = document.querySelector('.image-modal');
    if (!modal) {
        modal = document.createElement('div');
        modal.className = 'image-modal';
        modal.innerHTML = '<button class="close-btn" aria-label="Close">&times;</button><img src="" alt=""/>';
        document.body.appendChild(modal);
    }
    const img = modal.querySelector('img');
    img.src = src;
    modal.classList.add('open');
}

function closeImageModal() {
    const modal = document.querySelector('.image-modal');
    if (modal) {
        modal.classList.remove('open');
    }
}
