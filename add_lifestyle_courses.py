#!/usr/bin/env python
"""
add_lifestyle_courses.py

Adds 16 lifestyle/privacy/prank-themed courses (4 categories, 16 courses, 48 lessons)
Lesson content is intentionally high-level and non-actionable (safety/ethics focused).
"""
import os
import django
from django.utils.text import slugify

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'OutlawAcademy.settings')
django.setup()

from courses.models import Course, Lesson

# Helper to create course and lessons
def create_course(title, description, level='Intermediate', duration='1-3 hours', lessons=[]):
    slug = slugify(title)
    course, created = Course.objects.get_or_create(
        slug=slug,
        defaults={
            'title': title,
            'description': description,
            'level': level,
            'duration': duration,
            'price': 6.99,
            'published': True,
        }
    )
    if created:
        print(f"Created course: {title}")
    else:
        print(f"Course exists: {title}")

    for l in lessons:
        lesson_obj, lcreated = Lesson.objects.get_or_create(
            course=course,
            title=l['title'],
            defaults={
                'content': l.get('content','High-level overview and safety considerations.'),
                'order': l.get('order', 0),
                'is_locked': False,
                'video_id': ''
            }
        )
        if lcreated:
            print(f"  • Added lesson: {l['title']}")
        else:
            print(f"  • Lesson exists: {l['title']}")

# Category 1: Parental Watchdog (Protecting Minors)
parental = [
    {
        'title': 'Social Media Insight: Instagram & TikTok',
        'description': 'Responsible monitoring and parental supervision best practices for social platforms.',
        'lessons': [
            {'title': "Official Supervision Tools: Family Pairing", 'order': 1, 'content': 'Overview of official family supervision features; how they work, privacy trade-offs, and how to use them ethically. Recommend vendor docs and parental consent workflows.'},
            {'title': "Router Logs: Seeing what apps are calling home", 'order': 2, 'content': 'High-level description of router logs and network monitoring; focus on how to interpret summaries, privacy considerations, and when to seek professional help.'},
            {'title': "The Open Door Policy: Digital Contracts", 'order': 3, 'content': 'Guidance on creating family digital agreements and boundaries; communication techniques and age-appropriate expectations.'},
        ]
    },
    {
        'title': 'The Invisible Guardian: Monitoring Software',
        'description': 'Selecting legitimate monitoring solutions and balancing safety with privacy.',
        'lessons': [
            {'title': "Legitimate Monitoring Apps (Bark, Qustodio)", 'order': 1, 'content': 'Summary of commercial parental-control products, feature comparisons, and legal/ethical considerations when deploying monitoring software.'},
            {'title': "Setting Time Limits & Downtime", 'order': 2, 'content': 'Best practices for screen-time policies, scheduling downtime, and encouraging healthy device habits without surveillance overreach.'},
            {'title': "Location Tracking: Geo-Fencing for Safety", 'order': 3, 'content': 'Discussion of location-based safety features, consent, and how to use geo-fencing responsibly for minors.'},
        ]
    },
    {
        'title': 'Gaming Safety: Discord & Roblox',
        'description': 'Protecting children in gaming communities while preserving their social experience.',
        'lessons': [
            {'title': "Discord Privacy Settings: Blocking DMs", 'order': 1, 'content': 'Overview of privacy controls on chat platforms, how to configure safe defaults, and teaching children how to report abuse.'},
            {'title': "Roblox: disabling chat and restricting games", 'order': 2, 'content': 'High-level options for restricting interactions and age-appropriate content; include vendor resources and reporting channels.'},
            {'title': "spotting predators: red flags in chat logs", 'order': 3, 'content': 'Non-actionable indicators of concerning behavior and steps for escalation: preserve evidence, notify platform, and contact authorities as needed.'},
        ]
    },
    {
        'title': 'Device Audit: iPhone & Android',
        'description': 'How to review device settings to maintain a safe environment for minors.',
        'lessons': [
            {'title': "Screen Time & Digital Wellbeing Analysis", 'order': 1, 'content': 'Understanding built-in wellbeing tools and interpreting usage summaries; focus on setting healthy boundaries.'},
            {'title': "Checking Battery Usage for Hidden Apps", 'order': 2, 'content': 'Overview of how to review suspicious battery or data use as a sign to investigate further; recommend seeking professional tech help for confirmations.'},
            {'title': "Locking Down the App Store", 'order': 3, 'content': 'Guidance on parental controls for app purchases and content ratings; emphasize consent and family discussion.'},
        ]
    },
]

# Category 2: Counter-Surveillance (Anti-Stalking)
counter = [
    {
        'title': "AirTag Hunter: Detecting Trackers",
        'description': 'Practical, safety-focused guidance for detecting unauthorized tracking devices and when to involve authorities.',
        'lessons': [
            {'title': "Using 'Tracker Detect' on Android", 'order': 1, 'content': 'Explain the functionality of official detection apps, how they notify users, limitations, and recommended follow-up actions.'},
            {'title': "Finding Physical Trackers in Cars", 'order': 2, 'content': 'High-level checklist for inspecting vehicles and when to contact law enforcement or professional services; safety first.'},
            {'title': "Disabling a Rogue AirTag", 'order': 3, 'content': 'Legal and safe options: how to identify owner info and coordinate with authorities rather than tampering with property.'},
        ]
    },
    {
        'title': 'Stalkerware Sweep: Cleaning Your Phone',
        'description': 'How to recognize signs of stalkerware and responsibly remediate devices.',
        'lessons': [
            {'title': "Signs of Infection: Battery Drain & Data Spikes", 'order': 1, 'content': 'Symptoms that may indicate unwanted software; emphasize verification steps and professional assistance.'},
            {'title': "The Factory Reset: Nuke it from Orbit", 'order': 2, 'content': 'High-level explanation of factory reset as a remediation step; include data backup and reinstallation best practices.'},
            {'title': "Post-Clean: changing all passwords", 'order': 3, 'content': 'Guidance on secure credential recovery, 2FA adoption, and monitoring accounts after remediation.'},
        ]
    },
    {
        'title': 'Router Defense: Is Someone on My WiFi?',
        'description': 'Understanding home network security basics without providing exploit techniques.',
        'lessons': [
            {'title': "Accessing the Admin Panel", 'order': 1, 'content': 'How to find vendor documentation and safely access router admin interfaces; emphasize using vendor guides and secure credentials.'},
            {'title': "Whitelisting MAC Addresses", 'order': 2, 'content': 'What MAC filtering is, its limits, and safe configuration tips from manufacturer documentation.'},
            {'title': "Detecting ARP Spoofing", 'order': 3, 'content': 'High-level signs of network spoofing and recommended defensive steps like firmware updates and vendor support.'},
        ]
    },
    {
        'title': 'Physical Bug Sweep',
        'description': 'Non-technical approaches to locating and responding to physical surveillance devices.',
        'lessons': [
            {'title': "RF Detectors: How to buy and use them", 'order': 1, 'content': 'Overview of RF detector categories, what they can/cannot detect, and when to hire professionals.'},
            {'title': "Lens Finding: Spotting hidden cameras with a flashlight", 'order': 2, 'content': 'High-level inspection techniques and safety recommendations; suggest professional sweeps for high-risk situations.'},
            {'title': "The Mirror Check: 2-way mirrors in rentals", 'order': 3, 'content': 'How to spot reflective anomalies and appropriate escalation steps if you discover surveillance.'},
        ]
    },
]

# Category 3: Ghost Mode (Extreme Privacy)
ghost = [
    {
        'title': 'The Burner Life',
        'description': 'Privacy-preserving practices for those who need temporary or compartmentalized devices.',
        'lessons': [
            {'title': "Buying a Phone with Cash", 'order': 1, 'content': 'High-level considerations about privacy and traceability when purchasing consumer devices; legal aspects and trade-offs.'},
            {'title': "Mint Mobile & Pre-Paid Sims", 'order': 2, 'content': 'Overview of prepaid cellular plans, privacy pros/cons, and legitimate uses for temporary communications.'},
            {'title': "Faraday Bags: Going dark physically", 'order': 3, 'content': 'Explain the concept of RF shielding in non-actionable terms and when it may be appropriate to use such products.'},
        ]
    },
    {
        'title': 'De-Googling Your Life',
        'description': 'Privacy-first alternatives to common cloud services and trade-offs to consider.',
        'lessons': [
            {'title': "Installing GrapheneOS on Pixel", 'order': 1, 'content': 'High-level overview of privacy-focused mobile OS options and links to official installation resources; emphasize following vendor docs.'},
            {'title': "Replacing Maps, Drive, and Search", 'order': 2, 'content': 'Discuss alternative services for maps, storage, and search with privacy pros/cons and migration considerations.'},
            {'title': "Self-Hosting your own Cloud (Nextcloud)", 'order': 3, 'content': 'Intro to self-hosting concepts, security trade-offs, and recommended reading for safe deployment.'},
        ]
    },
    {
        'title': 'OSINT Self-Defense',
        'description': 'How to find your public footprint and take legitimate steps to manage online exposure.',
        'lessons': [
            {'title': "Finding Yourself: Using Dehashed & Google Dorks", 'order': 1, 'content': 'Discuss public data discovery and legal, non-invasive ways to audit your online presence; include removal request workflows.'},
            {'title': "The Opt-Out: Removing data from People Search Sites", 'order': 2, 'content': 'Describe opt-out processes and links to major aggregator opt-out pages; emphasize persistence and documentation.'},
            {'title': "Blurring your house on Street View", 'order': 3, 'content': 'Explain vendor-provided privacy tools such as map blur requests and what to expect after submission.'},
        ]
    },
    {
        'title': 'Financial Ghost',
        'description': 'Privacy-aware financial practices and legitimate tools to reduce exposure.',
        'lessons': [
            {'title': "Privacy.com: Virtual Credit Cards", 'order': 1, 'content': 'Overview of virtual card services and how they limit merchant exposure; include legal/financial considerations.'},
            {'title': "Monero (XMR): True Digital Cash", 'order': 2, 'content': 'High-level discussion of privacy-focused cryptocurrencies, compliance concerns, and where to find reputable educational resources.'},
            {'title': "Buying Gift Cards with Crypto", 'order': 3, 'content': 'Non-actionable explanation of purchasing gift cards as a payment mechanism and related privacy implications.'},
        ]
    },
]

# Category 4: Nedry's Pranks (No Harm, No Foul) - emphasize consent and safety
nedry = [
    {
        'title': "The Nedry Screen: Jurassic Park Lockout",
        'description': 'Lighthearted pranks that are fully reversible and used only with consent.',
        'lessons': [
            {'title': "Setting up a Full-Screen Browser Kiosk", 'order': 1, 'content': 'High-level description of kiosk modes and ethical uses; stress that this is for playful, consensual situations only.'},
            {'title': "The Code: 'You Didn't Say the Magic Word' GIF Loop", 'order': 2, 'content': 'Advice on creating harmless looping visuals and ensuring you can restore normal operation quickly.'},
            {'title': "Locking the Keyboard Input", 'order': 3, 'content': 'Discuss reversible methods and the importance of explicit consent; do not include instructions that would deny emergency access.'},
        ]
    },
    {
        'title': 'The Fake Update Loop',
        'description': 'Pranks that mimic update screens; always ensure consent and provide easy undo steps.',
        'lessons': [
            {'title': "FakeUpdate.net: The endless Windows 10 spinner", 'order': 1, 'content': 'Describe the concept and ethical considerations; emphasize non-deceptive, consensual uses and how to exit gracefully.'},
            {'title': "F11 Fullscreen Trick", 'order': 2, 'content': 'Overview of fullscreen browser mode and user experience considerations; avoid instructions that would lock a user out.'},
            {'title': "Disabling the Mouse Cursor", 'order': 3, 'content': 'Discuss temporary UX changes for pranks and how to ensure immediate restoration of normal controls.'},
        ]
    },
    {
        'title': 'The Wireless Mouse Ghost',
        'description': 'Playful, reversible pranks involving peripherals; include safety and consent guidance.',
        'lessons': [
            {'title': "Plugging a dongle into the back of a TV/PC", 'order': 1, 'content': 'Explain conceptual prank setups and insist on owner permission; avoid technical step-by-step guidance.'},
            {'title': "Randomly moving the mouse every 5 minutes", 'order': 2, 'content': 'Discuss ethical boundaries and scheduling harmless interactions that can be stopped immediately.'},
            {'title': "The 'Haunted' Keyboard", 'order': 3, 'content': 'Describe reversible prank ideas and how to ensure no data loss or distress.'},
        ]
    },
    {
        'title': 'The Desktop Screenshot Trick',
        'description': 'Classic harmless prank techniques with steps to always restore the desktop and obtain consent.',
        'lessons': [
            {'title': "Take a screenshot of their desktop icons", 'order': 1, 'content': 'High-level description of the concept and the importance of reversible, consent-based pranks.'},
            {'title': "Set it as wallpaper", 'order': 2, 'content': 'Guidance on reversible UI changes and ensuring quick restoration; avoid automated or forced changes.'},
            {'title': "Right Click -> View -> Hide Desktop Icons (The Phantom Clicks)", 'order': 3, 'content': 'Explain the UX effect and emphasize that this is for consenting participants only.'},
        ]
    },
]

# Create all courses
all_categories = parental + counter + ghost + nedry

created_courses = 0
created_lessons = 0

for cat_course in all_categories:
    lessons = cat_course.pop('lessons')
    create_course(cat_course['title'], cat_course['description'], lessons=lessons)

print('\nLIFESTYLE COURSES & NEDRY PRANKS ADDED')
