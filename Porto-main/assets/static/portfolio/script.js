// =========================================================
// BACKGROUND MUSIC PLAYER
// =========================================================
const bgMusic = document.getElementById('bgMusic');
const musicToggleBtn = document.getElementById('musicToggleBtn');
const musicIcon = document.getElementById('musicIcon');

let isMuted = true;

if (bgMusic) {
    bgMusic.volume = 0.3;
    bgMusic.muted = true;

    window.addEventListener('load', () => {
        const playPromise = bgMusic.play();
        if (playPromise !== undefined) {
            playPromise.catch(() => {
                document.body.addEventListener(
                    'click',
                    () => {
                        bgMusic.play().catch(() => {});
                    },
                    { once: true }
                );
            });
        }
    });
}

if (musicToggleBtn && bgMusic && musicIcon) {
    musicToggleBtn.addEventListener('click', () => {
        if (isMuted) {
            bgMusic.muted = false;
            bgMusic.play().catch(() => {});
            musicIcon.classList.remove('fa-volume-mute');
            musicIcon.classList.add('fa-volume-up');
            musicToggleBtn.classList.remove('muted');
        } else {
            bgMusic.muted = true;
            musicIcon.classList.remove('fa-volume-up');
            musicIcon.classList.add('fa-volume-mute');
            musicToggleBtn.classList.add('muted');
        }
        isMuted = !isMuted;
    });
}

// =========================================================
// LOADING SCREEN & HERO ENTRANCE ANIMATIONS
// =========================================================
let heroAnimated = false;

function runHeroAnimations() {
    if (heroAnimated || typeof gsap === 'undefined') return;
    heroAnimated = true;

    const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });

    tl.from('.navbar', {
        y: -24,
        opacity: 0,
        duration: 0.65,
        clearProps: 'transform,opacity',
    })
        .from(
            '.hero-eyebrow',
            {
                y: 18,
                opacity: 0,
                duration: 0.5,
                clearProps: 'transform,opacity',
            },
            '-=0.35'
        )
        .from(
            '.hero-name-first, .hero-name-last',
            {
                y: 32,
                opacity: 0,
                duration: 0.65,
                stagger: 0.12,
                clearProps: 'transform,opacity',
            },
            '-=0.3'
        )
        .from(
            '.hero-edu-badge',
            {
                y: 18,
                opacity: 0,
                duration: 0.5,
                clearProps: 'transform,opacity',
            },
            '-=0.35'
        )
        .from(
            '.hero-description',
            {
                y: 18,
                opacity: 0,
                duration: 0.55,
                clearProps: 'transform,opacity',
            },
            '-=0.35'
        )
        .from(
            '.hero-buttons .hero-btn',
            {
                y: 18,
                opacity: 0,
                duration: 0.5,
                stagger: 0.1,
                clearProps: 'transform,opacity',
            },
            '-=0.35'
        )
        .from(
            '.portrait-circle',
            {
                scale: 0.82,
                opacity: 0,
                duration: 0.7,
                ease: 'back.out(1.4)',
                clearProps: 'transform,opacity',
            },
            '-=0.65'
        )
        .from(
            '.hero-portrait-img',
            {
                y: 40,
                opacity: 0,
                duration: 0.75,
                clearProps: 'transform,opacity',
            },
            '-=0.5'
        )
        .from(
            '.service-pill',
            {
                y: 26,
                opacity: 0,
                duration: 0.55,
                stagger: 0.08,
                clearProps: 'transform,opacity',
            },
            '-=0.4'
        )
        .from(
            '.scroll-indicator',
            {
                y: 12,
                opacity: 0,
                duration: 0.45,
                clearProps: 'transform,opacity',
            },
            '-=0.2'
        );
}

function dismissLoadingScreen() {
    const loadingScreen = document.querySelector('.loading-screen');
    if (!loadingScreen || loadingScreen.dataset.dismissed === '1') return;
    loadingScreen.dataset.dismissed = '1';
    loadingScreen.classList.add('hidden');
    runHeroAnimations();
    setTimeout(() => {
        loadingScreen.style.display = 'none';
    }, 450);
}

window.addEventListener('load', () => {
    setTimeout(dismissLoadingScreen, 550);
});

setTimeout(dismissLoadingScreen, 2200);

// =========================================================
// GSAP SCROLL ANIMATIONS & BLUR TEXT
// =========================================================
if (typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined') {
    gsap.registerPlugin(ScrollTrigger);
}

function blurTextAnimation() {
    const heading = document.getElementById('splitTextHeading');
    if (!heading || typeof gsap === 'undefined') return;
    const text = heading.textContent.trim();
    heading.innerHTML = '';
    heading.style.display = 'flex';
    heading.style.flexWrap = 'wrap';

    const words = text.split(/\s+/);
    words.forEach((word) => {
        const span = document.createElement('span');
        span.className = 'blur-word';
        span.textContent = word;
        span.style.display = 'inline-block';
        span.style.marginRight = '0.32em';
        heading.appendChild(span);
    });

    gsap.fromTo(
        '.blur-word',
        {
            filter: 'blur(8px)',
            opacity: 0,
            y: 18,
        },
        {
            filter: 'blur(0px)',
            opacity: 1,
            y: 0,
            duration: 0.6,
            ease: 'power3.out',
            stagger: 0.09,
            scrollTrigger: {
                trigger: '#splitTextHeading',
                start: 'top 85%',
                once: true,
            },
        }
    );
}

function initScrollRevealAnimations() {
    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') return;

    const revealGroups = [
        { trigger: '#about', items: '.about-image-frame, .about-stats .stat', stagger: 0.1 },
        { trigger: '#skills-education', items: '.skills-box, .education-box', stagger: 0.15 },
        { trigger: '#portfolio', items: '.portfolio-item', stagger: 0.12 },
        { trigger: '#blog', items: '.blog-item', stagger: 0.14 },
    ];

    revealGroups.forEach(({ trigger, items, stagger }) => {
        const elements = document.querySelectorAll(items);
        if (!elements.length) return;
        gsap.from(elements, {
            y: 28,
            opacity: 0,
            duration: 0.65,
            stagger,
            ease: 'power3.out',
            clearProps: 'transform,opacity',
            scrollTrigger: {
                trigger,
                start: 'top 80%',
                once: true,
            },
        });
    });
}

document.addEventListener('DOMContentLoaded', () => {
    blurTextAnimation();
    initScrollRevealAnimations();
});

// =========================================================
// SUBTLE PARALLAX ON HERO PORTRAIT & DOT GRID
// =========================================================
const heroSection = document.querySelector('.hero');
const portraitStage = document.getElementById('portraitStage');
const dotGrid = document.querySelector('.hero-dot-grid');

if (heroSection && window.matchMedia('(pointer: fine)').matches) {
    heroSection.addEventListener('mousemove', (e) => {
        const rect = heroSection.getBoundingClientRect();
        const relX = (e.clientX - rect.left) / rect.width - 0.5;
        const relY = (e.clientY - rect.top) / rect.height - 0.5;

        if (portraitStage) {
            portraitStage.style.transform = `translate3d(${relX * 14}px, ${relY * 10}px, 0)`;
        }
        if (dotGrid) {
            dotGrid.style.transform = `translate3d(${relX * -18}px, ${relY * -14}px, 0)`;
        }
    });

    heroSection.addEventListener('mouseleave', () => {
        if (portraitStage) portraitStage.style.transform = 'translate3d(0, 0, 0)';
        if (dotGrid) dotGrid.style.transform = 'translate3d(0, 0, 0)';
    });
}

// =========================================================
// MOBILE NAVIGATION & HEADER SCROLLSPY
// =========================================================
const hamburger = document.querySelector('.hamburger');
const navMenu = document.querySelector('.nav-menu');
const headerEl = document.querySelector('.header');
const navLinks = document.querySelectorAll('.nav-link');

if (hamburger && navMenu) {
    hamburger.addEventListener('click', () => {
        const isOpen = navMenu.classList.toggle('active');
        hamburger.classList.toggle('is-open', isOpen);
        hamburger.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    });
}

navLinks.forEach((link) => {
    link.addEventListener('click', () => {
        if (navMenu) navMenu.classList.remove('active');
        if (hamburger) {
            hamburger.classList.remove('is-open');
            hamburger.setAttribute('aria-expanded', 'false');
        }
    });
});

function updateActiveNavOnScroll() {
    if (headerEl) {
        headerEl.classList.toggle('scrolled', window.scrollY > 40);
    }

    const scrollPosition = window.scrollY + 140;
    let activeSectionId = null;

    navLinks.forEach((link) => {
        const href = link.getAttribute('href');
        if (!href || !href.startsWith('#')) return;
        const section = document.querySelector(href);
        if (!section) return;
        const top = section.offsetTop;
        const bottom = top + section.offsetHeight;
        if (scrollPosition >= top && scrollPosition < bottom) {
            activeSectionId = href;
        }
    });

    if (activeSectionId) {
        navLinks.forEach((link) => {
            link.classList.toggle('active', link.getAttribute('href') === activeSectionId);
        });
    }
}

window.addEventListener('scroll', updateActiveNavOnScroll, { passive: true });
updateActiveNavOnScroll();

// Smooth scroll with offset for fixed floating navbar
document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener('click', function (e) {
        const href = this.getAttribute('href');
        if (!href || href === '#') return;
        const target = document.querySelector(href);
        if (target) {
            e.preventDefault();
            const offset = 88;
            window.scrollTo({
                top: Math.max(0, target.offsetTop - offset),
                behavior: 'smooth',
            });
        }
    });
});

// =========================================================
// PORTFOLIO FILTER & DETAIL MODAL
// =========================================================
const portfolioFilterButtons = document.querySelectorAll('.portfolio-filter-btn');
const portfolioItems = document.querySelectorAll('.portfolio-item');

portfolioFilterButtons.forEach((button) => {
    button.addEventListener('click', () => {
        portfolioFilterButtons.forEach((btn) => btn.classList.remove('active'));
        button.classList.add('active');

        const filterValue = button.getAttribute('data-portfolio-filter');

        portfolioItems.forEach((item) => {
            const match =
                filterValue === 'all' ||
                item.getAttribute('data-portfolio-category') === filterValue;

            if (match) {
                item.style.display = 'block';
                requestAnimationFrame(() => {
                    item.style.opacity = '1';
                    item.style.transform = 'scale(1)';
                });
            } else {
                item.style.opacity = '0';
                item.style.transform = 'scale(0.92)';
                setTimeout(() => {
                    item.style.display = 'none';
                }, 260);
            }
        });
    });
});

function getPortfolioDataMap() {
    const el = document.getElementById('portfolioModalData');
    if (!el) return {};
    try {
        return JSON.parse(el.textContent || '{}');
    } catch {
        return {};
    }
}

function openPortfolioDetail(id) {
    const dataMap = getPortfolioDataMap();
    const data = dataMap[String(id)];
    const modal = document.getElementById('detailModal');
    if (!data || !modal) return;

    document.getElementById('detailBadge').textContent = data.badge || '';
    const detailImg = document.getElementById('detailImage');
    if (data.image) {
        detailImg.src = data.image;
        detailImg.style.display = 'block';
    } else {
        detailImg.style.display = 'none';
    }
    document.getElementById('detailTitle').textContent = data.title || '';
    document.getElementById('detailDate').innerHTML = `<i class="far fa-calendar"></i> ${data.date || ''}`;

    let bodyHtml = data.content || '';
    if (data.url) {
        bodyHtml += `<p style="margin-top: 1.5rem;"><a href="${data.url}" target="_blank" rel="noopener" class="hero-btn primary" style="display:inline-flex;">Kunjungi Proyek <i class="fas fa-external-link-alt"></i></a></p>`;
    }
    document.getElementById('detailContent').innerHTML = bodyHtml;

    modal.style.display = 'block';
    document.body.style.overflow = 'hidden';
}

function closeDetailModal() {
    const modal = document.getElementById('detailModal');
    if (!modal) return;
    modal.style.display = 'none';
    document.body.style.overflow = 'auto';
}

// =========================================================
// CV PREVIEW MODAL
// =========================================================
const cvModal = document.getElementById('cvModal');
const openCvModalBtn = document.getElementById('openCvModalBtn');
const closeCvModalBtn = document.getElementById('closeCvModalBtn');
const printCvBtn = document.getElementById('printCvBtn');

function openCvModal() {
    if (!cvModal) return;
    cvModal.style.display = 'block';
    cvModal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
}

function closeCvModal() {
    if (!cvModal) return;
    cvModal.style.display = 'none';
    cvModal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = 'auto';
}

if (openCvModalBtn) openCvModalBtn.addEventListener('click', openCvModal);
if (closeCvModalBtn) closeCvModalBtn.addEventListener('click', closeCvModal);
if (printCvBtn) printCvBtn.addEventListener('click', () => window.print());

window.addEventListener('click', (event) => {
    const detailModal = document.getElementById('detailModal');
    if (event.target === detailModal) closeDetailModal();
    if (event.target === cvModal) closeCvModal();
});

window.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
        closeDetailModal();
        closeCvModal();
    }
});
