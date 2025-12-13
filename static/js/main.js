/* ========================================
   CALISTO COFFEE SHOP - MAIN JAVASCRIPT
   ======================================== */

document.addEventListener('DOMContentLoaded', function() {
    // Cache DOM elements
    const heroVideo = document.getElementById('heroVideo');
    const muteBtn = document.getElementById('videoMuteBtn');
    const hamburger = document.querySelector('.hamburger');
    const navMenu = document.querySelector('.nav-menu');
    const dateInput = document.querySelector('input[name="date"]');
    
    // Hero video mute/unmute button
    if (heroVideo && muteBtn) {
        muteBtn.addEventListener('click', function() {
            const isMuted = heroVideo.muted;
            heroVideo.muted = !isMuted;
            muteBtn.classList.toggle('unmuted');
            muteBtn.title = isMuted ? 'Mute video' : 'Unmute video';
            muteBtn.innerHTML = `<i class="fas fa-volume-${isMuted ? 'up' : 'mute'}"></i>`;
        });
    }

    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            const target = document.querySelector(href);
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // Auto-hide alerts after 5 seconds
    document.querySelectorAll('.alert').forEach(alert => {
        setTimeout(() => {
            alert.classList.add('hidden');
        }, 5000);
    });

    // Add active class to current nav link
    const currentPage = window.location.pathname;
    document.querySelectorAll('.nav-link').forEach(link => {
        if (link.getAttribute('href') === currentPage) {
            link.classList.add('active');
        }
    });

    // Form validation
    document.querySelectorAll('.form').forEach(form => {
        form.addEventListener('submit', function(e) {
            let isValid = true;
            this.querySelectorAll('input[required], textarea[required]').forEach(input => {
                if (!input.value.trim()) {
                    isValid = false;
                    input.classList.add('is-invalid');
                } else {
                    input.classList.remove('is-invalid');
                }
            });
            if (!isValid) e.preventDefault();
        });
    });

    // Make favorite button interactive using event delegation
    document.addEventListener('click', function(e) {
        if (e.target.closest('.btn-icon')) {
            e.target.closest('.btn-icon').classList.toggle('active');
        }
    });

    // Initialize card animations with Intersection Observer
    if ('IntersectionObserver' in window) {
        const observerOptions = {
            threshold: 0.05,
            rootMargin: '0px 0px -50px 0px'
        };

        const observer = new IntersectionObserver(function(entries) {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                }
            });
        }, observerOptions);

        document.querySelectorAll('.menu-card, .benefit-card, .value-card').forEach(card => {
            card.classList.add('fade-in');
            observer.observe(card);
        });
    }

    // Mobile menu toggle
    if (hamburger) {
        hamburger.addEventListener('click', function() {
            navMenu.classList.toggle('active');
            hamburger.classList.toggle('active');
        });
        
        // Close menu when a link is clicked
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', function() {
                navMenu.classList.remove('active');
                hamburger.classList.remove('active');
            });
        });
    }

    // Date input - set minimum date to today
    if (dateInput) {
        dateInput.setAttribute('min', new Date().toISOString().split('T')[0]);
    }
});

// Utility function to format currency
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

// Utility function to format date
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return new Date(dateString).toLocaleDateString(undefined, options);
}