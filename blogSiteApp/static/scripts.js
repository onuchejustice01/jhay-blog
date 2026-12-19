
document.addEventListener('DOMContentLoaded', function () {

    // 1. PAGE LOADER
    const pageLoader = document.querySelector('#page-loader');

    function hideLoader() {
        if (pageLoader) {
            pageLoader.classList.add('loader-hidden');
        }
    }

    if (pageLoader) {
        window.addEventListener('load', hideLoader);
        window.addEventListener('pageshow', hideLoader);

        if (document.readyState === 'complete') {
            hideLoader();
        }
    }


    // 2. MOBILE NAVIGATION
    const mobileMenu = document.querySelector('#mobile-menu');
    const mobileMenuButton = document.querySelector('#mobile-menu-button');
    const openIcon = document.querySelector('#menu-icon');
    const closeIcon = document.querySelector('#close-icon');

    function openMobileMenu() {
        if (!mobileMenu || !mobileMenuButton) return;

        mobileMenu.classList.remove('hidden');
        mobileMenu.classList.remove('menu-closed');
        mobileMenu.classList.add('menu-open');

        mobileMenuButton.setAttribute('aria-expanded', 'true');
        mobileMenuButton.setAttribute('aria-label', 'Close navigation menu');

        if (openIcon) {
            openIcon.classList.add('hidden');
        }

        if (closeIcon) {
            closeIcon.classList.remove('hidden');
        }
    }

    function closeMobileMenu() {
        if (!mobileMenu || !mobileMenuButton) return;

        mobileMenu.classList.remove('menu-open');
        mobileMenu.classList.add('menu-closed');
        mobileMenu.classList.add('hidden');

        mobileMenuButton.setAttribute('aria-expanded', 'false');
        mobileMenuButton.setAttribute('aria-label', 'Open navigation menu');

        if (openIcon) {
            openIcon.classList.remove('hidden');
        }

        if (closeIcon) {
            closeIcon.classList.add('hidden');
        }
    }

    if (mobileMenu && mobileMenuButton) {

        mobileMenuButton.addEventListener('click', function (event) {
            event.stopPropagation();

            const isExpanded =
                mobileMenuButton.getAttribute('aria-expanded') === 'true';

            if (isExpanded) {
                closeMobileMenu();
            } else {
                openMobileMenu();
            }
        });

        // Close the menu after selecting a navigation link.
        mobileMenu.querySelectorAll('a').forEach(function (link) {
            link.addEventListener('click', closeMobileMenu);
        });

        // Close the menu when clicking outside it.
        document.addEventListener('click', function (event) {
            if (
                !mobileMenu.contains(event.target) &&
                !mobileMenuButton.contains(event.target)
            ) {
                closeMobileMenu();
            }
        });

        // Close the menu when moving to desktop screen size.
        window.addEventListener('resize', function () {
            if (window.innerWidth >= 1024) {
                closeMobileMenu();
            }
        });

    }


    // 3. SCROLL REVEAL ANIMATIONS
    const revealElements = document.querySelectorAll('.reveal');

    if ('IntersectionObserver' in window) {

        const revealObserver = new IntersectionObserver(
            function (entries, observer) {

                entries.forEach(function (entry) {

                    if (entry.isIntersecting) {
                        entry.target.classList.add('show');
                        observer.unobserve(entry.target);
                    }

                });

            },
            {
                threshold: 0.12
            }
        );

        revealElements.forEach(function (element) {
            revealObserver.observe(element);
        });

    } else {

        revealElements.forEach(function (element) {
            element.classList.add('show');
        });

    }


    // 4. BACK TO TOP BUTTON
    const backToTop = document.querySelector('#back-to-top');

    if (backToTop) {

        function toggleBackToTop() {
            const shouldShow = window.scrollY > 500;

            backToTop.classList.toggle('opacity-0', !shouldShow);
            backToTop.classList.toggle('invisible', !shouldShow);
            backToTop.classList.toggle('opacity-100', shouldShow);
            backToTop.classList.toggle('visible', shouldShow);
        }

        window.addEventListener('scroll', toggleBackToTop);

        toggleBackToTop();

        backToTop.addEventListener('click', function () {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });

    }


    // 5. SMOOTH SECTION NAVIGATION
    document.querySelectorAll('a[href^="#"]').forEach(function (link) {

        link.addEventListener('click', function (event) {

            const targetId = link.getAttribute('href');

            if (!targetId || targetId === '#') {
                return;
            }

            const target = document.querySelector(targetId);

            if (target) {
                event.preventDefault();

                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }

        });

    });

});
