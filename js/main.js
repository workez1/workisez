// ============================================================
// workisez.com - Main JavaScript
// ============================================================

document.addEventListener('DOMContentLoaded', function() {
    console.log('🔵 workisez loaded successfully');
    
    // ---------- SMOOTH SCROLL (internal links) ----------
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const target = document.querySelector(targetId);
            if (target) {
                e.preventDefault();
                const headerOffset = 80;
                const elementPosition = target.getBoundingClientRect().top;
                const offsetPosition = elementPosition + window.pageYOffset - headerOffset;
                
                window.scrollTo({
                    top: offsetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });

    // ---------- ACTIVE SUB-NAV HIGHLIGHT ----------
    const sections = document.querySelectorAll('.milestone-section');
    const navLinks = document.querySelectorAll('.sub-nav ul li a');

    if (sections.length > 0 && navLinks.length > 0) {
        window.addEventListener('scroll', function() {
            let current = '';
            const scrollPos = window.scrollY + 100;

            sections.forEach(section => {
                const sectionTop = section.offsetTop;
                const sectionHeight = section.offsetHeight;
                if (scrollPos >= sectionTop && scrollPos < sectionTop + sectionHeight) {
                    current = section.getAttribute('id');
                }
            });

            navLinks.forEach(link => {
                link.classList.remove('active');
                if (link.getAttribute('href') === '#' + current) {
                    link.classList.add('active');
                }
            });
        });
    }

    // ---------- DYNAMIC YEAR IN FOOTER ----------
    const yearElement = document.querySelector('footer .year');
    if (yearElement) {
        yearElement.textContent = new Date().getFullYear();
    }

    // ---------- SCROLL TO TOP ----------
    const backToTop = document.querySelector('.back-to-top a');
    if (backToTop) {
        backToTop.addEventListener('click', function(e) {
            e.preventDefault();
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    }

    console.log('✅ workisez initialized');
});