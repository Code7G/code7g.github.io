// Code7G site script: App Store switch, theme toggle, footer year and scroll reveal. Loaded with "defer" on every page.
// The saved theme itself is applied by a tiny inline script in each page's <head>, before paint.
(function () {
    // THE APP STORE SWITCH. One line per app, "" is off. To turn an app on, put its App Store address
    // between the quotes, once that page opens for everybody: "https://apps.apple.com/app/id1234567890".
    // That one line shows the button, the labels, the iPhone pictures and the links to the iPhone
    // policy and terms, on every page. Then run tools/check_links.py. See README.md.
    var APP_STORE = {
        "motivational-alarm": "",
        "square-race": "",
        "the-brotherhood": "",
        "the-sisterhood": "",
        "readmd": "",
        "billhook": ""
    };

    var root = document.documentElement;

    // Everything about the App Store sits in <template> elements, which a browser neither shows nor loads.
    // For an app that is on, each template is replaced by its content. An empty or mistyped address
    // leaves the page as it is, so a button can't show without an address.
    Object.keys(APP_STORE).forEach(function (app) {
        var address = APP_STORE[app];
        if (!/^https:\/\/apps\.apple\.com\/app\/id[0-9]+$/.test(address)) return;
        function each(attribute, act) {
            Array.prototype.forEach.call(document.querySelectorAll("[" + attribute + '="' + app + '"]'), act);
        }
        var row = document.querySelector("main > template[data-app-store-needs-pictures]");
        var hasPictures = !!row && !!row.content.querySelector("img");
        each("data-app-store", function (template) {
            if (template.hasAttribute("data-app-store-needs-pictures") && !hasPictures) return;
            var part = document.importNode(template.content, true);
            Array.prototype.forEach.call(part.querySelectorAll("[data-app-store-link]"), function (link) { link.href = address; });
            template.parentNode.replaceChild(part, template);
        });
        // What is only true while the app is not on the App Store ("Coming soon").
        each("data-app-store-off", function (el) { el.parentNode.removeChild(el); });
        // On the apps page, a card under "Coming soon" moves up to the released apps.
        each("data-app-store-move", function (el) { document.getElementById("released-cards").appendChild(el); });
    });

    var year = document.getElementById("year");
    if (year) year.textContent = new Date().getFullYear();

    // Scroll reveal: cards and boxes fade and slide in the first time they scroll into view.
    // Skipped when the visitor asks for reduced motion or the browser has no IntersectionObserver,
    // so content is never left hidden.
    var calm = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!calm && "IntersectionObserver" in window) {
        var items = document.querySelectorAll(".card, .point, .feature, .facts > div, .feature-graphic, .policy-list li, .contact-box");
        var seen = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (!entry.isIntersecting) return;
                var el = entry.target;
                seen.unobserve(el);
                el.classList.add("is-visible");
                // Drop the reveal classes once the fade is done, so the card's own hover transition applies again.
                el.addEventListener("transitionend", function done(e) {
                    if (e.target !== el || e.propertyName !== "opacity") return;
                    el.removeEventListener("transitionend", done);
                    el.classList.remove("reveal", "is-visible");
                    el.style.removeProperty("--reveal-delay");
                });
            });
        }, { rootMargin: "0px 0px -8% 0px" });
        Array.prototype.forEach.call(items, function (el) {
            // Small stagger between siblings in the same grid, capped so long lists don't lag.
            var index = Array.prototype.indexOf.call(el.parentNode.children, el);
            el.style.setProperty("--reveal-delay", Math.min(index, 5) * 70 + "ms");
            el.classList.add("reveal");
            seen.observe(el);
        });
    }

    // App videos: nothing is requested from YouTube until the visitor presses the panel. It is a link
    // to the video in the HTML (the no-JS fallback); here it becomes a button that swaps in the player.
    Array.prototype.forEach.call(document.querySelectorAll(".video-play"), function (play) {
        play.setAttribute("role", "button");
        function start(e) {
            e.preventDefault();
            var frame = document.createElement("iframe");
            frame.src = "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(play.getAttribute("data-video")) + "?autoplay=1&playsinline=1";
            frame.title = play.getAttribute("data-title");
            frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
            frame.allowFullscreen = true;
            // YouTube's player refuses to start when it gets no referrer at all.
            frame.referrerPolicy = "strict-origin-when-cross-origin";
            play.parentNode.replaceChild(frame, play);
            frame.focus();
        }
        play.addEventListener("click", function (e) {
            // Ctrl, Cmd or Shift click keeps its normal meaning: open the video in a new tab or window.
            if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
            start(e);
        });
        // Links answer to Enter by themselves; a button also has to answer to Space.
        play.addEventListener("keydown", function (e) {
            if (e.key === " " || e.key === "Spacebar") start(e);
        });
    });

    var toggle = document.getElementById("themeToggle");
    if (!toggle) return;

    function currentTheme() {
        var forced = root.getAttribute("data-theme");
        if (forced) return forced;
        return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    }

    toggle.addEventListener("click", function () {
        var next = currentTheme() === "dark" ? "light" : "dark";
        root.setAttribute("data-theme", next);
        try { localStorage.setItem("c7g-theme", next); } catch (e) { /* storage blocked: theme still applies for this visit */ }
    });
})();
