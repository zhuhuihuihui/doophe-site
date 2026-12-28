"""Services and case-study content for doophe.com. Facts here must match the apps and the stores.

Sources (checked 2026-12-28): iTunes lookup (DMV 4.85 from 371 ratings; Luxmark 1.0 released
2026-11-21, now 1.7; Collodion released 2026-10-03, 8 languages), asc versions list (Luxmark 9
versions), metrics/ranks-2026-12-28.txt (Collodion US ranks), project memory files.
"""

CONTACT = "admin@doophe.com"
MAILTO = "mailto:admin@doophe.com?subject=New%20project"

SERVICES = [
    dict(icon="rocket", title="App Store launch",
         lead="You have an app, or most of one. We get it through review and in front of the right searches.",
         items=["Store listing, keywords and screenshots, in up to 8 languages",
                "App Privacy answers, age rating and review notes",
                "Submission, plus fixes if App Review pushes back",
                "Search rank tracking for your main terms"]),
    dict(icon="phone", title="App design and build",
         lead="From an idea to a shipped first version, built natively for Apple platforms or with Flutter for iPhone and Android.",
         items=["iPhone, iPad, Mac and Apple Watch; Android via Flutter",
                "In-app purchases, subscriptions and paywalls",
                "Privacy-first analytics so you can see what users do",
                "Automated tests on every build, TestFlight each week"]),
    dict(icon="search", title="Website and search",
         lead="A fast landing site that ranks in Google and Bing and gets quoted by AI assistants.",
         items=["Landing page, support and privacy pages",
                "Search setup: sitemaps, structured data, Search Console, Bing",
                "A free in-browser tool that earns links",
                "Pages in the languages your users speak"]),
    dict(icon="care", title="Care and growth",
         lead="Keep the app current and keep improving it after launch.",
         items=["Updates for each new iOS, Xcode and Flutter release",
                "Crash, review and rating monitoring",
                "Monthly numbers: downloads, funnel and revenue",
                "Small experiments on the store page and paywall"]),
]

STEPS = [
    ("Free call", "Thirty minutes on what you want to build, who it is for and what success looks like."),
    ("Fixed quote", "A written scope, timeline and fixed price. No hourly meter."),
    ("Weekly builds", "A new build on your phone through TestFlight every week, so you see progress, not reports."),
    ("Launch and handover", "We ship it under your own developer account. The code, the accounts and the data are yours."),
]

CASES = [
    dict(
        slug="luxmark", app="Luxmark: Light Meter", icon="luxmark", kind="Native iPhone app · Photo & Video",
        title="Luxmark: a light meter, from idea to the App Store in three days",
        summary="A camera-based light meter for film photographers, researched, built, tested and launched in three days with a listing in 8 languages, then updated 8 times in its first five weeks.",
        stats=[("3 days", "from idea to App Store"), ("9", "releases in 5 weeks"), ("8", "languages at launch")],
        sections=[
            ("The brief", [
                "Film and manual-camera photographers need a reliable light meter in their pocket. "
                "App Store search data showed steady demand for \u201clight meter\u201d with competition that could be beaten."]),
            ("What we built", [
                "A native SwiftUI app that reads the camera's own exposure (ISO and shutter time) and turns it into an exposure value, then into the aperture or shutter speed you need.",
                "Tap-to-spot metering, film reciprocity correction for Ilford, Kodak and Fujifilm stocks, ND filters from 1 to 20 stops, bulb timing and an exposure log you can export as CSV.",
                "A free tier with one banner ad and a one-time $3.99 Pro unlock, with free tries of each Pro tool before the paywall."]),
            ("How we made sure it worked", [
                "More than 40 unit tests and 7 UI tests were passing before 1.0, including a real purchase flow through Apple's StoreKit test tools.",
                "Every screen was checked automatically in dark mode, at the largest text size and in German (the longest language), with Apple's accessibility audit."]),
            ("Launch", [
                "Research and the first code started on November 18, 2026. The app went to App Review on November 20 and was on the App Store on November 21, with its store listing in English, Chinese (Simplified and Traditional), Japanese, Korean, German, French and Spanish.",
                "A landing site went up alongside it with free in-browser exposure, sunny 16, ND filter and reciprocity calculators, so photographers find the app through Google as well as the App Store."]),
            ("Since launch", [
                "Version 1.7 is the ninth release. Updates added sunny 16 calibration, a reward for rating the app, and fixes found by our own tests."]),
        ],
        shots=[("luxmark-a.jpg", "Luxmark metering a scene and showing the exposure"), ("luxmark-b.jpg", "Luxmark computing an 8-second exposure with a 10-stop ND filter")],
        links=[("Luxmark on the App Store", "https://apps.apple.com/app/id6837139467?ct=doophe-case"),
               ("Landing site and free tools", "https://scottzhu.com/luxmark-site/")],
        published="2026-11-21",
    ),
    dict(
        slug="dmv-test-practice", app="DMV Test Practice Mock 2026", icon="dmv", kind="Flutter app · iPhone, iPad and Android",
        title="DMV Test Practice: one codebase on iPhone and Android, rated 4.8",
        summary="A permit-test practice app for all 50 U.S. states, built once in Flutter and shipped to both stores, rated 4.8 by 371 App Store users.",
        stats=[("4.8\u2605", "from 371 App Store ratings"), ("2", "stores from one codebase"), ("50", "states, car and motorcycle")],
        sections=[
            ("The brief", [
                "New drivers in every state have to pass a written permit test, and many study in a second language. "
                "They need questions for their own state, a way to drill what they got wrong, and a mock test that feels like the real one."]),
            ("What we built", [
                "A Flutter app for iPhone, iPad and Android with question banks for all 50 states, for cars and motorcycles.",
                "Random practice, the full question bank, review of missed and bookmarked questions, a timed mock test and a dashboard with an estimated pass rate.",
                "The app works in English, Spanish and Chinese. It is free with ads and offers an optional Premium subscription."]),
            ("Keeping it current", [
                "Store apps decay if no one maintains them. When Flutter 3.47 broke the build, we migrated the app, rebuilt it, passed App Review and released it within two days (September 26 to 27, 2026).",
                "Each year the store name and content are refreshed for the new test year."]),
            ("Results", [
                "4.8 stars from 371 ratings on the U.S. App Store, on the App Store since August 2024 and on Google Play."]),
        ],
        shots=[("dmv1.jpg", "DMV Test Practice asking what a two-way traffic sign means"), ("dmv2.jpg", "DMV Test Practice dashboard with estimated pass rate")],
        links=[("DMV Test Practice on the App Store", "https://apps.apple.com/app/id6636514993?ct=doophe-case"),
               ("Google Play", "https://play.google.com/store/apps/details?id=com.doophe.dmv_test_practice"),
               ("dmv.zone", "https://dmv.zone/")],
        published="2024-08-17",
    ),
    dict(
        slug="collodion", app="Collodion: Tintype Camera", icon="collodion", kind="Native iPhone app · Paid camera app",
        title="Collodion: finding a winnable niche and ranking #2 in it",
        summary="A paid tintype camera picked from App Store chart research, launched in 8 languages, now #2 in U.S. App Store search for \u201ctintype camera\u201d.",
        stats=[("#2", "U.S. search rank, \u201ctintype camera\u201d"), ("8", "languages within 2 days of launch"), ("$2.99", "paid app, no in-app purchases")],
        sections=[
            ("The brief", [
                "The goal was a paid camera app that could find buyers without competing head-on with the big photo apps.",
                "Research on the paid Photo & Video chart found that the best-known tintype app had not been updated since 2022 yet still charted, while retro and digicam filters were crowded."]),
            ("What we built", [
                "A native camera built with SwiftUI, AVFoundation and Core Image that renders a wet-plate look live in the viewfinder: a blue-sensitive response like an 1850s collodion plate, where lips go dark and skin turns porcelain.",
                "Tintype, silver and ambrotype plates, all processed on the phone."]),
            ("Launch", [
                "Collodion launched on October 3, 2026 as a $2.99 paid app. Two days later it shipped in seven more languages with localized screenshots.",
                "We ran an App Store product page test on screenshot captions and published a landing site with a free in-browser tintype effect and guides that answer real searches."]),
            ("Results", [
                "In U.S. App Store search (checked December 28, 2026) Collodion ranks #2 for \u201ctintype camera\u201d, #5 for \u201cambrotype\u201d and #7 for \u201ctintype\u201d."]),
        ],
        shots=[("collodion-a.jpg", "Collodion store screenshot: a portrait rendered as a tintype"), ("collodion-b.jpg", "Collodion store screenshot: the live tintype viewfinder")],
        links=[("Collodion on the App Store", "https://apps.apple.com/app/id6816583525?ct=doophe-case"),
               ("Landing site", "https://scottzhu.com/collodion-site/")],
        published="2026-10-03",
    ),
]

SERVICE_FAQ = [
    ("Does Doophe build apps for other companies?",
     "Yes. Doophe Inc. designs, builds and launches apps and websites for businesses and founders: App Store launches, new iPhone, iPad, Mac and Android apps, landing sites with search setup, and ongoing care. Email admin@doophe.com to book a free 30-minute call."),
    ("How does Doophe price client work?",
     "Doophe Inc. quotes a fixed price for a written scope after a free call, so there is no hourly meter. Ongoing care is a flat monthly fee."),
    ("Who owns the app Doophe builds for me?",
     "You do. Doophe Inc. ships client apps under the client's own App Store and Google Play developer accounts, and hands over the source code and every account."),
]
