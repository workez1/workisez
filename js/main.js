// workisez - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    console.log('workisez loaded');
    
    // Smooth scroll for navigation links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
    
    // Dynamic year in footer
    const yearSpan = document.querySelector('footer .year');
    if (yearSpan) {
        yearSpan.textContent = new Date().getFullYear();
    }
    
    // Language toggle (placeholder)
    const langToggle = document.getElementById('lang-toggle');
    if (langToggle) {
        langToggle.addEventListener('click', function() {
            alert('Language toggle coming soon. English only for now.');
        });
    }
});

// Load data from JSON file (for dynamic content)
async function loadSiteData() {
    try {
        const response = await fetch('content/site_data.json');
        const data = await response.json();
        console.log('Site data loaded:', data);
        return data;
    } catch (error) {
        console.error('Error loading site data:', error);
        return null;
    }
}