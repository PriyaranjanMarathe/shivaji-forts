// Maharashtra Heritage Forts - JavaScript Functions

// Initialize page functionality
document.addEventListener('DOMContentLoaded', function() {
    // Add loading animations
    addLoadingAnimations();

    // Initialize tooltips
    initializeTooltips();

    // Add smooth scrolling
    addSmoothScrolling();

    // Initialize map loading indicators
    initializeMapLoading();
});

// Add loading animations to elements
function addLoadingAnimations() {
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
        card.classList.add('fadeInUp');
    });
}

// Initialize Bootstrap tooltips
function initializeTooltips() {
    if (typeof bootstrap !== 'undefined') {
        const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }
}

// Add smooth scrolling to anchor links
function addSmoothScrolling() {
    const links = document.querySelectorAll('a[href^="#"]');
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// Initialize map loading indicators
function initializeMapLoading() {
    const mapIframes = document.querySelectorAll('iframe[src*="map"]');
    mapIframes.forEach(iframe => {
        // Add loading spinner
        const spinner = createLoadingSpinner();
        iframe.parentNode.insertBefore(spinner, iframe);

        // Hide spinner when iframe loads
        iframe.addEventListener('load', function() {
            if (spinner && spinner.parentNode) {
                spinner.remove();
            }
        });

        // Fallback: remove spinner after 10 seconds
        setTimeout(() => {
            if (spinner && spinner.parentNode) {
                spinner.remove();
            }
        }, 10000);
    });
}

// Create loading spinner element
function createLoadingSpinner() {
    const spinnerContainer = document.createElement('div');
    spinnerContainer.className = 'text-center p-4 bg-light';
    spinnerContainer.innerHTML = `
        <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
        </div>
        <div class="mt-2">
            <small class="text-muted">Loading interactive map...</small>
        </div>
    `;
    return spinnerContainer;
}

// Utility function to format numbers
function formatNumber(num) {
    if (num >= 1000000) {
        return (num / 1000000).toFixed(1) + 'M';
    } else if (num >= 1000) {
        return (num / 1000).toFixed(1) + 'K';
    }
    return num.toString();
}

// Utility function to copy text to clipboard
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        showNotification('Copied to clipboard!', 'success');
    }, function(err) {
        console.error('Could not copy text: ', err);
        showNotification('Failed to copy', 'error');
    });
}

// Show notification toast
function showNotification(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    toast.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    toast.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;

    document.body.appendChild(toast);

    // Auto-remove after 3 seconds
    setTimeout(() => {
        if (toast && toast.parentNode) {
            toast.remove();
        }
    }, 3000);
}

// Debounce function for search inputs
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Check if element is in viewport
function isInViewport(element) {
    const rect = element.getBoundingClientRect();
    return (
        rect.top >= 0 &&
        rect.left >= 0 &&
        rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
        rect.right <= (window.innerWidth || document.documentElement.clientWidth)
    );
}

// Animate numbers counting up
function animateNumber(element, start, end, duration) {
    let startTime = null;
    const step = (currentTime) => {
        if (!startTime) startTime = currentTime;
        const progress = Math.min((currentTime - startTime) / duration, 1);
        const current = Math.floor(progress * (end - start) + start);
        element.textContent = formatNumber(current);
        if (progress < 1) {
            window.requestAnimationFrame(step);
        }
    };
    window.requestAnimationFrame(step);
}

// Initialize number animations when elements come into view
function initializeNumberAnimations() {
    const numberElements = document.querySelectorAll('[data-animate-number]');

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const element = entry.target;
                const endValue = parseInt(element.dataset.animateNumber) || parseInt(element.textContent);
                animateNumber(element, 0, endValue, 2000);
                observer.unobserve(element);
            }
        });
    });

    numberElements.forEach(element => {
        observer.observe(element);
    });
}

// Export functions for global use
window.fortsApp = {
    formatNumber,
    copyToClipboard,
    showNotification,
    debounce,
    isInViewport,
    animateNumber,
    initializeNumberAnimations
};

// Initialize number animations if elements exist
if (document.querySelectorAll('[data-animate-number]').length > 0) {
    window.addEventListener('load', initializeNumberAnimations);
}