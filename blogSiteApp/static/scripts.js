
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

    // Also hide loader when the page finishes loading
    window.addEventListener('load', hideLoader);

    // Hide loader when returning to the page
    window.addEventListener('pageshow', hideLoader);


    // 2. MOBILE NAVIGATION
    const mobileMenu = document.querySelector('#mobile-menu');
    const mobileMenuButton = document.querySelector('#mobile-menu-button');
    const openIcon = document.querySelector('#menu-open-icon');
    const closeIcon = document.querySelector('#menu-close-icon');

    if (mobileMenu && mobileMenuButton) {

        function closeMobileMenu() {
            mobileMenu.classList.add('hidden');

            mobileMenuButton.setAttribute('aria-expanded', 'false');

            if (openIcon) {
                openIcon.classList.remove('hidden');
            }

            if (closeIcon) {
                closeIcon.classList.add('hidden');
            }
        }

        mobileMenuButton.addEventListener('click', function () {

            const isOpen = mobileMenu.classList.toggle('hidden') === false;

            mobileMenuButton.setAttribute('aria-expanded', isOpen);

            if (openIcon) {
                openIcon.classList.toggle('hidden', isOpen);
            }

            if (closeIcon) {
                closeIcon.classList.toggle('hidden', !isOpen);
            }

        });

        // Close menu when a link is clicked
        mobileMenu.querySelectorAll('a').forEach(function (link) {
            link.addEventListener('click', closeMobileMenu);
        });

        // Close menu when clicking outside
        document.addEventListener('click', function (event) {

            if (
                !mobileMenu.contains(event.target) &&
                !mobileMenuButton.contains(event.target)
            ) {
                closeMobileMenu();
            }

        });

        // Close menu when switching to desktop screen
        window.addEventListener('resize', function () {

            if (window.innerWidth >= 768) {
                closeMobileMenu();
            }

        });

    }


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


    // 4. BLOG SEARCH
    const searchForm = document.querySelector('#blog-search-form');
    const searchInput = document.querySelector('#blog-search-input');
    const blogCards = document.querySelectorAll('.blog-card');
    const noResults = document.querySelector('#no-results');

    if (searchForm && searchInput) {

        function filterBlogs() {

            const searchTerm = searchInput.value.trim().toLowerCase();

            let visibleCount = 0;

            blogCards.forEach(function (card) {

                const content = card.textContent.toLowerCase();

                const matches = content.includes(searchTerm);

                card.classList.toggle('hidden', !matches);

                if (matches) {
                    visibleCount++;
                }

            });

            if (noResults) {
                noResults.classList.toggle('hidden', visibleCount > 0);
            }

        }

        searchForm.addEventListener('submit', function (event) {
            event.preventDefault();
            filterBlogs();
        });

        searchInput.addEventListener('input', filterBlogs);

    }


    // 5. BACK TO TOP BUTTON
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


    // 6. SMOOTH SECTION NAVIGATION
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
