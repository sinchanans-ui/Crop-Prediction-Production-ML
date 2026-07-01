/**
 * Crop Prediction System - Multi-language JavaScript
 */

document.addEventListener('DOMContentLoaded', function() {
    console.log('Crop Prediction System loaded - Language:', document.documentElement.lang);
    
    // Initialize components
    initLanguageSwitcher();
    initFormValidation();
    initQuickFillButtons();
    initDashboardCharts();
    initRTLLayout();
    
    // Store current language
    const currentLang = document.documentElement.lang;
    localStorage.setItem('preferred_language', currentLang);
    
    // Show language loading indicator
    showLanguageInfo();
});

// Toggle mobile menu
document.addEventListener('DOMContentLoaded', function() {
    // Mobile menu toggle
    const mobileMenuBtn = document.getElementById('mobile-menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');
    
    if (mobileMenuBtn) {
        mobileMenuBtn.addEventListener('click', function() {
            mobileMenu.classList.toggle('hidden');
        });
    }
    
    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            if(targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            if(targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Dashboard charts initialization (if on dashboard page)
    if (document.getElementById('cropChart')) {
        initializeCharts();
    }
});

// Initialize charts for dashboard
function initializeCharts() {
    // This is a placeholder - you'll need to implement actual chart logic
    console.log('Charts would be initialized here');
}

// Home page specific functions

/**
 * Initialize home page animations and interactions
 */
function initHomePage() {
    // Start counter animations
    animateCounters();
    
    // Initialize intersection observer for scroll animations
    initScrollAnimations();
    
    // Update weather widget
    updateWeatherWidget();
    
    // Start weather updates
    setInterval(updateWeatherWidget, 30000);
    
    // Initialize quick prediction modal
    initQuickPrediction();
}

/**
 * Animate number counters
 */
function animateCounters() {
    const counters = document.querySelectorAll('.stat-number');
    counters.forEach(counter => {
        const target = parseInt(counter.getAttribute('data-count')) || 0;
        const duration = 2000; // 2 seconds
        const increment = target / (duration / 16); // 60fps
        
        let current = 0;
        const timer = setInterval(() => {
            current += increment;
            if (current >= target) {
                counter.textContent = target;
                clearInterval(timer);
            } else {
                counter.textContent = Math.floor(current);
            }
        }, 16);
    });
}

/**
 * Initialize scroll animations
 */
function initScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-fade-in');
            }
        });
    }, observerOptions);
    
    // Observe elements for animations
    document.querySelectorAll('.feature-card, .testimonial-card, .crop-card').forEach(el => {
        observer.observe(el);
    });
}

/**
 * Update weather widget with simulated data
 */
function updateWeatherWidget() {
    const locations = ['Punjab, India', 'Karnataka, India', 'Maharashtra, India'];
    const conditions = ['Sunny', 'Partly Cloudy', 'Light Rain'];
    
    // Get elements
    const locationEl = document.getElementById('weatherLocation');
    const tempEl = document.getElementById('weatherTemp');
    const conditionEl = document.getElementById('weatherCondition');
    const humidityEl = document.getElementById('weatherHumidity');
    const windEl = document.getElementById('weatherWind');
    const rainEl = document.getElementById('weatherRain');
    
    if (locationEl && tempEl && conditionEl && humidityEl && windEl && rainEl) {
        // Randomize weather data
        locationEl.textContent = locations[Math.floor(Math.random() * locations.length)];
        tempEl.textContent = `${20 + Math.floor(Math.random() * 15)}°C`;
        conditionEl.textContent = conditions[Math.floor(Math.random() * conditions.length)];
        humidityEl.textContent = `${50 + Math.floor(Math.random() * 30)}%`;
        windEl.textContent = `${5 + Math.floor(Math.random() * 15)} km/h`;
        rainEl.textContent = `${Math.floor(Math.random() * 5)}mm`;
    }
}

/**
 * Initialize quick prediction modal
 */
function initQuickPrediction() {
    const quickPredictBtn = document.querySelector('[data-bs-target="#quickPredictModal"]');
    if (quickPredictBtn) {
        quickPredictBtn.addEventListener('click', function() {
            // Reset form when modal opens
            document.getElementById('quickRegion').selectedIndex = 0;
            document.getElementById('quickSoil').selectedIndex = 0;
            document.getElementById('quickSeason').selectedIndex = 0;
        });
    }
}

/**
 * Quick predict function
 */
function quickPredict() {
    const region = document.getElementById('quickRegion').value;
    const soil = document.getElementById('quickSoil').value;
    const season = document.getElementById('quickSeason').value;
    
    if (!region || !soil || !season) {
        showToast('Please fill all fields', 'warning');
        return;
    }
    
    // Simulate prediction (in real app, this would be an API call)
    const recommendations = {
        'north-clay-kharif': 'Rice',
        'north-loam-rabi': 'Wheat',
        'south-sandy-kharif': 'Groundnut',
        'default': 'Maize'
    };
    
    const key = `${region}-${soil}-${season}`;
    const crop = recommendations[key] || recommendations['default'];
    
    // Show result in modal
    const modal = bootstrap.Modal.getInstance(document.getElementById('quickPredictModal'));
    const modalBody = modal._element.querySelector('.modal-body');
    
    modalBody.innerHTML = `
        <div class="text-center py-4">
            <div class="display-4 text-success mb-3">
                <i class="fas fa-check-circle"></i>
            </div>
            <h3>Recommended Crop</h3>
            <div class="display-2 text-success fw-bold my-4">${crop}</div>
            <p class="lead">Based on your inputs, this crop has the highest success probability</p>
            <div class="mt-4">
                <a href="/predict" class="btn btn-success btn-lg">
                    <i class="fas fa-calculator me-2"></i>
                    Get Detailed Analysis
                </a>
            </div>
        </div>
    `;
}

/**
 * Show crop details
 */
function showCropDetails(crop) {
    const details = {
        'Rice': 'Rice requires warm temperature (20-35°C), high humidity, and abundant water. Ideal for monsoon season.',
        'Wheat': 'Wheat grows in cool temperatures (15-25°C) with moderate rainfall. Best for winter cultivation.',
        'Maize': 'Maize needs warm climate, moderate rainfall, and fertile soil. Suitable for multiple seasons.'
    };
    
    const detail = details[crop] || 'Detailed information available in prediction results';
    
    // Use SweetAlert2 if available, otherwise use native alert
    if (typeof Swal !== 'undefined') {
        Swal.fire({
            title: crop,
            html: `
                <div class="text-start">
                    <p>${detail}</p>
                    <hr>
                    <h6>Optimal Conditions:</h6>
                    <ul>
                        <li>Temperature: 20-30°C</li>
                        <li>Rainfall: 150-300mm</li>
                        <li>Soil pH: 6.0-7.5</li>
                    </ul>
                </div>
            `,
            icon: 'info',
            confirmButtonText: 'OK'
        });
    } else {
        alert(`${crop}: ${detail}`);
    }
}

/**
 * Download app simulation
 */
function downloadApp() {
    if (typeof Swal !== 'undefined') {
        Swal.fire({
            title: 'Download Mobile App',
            html: `
                <div class="text-center">
                    <div class="mb-4">
                        <i class="fas fa-mobile-alt fa-4x text-primary"></i>
                    </div>
                    <p>Scan QR code to download app:</p>
                    <div class="mb-3">
                        <div style="width: 150px; height: 150px; background: #f8f9fa; margin: 0 auto; display: flex; align-items: center; justify-content: center;">
                            <i class="fas fa-qrcode fa-3x text-muted"></i>
                        </div>
                    </div>
                    <p class="text-muted">Available on Play Store and App Store</p>
                </div>
            `,
            showCancelButton: true,
            confirmButtonText: 'Send Download Link',
            cancelButtonText: 'Cancel'
        });
    } else {
        alert('Mobile app coming soon!');
    }
}

/**
 * Weather demo
 */
function showWeatherDemo() {
    showToast('Weather integration demo would show real-time weather data and crop-specific alerts', 'info');
}

// Update main initialization
document.addEventListener('DOMContentLoaded', function() {
    // Existing initialization...
    initHomePage(); // Add this line
    
    // Rest of your existing initialization...
});

/**
 * Initialize language switcher functionality
 */
function initLanguageSwitcher() {
    const langButtons = document.querySelectorAll('.language-switch');
    
    langButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            const lang = this.dataset.lang;
            const langName = this.dataset.name;
            
            // Show loading indicator
            showLanguageLoading(langName);
            
            // Store preference
            localStorage.setItem('preferred_language', lang);
            
            // The actual redirect happens via link href
        });
    });
    
    // Auto-select language from localStorage
    const savedLang = localStorage.getItem('preferred_language');
    if (savedLang && savedLang !== document.documentElement.lang) {
        console.log('Restoring preferred language:', savedLang);
    }
}

/**
 * Show language loading indicator
 */
function showLanguageLoading(langName) {
    // Create loading overlay
    const overlay = document.createElement('div');
    overlay.className = 'language-loading-overlay';
    overlay.innerHTML = `
        <div class="spinner-border text-success" role="status">
            <span class="visually-hidden">Loading...</span>
        </div>
        <p class="mt-2">Switching to ${langName}...</p>
    `;
    
    document.body.appendChild(overlay);
    
    // Remove after delay
    setTimeout(() => {
        if (overlay.parentNode) {
            overlay.remove();
        }
    }, 1500);
}

/**
 * Show current language information
 */
function showLanguageInfo() {
    const currentLang = document.documentElement.lang;
    const langDisplay = document.querySelector('.current-language-display');
    
    if (langDisplay) {
        const langNames = {
            'en': 'English',
            'kn': 'ಕನ್ನಡ',
            'hi': 'हिंदी',
            'ta': 'தமிழ்',
            'te': 'తెలుగు',
            'ml': 'മലയാളം',
            'bn': 'বাংলা',
            'es': 'Español',
            'fr': 'Français',
            'de': 'Deutsch',
            'it': 'Italiano',
            'pt': 'Português',
            'ru': 'Русский',
            'zh': '中文',
            'ja': '日本語',
            'ko': '한국어',
            'ar': 'العربية'
        };
        
        langDisplay.textContent = langNames[currentLang] || 'English';
    }
}

/**
 * Initialize form validation with i18n support
 */
function initFormValidation() {
    const forms = document.querySelectorAll('form.needs-validation');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!form.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
                
                // Show validation messages in current language
                showValidationErrors(form);
            }
            
            form.classList.add('was-validated');
        });
    });
}

/**
 * Show validation errors in current language
 */
function showValidationErrors(form) {
    const invalidFields = form.querySelectorAll(':invalid');
    const currentLang = document.documentElement.lang;
    
    // Error messages in different languages
    const errorMessages = {
        'en': 'Please fill in this field.',
        'kn': 'ದಯವಿಟ್ಟು ಈ ಫೀಲ್ಡ್ ತುಂಬಿಸಿ.',
        'hi': 'कृपया इस फ़ील्ड को भरें।',
        'es': 'Por favor, complete este campo.',
        'fr': 'Veuillez remplir ce champ.',
        'de': 'Bitte füllen Sie dieses Feld aus.'
    };
    
    invalidFields.forEach(field => {
        const message = errorMessages[currentLang] || errorMessages['en'];
        field.setCustomValidity(message);
        
        // Show error visually
        field.classList.add('is-invalid');
        
        // Add error message element
        let errorElement = field.parentNode.querySelector('.invalid-feedback');
        if (!errorElement) {
            errorElement = document.createElement('div');
            errorElement.className = 'invalid-feedback';
            field.parentNode.appendChild(errorElement);
        }
        errorElement.textContent = message;
    });
}

/**
 * Initialize quick fill buttons for common crops
 */
function initQuickFillButtons() {
    // Indian crop data
    const cropData = {
        'rice': {
            N: 90, P: 42, K: 43,
            temperature: 25.0,
            humidity: 82.0,
            ph: 6.5,
            rainfall: 220.0
        },
        'wheat': {
            N: 80, P: 50, K: 40,
            temperature: 20.0,
            humidity: 70.0,
            ph: 7.0,
            rainfall: 150.0
        },
        'maize': {
            N: 100, P: 45, K: 35,
            temperature: 28.0,
            humidity: 75.0,
            ph: 6.8,
            rainfall: 250.0
        },
        'sugarcane': {
            N: 120, P: 60, K: 50,
            temperature: 30.0,
            humidity: 80.0,
            ph: 7.5,
            rainfall: 300.0
        },
        'cotton': {
            N: 110, P: 55, K: 45,
            temperature: 32.0,
            humidity: 65.0,
            ph: 7.2,
            rainfall: 180.0
        }
    };
    
    // Attach event listeners
    document.querySelectorAll('.crop-fill-btn').forEach(button => {
        button.addEventListener('click', function() {
            const crop = this.dataset.crop;
            if (cropData[crop]) {
                fillFormWithData(cropData[crop]);
            }
        });
    });
}

/**
 * Fill form with crop data
 */
function fillFormWithData(data) {
    for (const [key, value] of Object.entries(data)) {
        const field = document.getElementById(key);
        if (field) {
            field.value = value;
        }
    }
    
    // Show success message
    showToast('Form filled with sample data!', 'success');
}

/**
 * Initialize RTL layout for Arabic and other RTL languages
 */
function initRTLLayout() {
    const rtlLanguages = ['ar', 'he', 'fa', 'ur'];
    const currentLang = document.documentElement.lang;
    
    if (rtlLanguages.includes(currentLang)) {
        // Apply RTL styles
        document.body.classList.add('rtl-layout');
        
        // Adjust Bootstrap classes
        document.querySelectorAll('.text-start').forEach(el => {
            el.classList.remove('text-start');
            el.classList.add('text-end');
        });
        
        document.querySelectorAll('.text-end').forEach(el => {
            el.classList.remove('text-end');
            el.classList.add('text-start');
        });
        
        document.querySelectorAll('.ms-auto').forEach(el => {
            el.classList.remove('ms-auto');
            el.classList.add('me-auto');
        });
        
        console.log('RTL layout applied for language:', currentLang);
    }
}

/**
 * Initialize dashboard charts with i18n support
 */
function initDashboardCharts() {
    if (!document.getElementById('cropChart') && !document.getElementById('trendChart')) {
        return;
    }
    
    // Load Chart.js dynamically
    const script = document.createElement('script');
    script.src = 'https://cdn.jsdelivr.net/npm/chart.js';
    script.onload = function() {
        createDashboardCharts();
    };
    document.head.appendChild(script);
}

/**
 * Create dashboard charts
 */
function createDashboardCharts() {
    // Crop Distribution Chart
    const cropCtx = document.getElementById('cropChart');
    if (cropCtx) {
        const cropChart = new Chart(cropCtx.getContext('2d'), {
            type: 'doughnut',
            data: {
                labels: ['Rice', 'Wheat', 'Maize', 'Cotton', 'Sugarcane', 'Others'],
                datasets: [{
                    data: [35, 25, 20, 15, 3, 2],
                    backgroundColor: [
                        '#28a745',
                        '#ffc107',
                        '#007bff',
                        '#dc3545',
                        '#6f42c1',
                        '#6c757d'
                    ]
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom'
                    },
                    title: {
                        display: true,
                        text: 'Crop Distribution'
                    }
                }
            }
        });
    }
    
    // Trend Chart
    const trendCtx = document.getElementById('trendChart');
    if (trendCtx) {
        const monthLabels = getMonthLabels();
        const trendChart = new Chart(trendCtx.getContext('2d'), {
            type: 'line',
            data: {
                labels: monthLabels,
                datasets: [{
                    label: 'Predictions',
                    data: [120, 135, 145, 165, 180, 195, 210, 225, 240, 255, 270, 285],
                    borderColor: '#007bff',
                    backgroundColor: 'rgba(0, 123, 255, 0.1)',
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                scales: {
                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: 'Number of Predictions'
                        }
                    }
                },
                plugins: {
                    title: {
                        display: true,
                        text: 'Monthly Predictions Trend'
                    }
                }
            }
        });
    }
}

/**
 * Get month labels based on current language
 */
function getMonthLabels() {
    const currentLang = document.documentElement.lang;
    
    const monthTranslations = {
        'en': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
        'kn': ['ಜನ', 'ಫೆಬ್ರ', 'ಮಾರ್ಚ್', 'ಏಪ್ರಿ', 'ಮೇ', 'ಜೂನ್', 'ಜುಲೈ', 'ಆಗ', 'ಸೆಪ್ಟೆಂ', 'ಅಕ್ಟೋ', 'ನವೆಂ', 'ಡಿಸೆಂ'],
        'hi': ['जन', 'फर', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितं', 'अक्टू', 'नवं', 'दिसं'],
        'es': ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic'],
        'fr': ['Jan', 'Fév', 'Mar', 'Avr', 'Mai', 'Jun', 'Jul', 'Aoû', 'Sep', 'Oct', 'Nov', 'Déc']
    };
    
    return monthTranslations[currentLang] || monthTranslations['en'];
}

/**
 * Show toast notification
 */
function showToast(message, type = 'info') {
    // Create toast container if it doesn't exist
    let toastContainer = document.getElementById('toast-container');
    if (!toastContainer) {
        toastContainer = document.createElement('div');
        toastContainer.id = 'toast-container';
        toastContainer.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            z-index: 9999;
        `;
        document.body.appendChild(toastContainer);
    }
    
    // Create toast
    const toast = document.createElement('div');
    toast.className = `alert alert-${type} alert-dismissible fade show`;
    toast.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    toastContainer.appendChild(toast);
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        toast.remove();
    }, 5000);
}

/**
 * Export data to CSV
 */
function exportToCSV(filename = 'crop_predictions.csv') {
    const table = document.querySelector('table');
    if (!table) {
        showToast('No data to export!', 'warning');
        return;
    }
    
    let csv = [];
    const rows = table.querySelectorAll('tr');
    
    rows.forEach(row => {
        const rowData = [];
        const cols = row.querySelectorAll('td, th');
        
        cols.forEach(col => {
            rowData.push(`"${col.textContent.trim()}"`);
        });
        
        csv.push(rowData.join(','));
    });
    
    const csvContent = csv.join('\n');
    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    
    if (navigator.msSaveBlob) {
        navigator.msSaveBlob(blob, filename);
    } else {
        const link = document.createElement('a');
        link.href = URL.createObjectURL(blob);
        link.download = filename;
        link.style.display = 'none';
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
    }
    
    showToast('Data exported successfully!', 'success');
}

/**
 * Print current page
 */
function printPage() {
    window.print();
}

// Add CSS for additional styles
const additionalStyles = `
    .language-loading-overlay {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(255, 255, 255, 0.9);
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        z-index: 9999;
    }
    
    .rtl-layout .form-control {
        text-align: right;
    }
    
    .rtl-layout .dropdown-menu {
        text-align: right;
    }
    
    .crop-fill-btn {
        margin: 2px;
    }
    
    @media print {
        .language-switcher,
        .navbar,
        .btn {
            display: none !important;
        }
    }
`;

const style = document.createElement('style');
style.textContent = additionalStyles;
document.head.appendChild(style);

// QR Code download functionality
function downloadQRCode() {
    try {
        // Create a temporary link element
        const link = document.createElement('a');
        
        // Set the URL to your QR code image
        link.href = '/static/images/qr-code.png';
        
        // Set the download filename
        link.download = 'CropPredictionApp_QRCode.png';
        
        // Append to body, click, and remove
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        
        // Show success message
        showToast('QR Code download started!', 'success');
        
    } catch (error) {
        console.error('Error downloading QR code:', error);
        showToast('Error downloading QR code. Please try again.', 'error');
    }
}

// Toast notification function
function showToast(message, type = 'info') {
    // Create toast element
    const toast = document.createElement('div');
    toast.className = `toast align-items-center text-white bg-${type === 'success' ? 'success' : 'danger'} border-0`;
    toast.setAttribute('role', 'alert');
    toast.setAttribute('aria-live', 'assertive');
    toast.setAttribute('aria-atomic', 'true');
    
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">
                ${message}
            </div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;
    
    // Add to container
    const container = document.getElementById('toastContainer') || createToastContainer();
    container.appendChild(toast);
    
    // Initialize and show toast
    const bsToast = new bootstrap.Toast(toast);
    bsToast.show();
    
    // Remove after hide
    toast.addEventListener('hidden.bs.toast', function () {
        toast.remove();
    });
}

// Create toast container if it doesn't exist
function createToastContainer() {
    const container = document.createElement('div');
    container.id = 'toastContainer';
    container.className = 'toast-container position-fixed bottom-0 end-0 p-3';
    container.style.zIndex = '9999';
    document.body.appendChild(container);
    return container;
}

// Initialize when document is ready
document.addEventListener('DOMContentLoaded', function() {
    // Add download event listener to all QR download buttons
    document.querySelectorAll('.download-qr-btn').forEach(button => {
        button.addEventListener('click', downloadQRCode);
    });
});
