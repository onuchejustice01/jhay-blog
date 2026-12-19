
document.addEventListener('DOMContentLoaded', function () {

    // 1. PAGE LOADER
    const pageLoader = document.querySelector('#page-loader');

    function hideLoader() {
        if (pageLoader) {
            pageLoader.classList.add('loader-hidden');
        }
    }

    // Hide loader after 5 seconds
    setTimeout(hideLoader, 5000);

    // Hide loader when the page finishes loading
    window.addEventListener('load', hideLoader);

    // Hide loader when returning to the page
    window.addEventListener('pageshow', hideLoader);


    // 2. MOBILE NAVIGATION AND SEARCH
    const mobileMenu = document.querySelector('#mobile-menu');
    const mobileMenuButton = document.querySelector('#mobile-menu-button');
    const openIcon = document.querySelector('#menu-icon');
    const closeIcon = document.querySelector('#close-icon');

    const mobileSearchButton = document.querySelector('#mobile-search-button');
    const mobileSearchPanel = document.querySelector('#mobile-search-panel');
    const mobileSearchInput = document.querySelector('#mobile-search-input');

    // Close mobile navigation
    function closeMobileMenu() {

        if (!mobileMenu || !mobileMenuButton) return;

        mobileMenu.classList.add('hidden');

        mobileMenuButton.setAttribute('aria-expanded', 'false');

        openIcon?.classList.remove('hidden');
        closeIcon?.classList.add('hidden');

    }

    // Toggle mobile navigation
    if (mobileMenu && mobileMenuButton) {

        mobileMenuButton.addEventListener('click', function () {

            const isOpen = mobileMenu.classList.toggle('hidden') === false;

            mobileMenuButton.setAttribute('aria-expanded', isOpen);

            openIcon?.classList.toggle('hidden', isOpen);
            closeIcon?.classList.toggle('hidden', !isOpen);

        });

        // Close menu when a navigation link is clicked
        mobileMenu.querySelectorAll('a').forEach(function (link) {

            link.addEventListener('click', closeMobileMenu);

        });

    }

    // Toggle mobile search
    if (mobileSearchButton && mobileSearchPanel) {

        mobileSearchButton.addEventListener('click', function () {

            const isOpen = mobileSearchPanel.classList.toggle('hidden') === false;

            mobileSearchButton.setAttribute('aria-expanded', isOpen);

            if (isOpen && mobileSearchInput) {
                mobileSearchInput.focus();
            }

        });

    }

    // Close menu and search when clicking outside
    document.addEventListener('click', function (event) {

        if (
            mobileMenu &&
            mobileMenuButton &&
            !mobileMenu.contains(event.target) &&
            !mobileMenuButton.contains(event.target)
        ) {
            closeMobileMenu();
        }

        if (
            mobileSearchPanel &&
            mobileSearchButton &&
            !mobileSearchPanel.contains(event.target) &&
            !mobileSearchButton.contains(event.target)
        ) {

            mobileSearchPanel.classList.add('hidden');

            mobileSearchButton.setAttribute('aria-expanded', 'false');

        }

    });

    // Close mobile controls when switching to desktop
    window.addEventListener('resize', function () {

        if (window.innerWidth >= 1024) {

            closeMobileMenu();

            mobileSearchPanel?.classList.add('hidden');

            mobileSearchButton?.setAttribute('aria-expanded', 'false');

        }

    });


    // 3. SCROLL REVEAL ANIMATIONS
    const revealElements = document.querySelectorAll('.reveal');

    if ('IntersectionObserver' in window) {

        const revealObserver = new IntersectionObserver(function (entries, observer) {

            entries.forEach(function (entry) {

                if (entry.isIntersecting) {

                    entry.target.classList.add('show');

                    observer.unobserve(entry.target);

                }

            });

        }, {
            threshold: 0.12
        });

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

        window.addEventListener('scroll', function () {

            const shouldShow = window.scrollY > 500;

            backToTop.classList.toggle('hidden', !shouldShow);

            backToTop.classList.toggle('flex', shouldShow);

        });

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
