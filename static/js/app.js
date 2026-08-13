document.addEventListener('DOMContentLoaded', () => {
    
    // --- Example Chips Functionality ---
    const textarea = document.getElementById('disaster-description');
    const charCountDisplay = document.getElementById('char-count');
    const chips = document.querySelectorAll('.chip');
    
    if (textarea && charCountDisplay) {
        // Character counter
        textarea.addEventListener('input', () => {
            const count = textarea.value.length;
            charCountDisplay.textContent = count;
            if (count < 20 && count > 0) {
                charCountDisplay.parentElement.style.color = 'var(--color-warning)';
            } else if (count >= 20) {
                charCountDisplay.parentElement.style.color = 'var(--color-success)';
            } else {
                charCountDisplay.parentElement.style.color = 'var(--color-text-muted)';
            }
        });

        // Chip click handler
        chips.forEach(chip => {
            chip.addEventListener('click', () => {
                const text = chip.getAttribute('data-text');
                textarea.value = text;
                // Trigger input event to update counter
                textarea.dispatchEvent(new Event('input'));
            });
        });
    }

    // --- Form Submission Handler ---
    const form = document.getElementById('analyze-form');
    const submitBtn = document.getElementById('submit-btn');
    
    if (form && submitBtn) {
        form.addEventListener('submit', (e) => {
            // Check validation
            if (textarea.value.length < 20) {
                e.preventDefault();
                alert('Please provide a more detailed description (at least 20 characters).');
                return;
            }
            
            // Show loading state
            const btnText = submitBtn.querySelector('.btn-text');
            const spinner = submitBtn.querySelector('.spinner');
            
            submitBtn.classList.add('loading');
            submitBtn.disabled = true;
            btnText.textContent = 'Analyzing...';
            spinner.classList.remove('hidden');
        });
    }

    // --- Flash Message Auto-dismiss ---
    const flashMessages = document.getElementById('flash-messages');
    if (flashMessages) {
        const alerts = flashMessages.querySelectorAll('.alert');
        alerts.forEach(alert => {
            setTimeout(() => {
                alert.style.opacity = '0';
                alert.style.transition = 'opacity 0.5s ease';
                setTimeout(() => alert.remove(), 500);
            }, 5000); // 5 seconds
        });
    }

    // --- Scroll Animations (Intersection Observer) ---
    const observerOptions = {
        root: null,
        rootMargin: '0px',
        threshold: 0.1
    };

    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                observer.unobserve(entry.target); // Run once
            }
        });
    }, observerOptions);

    const animatedElements = document.querySelectorAll('.animate-on-scroll');
    animatedElements.forEach(el => observer.observe(el));

    // --- Lazy Load Chart Images ---
    const chartObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                const src = img.getAttribute('data-src');
                if (src) {
                    img.src = src;
                    img.onload = () => {
                        img.classList.add('loaded');
                    };
                    observer.unobserve(img);
                }
            }
        });
    }, { threshold: 0.1, rootMargin: '50px' });

    const lazyImages = document.querySelectorAll('img.lazy-load');
    lazyImages.forEach(img => chartObserver.observe(img));
});
