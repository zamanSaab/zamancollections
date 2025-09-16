// Simple product slider with thumbnails and keyboard support
document.addEventListener('DOMContentLoaded', function() {
    const sliderMain = document.querySelector('.slider-main');
    if (!sliderMain) return;

    const slides = Array.from(sliderMain.querySelectorAll('.slide'));
    const thumbs = Array.from(document.querySelectorAll('.slider-thumbs .thumb'));
    let current = slides.findIndex(s => s.getAttribute('aria-hidden') === 'false');
    if (current < 0) current = 0;

    function goTo(index) {
        index = (index + slides.length) % slides.length;
        slides.forEach((s, i) => {
            s.setAttribute('aria-hidden', i === index ? 'false' : 'true');
            s.style.transform = `translateX(${(i - index) * 100}%)`;
            s.style.transition = 'transform 0.45s cubic-bezier(.2,.8,.2,1)';
        });
        thumbs.forEach((t, i) => t.classList.toggle('active', i === index));
        current = index;
    }

    // initialize positions
    slides.forEach((s, i) => {
        s.style.position = 'absolute';
        s.style.top = '0';
        s.style.left = '0';
        s.style.width = '100%';
        s.style.transform = `translateX(${(i - current) * 100}%)`;
    });

    const prevBtn = document.querySelector('.slider-prev');
    const nextBtn = document.querySelector('.slider-next');

    prevBtn && prevBtn.addEventListener('click', () => goTo(current - 1));
    nextBtn && nextBtn.addEventListener('click', () => goTo(current + 1));

    thumbs.forEach(t => {
        t.addEventListener('click', () => {
            const idx = parseInt(t.getAttribute('data-index')) || 0;
            goTo(idx);
        });
    });

    // Keyboard navigation
    document.addEventListener('keydown', (e) => {
        if (e.key === 'ArrowLeft') goTo(current - 1);
        if (e.key === 'ArrowRight') goTo(current + 1);
    });

    // Make images inside slides zoomable (they already have class zoomable; zoom.js will handle them)
});
