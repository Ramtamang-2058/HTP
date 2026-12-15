from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://hightechpioneer.com.np"
MAP_URL = "https://maps.app.goo.gl/BYCDyJBQGcKWnS626"
SITE_NAME = "High Tech Pioneer Nepal"
DEFAULT_DESCRIPTION = "Nepal's first commercial computer hardware company, established 1984 in Kathmandu. First Devanagari computer, first supercomputer, and today Kancha, an AI humanoid robot."
LAST_MODIFIED = "2026-12-15T00:00:00Z"
ORG_ID = f"{BASE_URL}/#organization"
MUNI_ID = f"{BASE_URL}/#muni-sakya"
KANCHA_ID = f"{BASE_URL}/#kancha"

NAV = [
    ("Home", ""),
    ("Kancha", "robotics/kancha/"),
    ("History & People", "about/"),
    ("Research", "research/"),
    ("Open Roles", "opportunities/"),
    ("Contact", "contact/"),
]

HOME_FACTS = [
    ("1983", "First Devanagari computing"),
    ("1984", "Company founded, Dillibazar"),
    ("1995", "First computer-card manufacturer"),
    ("2006", "Nepal's first supercomputer"),
    ("Today", "Humanoid robotics & AI"),
]

STORIES = [
    {
        "title": "Muni Sakya",
        "caption": "Founder Muni Bahadur Sakya, whose 1983 demonstration taught Nepal's first computer to read Devanagari.",
        "type": "image",
        "src": "img/opt/muni_sakya_portrait_900.jpg",
        "poster": "img/opt/muni_sakya_portrait_900.jpg",
    },
    {
        "title": "3D Robot Print",
        "caption": "InMoov humanoid frame, assembled straight off the 3D printers.",
        "type": "image",
        "src": "img/opt/robot_after_3d_print_1400.jpg",
        "poster": "img/opt/robot_after_3d_print_1400.jpg",
    },
    {
        "title": "Hand Assembly",
        "caption": "Calibrating the mechanical hand — one degree of freedom at a time.",
        "type": "image",
        "src": "img/opt/hand_assembling_1400.jpg",
        "poster": "img/opt/hand_assembling_1400.jpg",
    },
    {
        "title": "Base Assembly",
        "caption": "Assembly of the mobile base, filmed in the Dillibazar workshop.",
        "type": "video",
        "src": "videos/building_base_robot.mp4",
        "poster": "img/opt/assembling_upper_body_1400.jpg",
    },
    {
        "title": "Handshake Demo",
        "caption": "Live handshake test — the moment the arm finally grips right.",
        "type": "video",
        "src": "videos/handshke_robot.mp4",
        "poster": "img/opt/left_hand_break_900.jpg",
    },
]

MILESTONES = [
    (
        "1962",
        "Radio engineering, Calcutta",
        "Muni Bahadur Sakya completes a diploma in radio engineering in Calcutta, India, and joins Radio Nepal as a technician on his return — repairing and running the country's broadcasting hardware.",
    ),
    (
        "1970",
        "Computer engineering, United Kingdom",
        "Awarded a British Council scholarship, Sakya studies electronics and computer engineering in England. He is offered engineering work there — and turns it down to return home.",
    ),
    (
        "1973–79",
        "Mainframes and microprocessors, France",
        "On French government training he works with mainframe computers, building microprocessor-based controllers and video cards — the exact skills that will soon be carried back to Kathmandu.",
    ),
    (
        "1979",
        "Nepal's first microcomputer",
        "From parts gathered across three countries — an SC/MP microprocessor, a Russian television for a monitor, a hand-built power supply and video card — Sakya assembles Nepal's first microcomputer. Demonstrated at the South Asian Regional Conference on Computers in Kathmandu, it is covered by The Rising Nepal and Xinhua; the wire story is republished across 88 countries. Parts sourced from around the world earn it a nickname: the \"UN computer\".",
    ),
    (
        "1981",
        "Floppy-disk controllers, Minnesota",
        "Sakya works at MTS Systems Corporation in the USA on floppy disk controller development — pushing toward 900 KB disks when 80 KB was standard — and visits Silicon Valley to see IBM's first hard-drive PC in production.",
    ),
    (
        "Dec 1983",
        "The computer learns Nepali",
        "Returning home with sixteen boxes of components, Sakya demonstrates the first computer able to read and display Devanagari script on a CP/M machine — the national anthem, श्रीमान् गम्भीर, rendered in Nepali. A seven-day exhibition at Tri-Chandra College follows, Gorkhapatra prints the story, and he receives a national Science Award for the achievement.",
    ),
    (
        "1984",
        "High Tech Pioneer Pvt. Ltd. founded",
        "Sakya establishes High Tech Pioneer Pvt. Ltd. in Dillibazar, Kathmandu — Nepal's first commercial computer hardware company, registered while the country was still the Kingdom of Nepal under the Panchayat system.",
    ),
    (
        "1985",
        "Krishi Bikas Bank goes Devanagari",
        "Krishi Bikas Bank — the Agriculture Development Bank — commissions nineteen computers, one per branch, running Sakya's Devanagari system and entering customer names in Nepali. Government offices follow.",
    ),
    (
        "1995",
        "Sun Moon Computer Industry",
        "Sakya opens Sun Moon Computer Industry, the first Nepalese company to manufacture computer cards commercially — an early bid at hardware sovereignty against full import dependency.",
    ),
    (
        "2004–05",
        "The Munis Robot speaks Nepali",
        "A home-grown robot that speaks Nepali and senses obstacles through ultrasonic, infrared and mechanical whisker sensors — years before robotics was a topic in the domestic press.",
    ),
    (
        "2005",
        "RONAST science award",
        "The Royal Nepal Academy of Science and Technology felicitates Sakya as an A-class scientist in information technology for sustained contribution to Nepali science.",
    ),
    (
        "17 May 2006",
        "Nepal's first supercomputer",
        "A sixteen-node cluster running open-source software (OpenMosix and OSCAR) is publicly demonstrated in Kathmandu — the country's first supercomputer, built from commodity machines for weather, financial and research computing.",
    ),
    (
        "2010s",
        "Green computers for telemedicine",
        "Low-power \"green computers\" drawing roughly 35 watts — a fraction of a desktop — are built with doctors for telemedicine clinics in Jajarkot, Kalikot, Bajura and Dhading, bringing specialist care to districts far from Kathmandu.",
    ),
    (
        "2000s–today",
        "Networking hardware for ISPs",
        "Alongside the lab work, the company becomes a supplier of Buffalo routers and other core networking equipment to internet service providers across Nepal — keeping the country's connections running has quietly funded four decades of experimentation.",
    ),
    (
        "2012",
        "ICT Business Excellence Award",
        "The Computer Association of Nepal (CAN) Federation honours Muni Bahadur Sakya with its ICT Business Excellence Award for ushering information technology into Nepal.",
    ),
    (
        "2016",
        "ICT Pioneer Award",
        "Lifetime-contribution honour: the ICT Award committee recognises Sakya as the pioneer who \"set a new precedent by demonstrating to everyone that it was possible for computers to be built in Nepal\".",
    ),
    (
        "2020s",
        "Humanoid robotics and applied AI",
        "The lab enters its fifth decade building an InMoov humanoid robot and an AI wheeled robot on embedded edge-AI hardware — speech recognition, vision and language models engineered around Nepali users — carrying four decades of Devanagari computing into the age of machine learning.",
    ),
]

TEAM = [
    {
        "name": "Muni Bahadur Sakya",
        "role": "Founder & CEO",
        "photo": "img/opt/muni_sakya_portrait_900.jpg",
        "bio": "Born 1942 in Patan. Built Nepal's first microcomputer (1979), taught computers to read Nepali (1983), founded the country's first commercial computer hardware company (1984) and its first computer-card manufacturer (1995), and demonstrated Nepal's first supercomputer (2006). Honoured by RONAST (2005), the CAN Federation (2012) and the ICT Pioneer Award (2016). Still at the bench, five decades on.",
        "links": [
            ("LinkedIn", "https://www.linkedin.com/in/muni-sakya-6a530574/"),
            ("Wikipedia", "https://en.wikipedia.org/wiki/Muni_Sakya"),
        ],
    },
    {
        "name": "Ram Kumar Tamang",
        "role": "Software Lead — Robotics",
        "photo": "img/opt/ram_tamang_600.jpg",
        "bio": "Backend engineer specialising in Python, Django and FastAPI. Leads software for the HTP humanoid robot — Whisper speech recognition, vision-language scene understanding, face recognition and the master control pipeline on embedded hardware. By day he builds Nepal's national weather forecast and flood early-warning platforms at NAXA Pvt. Ltd.",
        "links": [
            ("Site", "https://ram-tamang.com.np"),
            ("GitHub", "https://github.com/Ramtamang-2058"),
            ("LinkedIn", "https://www.linkedin.com/in/ram-tamang-a73241198"),
        ],
    },
    {
        "name": "Subash Sigdel",
        "role": "Robotics & AI Researcher",
        "photo": "img/opt/subash_sigdel_600.jpg",
        "bio": "Researcher in reinforcement learning and computer vision at NAAMII's A² Lab. Co-author of \"Segment Anything but Farms\" (WACV 2026 Workshop on Geospatial Computer Vision). At HTP he works on grounding vision-language models in physical robot action — teaching the machine to point at what it sees — alongside the 3D-printing pipeline and mechanical assembly.",
        "links": [
            ("Site", "https://subashsigdel.com.np"),
            ("GitHub", "https://github.com/subashsigdel"),
            ("LinkedIn", "https://www.linkedin.com/in/subash5/"),
            ("Scholar", "https://scholar.google.com/citations?user=rph8zrYAAAAJ&hl=en"),
        ],
    },
    {
        "name": "Bikash Tamang",
        "role": "Lab Assistant",
        "photo": "img/opt/bikash_tamang_600.jpg",
        "bio": "Keeps the lab running day to day: 3D-print part finishing, servo wiring and calibration, sensor mounting and test support across the humanoid and wheeled robot builds.",
        "links": [],
    },
]

PUBLICATIONS = [
    {
        "title": "Segment Anything but Farms: Comparing Segmentation Paradigms for Rural UAV Captured Ultra-High-Resolution Imagery",
        "authors": "Snehalraj Chugh, Dharmendra Singh Chaudhary, Subash Sigdel, Shubham Thapa, Lalit BC, Nishan Ghimire, Bipendra Basnyat, Nirmalya Roy",
        "venue": "WACV 2026 Workshop on Geospatial Computer Vision (GeoCV)",
        "date": "2026-02-01",
        "abstract": "Evaluates promptable segmentation paradigms — including the Segment Anything Model family — against fine-tuned baselines on ultra-high-resolution UAV imagery of rural farmland, where small objects, heavy class imbalance and massive image sizes break assumptions designed for natural photos.",
        "tags": ["Computer Vision", "Segmentation", "SAM", "UAV Imagery", "Remote Sensing"],
        "url": "https://openaccess.thecvf.com/content/WACV2026W/GeoCV/papers/Chugh_Segment_Anything_but_Farms_Comparing_Segmentation_Paradigms_for_Rural_UAV_WACVW_2026_paper.pdf",
    },
    {
        "title": "Classification in Machine Learning",
        "authors": "Subash Sigdel",
        "venue": "Independent research note",
        "date": "2022-04-05",
        "abstract": "A technical overview of classification — learning a function that maps feature sets to predefined class labels — surveying core algorithms and evaluation practice for pattern-recognition tasks.",
        "tags": ["Machine Learning", "Classification"],
        "url": "https://subashsigdel.com.np/Re/research.html",
    },
]

FAQ = [
    (
        "When was High Tech Pioneer founded?",
        "High Tech Pioneer (P) Ltd. was founded in 1984 in Dillibazar, Kathmandu, Nepal. It is described as Nepal's first commercial computer hardware company.",
    ),
    (
        "What was Nepal's first Devanagari computer?",
        "In December 1983, founder Muni Bahadur Sakya demonstrated a CP/M computer that could read and display Devanagari script, rendering the national anthem in Nepali. He received a national Science Award for the work.",
    ),
    (
        "Did High Tech Pioneer build Nepal's first supercomputer?",
        "Yes. On 17 May 2006 the lab publicly demonstrated a sixteen-node cluster running OpenMosix and OSCAR, described as Nepal's first supercomputer.",
    ),
    (
        "What is Kancha?",
        "Kancha is a voice-controlled InMoov humanoid robot built at the High Tech Pioneer lab in Kathmandu. It combines wake-word speech recognition, Whisper speech-to-text, GPT-4o-mini intent routing, computer vision and 26 servos, and chooses its response live rather than running a script.",
    ),
    (
        "Can visitors come to the lab?",
        f"Yes. The lab is in Dillibazar, Kathmandu. Students, engineers and researchers are welcome; call +977-1-4770284 or email info@hightechpioneer.com.np before visiting. Directions: {MAP_URL}.",
    ),
]

MACHINE_DATES = {
    "1973–79": "1973",
    "Dec 1983": "1983-12",
    "2004–05": "2004",
    "17 May 2006": "2006-05-17",
    "2010s": "2010",
    "2000s–today": "2000",
    "2020s": "2020",
}

ARCHIVE = [
    ("img/opt/supercomputer_1600.jpg", "Nepal's first supercomputer, 2006.", "Sixteen-node supercomputer cluster"),
    ("img/opt/ict_award_2012_1200.jpg", "ICT Business Excellence Award, CAN Federation, 2012.", "Muni Bahadur Sakya receiving the CAN ICT Business Excellence Award"),
    ("img/opt/cycle_generator_1400.jpg", "Bicycle generator — one of many side inventions.", "Bicycle-powered electricity generator invented by Muni Bahadur Sakya"),
    ("img/opt/office_certificates_1600.jpg", "The office wall — forty years of certificates.", "Muni Bahadur Sakya's office wall of certificates and awards"),
]

KANCHA_FACTS = [
    ("V6", "Current upgrade version"),
    ("26", "Servos — arms, hands, head, jaw"),
    ("30+", "Named physical gestures"),
    ("4", "Ultrasonic obstacle sensors"),
    ("4096", "Encoder counts per wheel rev"),
    ("2016", "Founder's ICT Pioneer Award — the lineage"),
]

KANCHA_LEGACY = [
    ("2004–05", "HTP Lab builds Nepal's first Nepali-speaking, obstacle-aware robot."),
    ("2016", "Founder Muni Bahadur Sakya receives the ICT Pioneer Award."),
    ("2026", "Kancha is running version 6 of its upgrade — rule-based robotics grown into LLM-driven embodied AI."),
]

KANCHA_PIPELINE = [
    ("01", "Wake word & speech", "An offline Vosk wake word opens a conversation window, then Whisper turns your speech into text — English today, Nepali in the works."),
    ("02", "LLM intent reasoning", "GPT-4o-mini routes every utterance to one of three intents — conversation, a vision query, or a physical gesture — and picks the response."),
    ("03", "Computer vision", "A Jetson Nano runs face recognition (InsightFace), live object detection (YOLOv8) and on-demand scene description (GPT-4o) — so Kancha knows who is in the room and what's on the table."),
    ("04", "Physical response", "26 servos across arms, hands, head and jaw perform the gesture; a wheeled base driven by an ESP32-S3 moves and turns, auto-stopping on obstacles."),
]

KANCHA_FEATURES = [
    ("Natural voice interaction", "Wake-word detection and Whisper speech-to-text; a 30-second window means you don't repeat the wake word mid-conversation. Say “Stop” anytime."),
    ("LLM-driven intent", "One model decides the response: a conversation, a vision lookup, or any of 30+ gestures — wave, handshake, fist bump, namaste, salute and more."),
    ("Continuous vision", "Face recognition, live YOLO object detection and on-demand GPT-4o scene description, all injected into every conversation as room awareness."),
    ("26-servo movement", "Arms, hands, fingers, head, eyes and jaw articulate naturally — including a jaw that moves for speech, and gesture libraries people actually use."),
    ("Mobile base with obstacle avoidance", "A single ESP32-S3 drives the motors and auto-stops on any of four ultrasonics; encoder- and gyroscope-based distance and heading tracking is in final calibration for full closed-loop navigation."),
    ("Built for Nepal", "Designed for students, museum and event visitors, and researchers exploring embodied AI — enough that a Nepali person can interact with it physically."),
]

KANCHA_SPECS = [
    ("Upgrade", "Version 6 — the currently running upgrade of the Kancha system"),
    ("Speech", "Whisper (speech-to-text) · gTTS / espeak (text-to-speech) · Vosk (offline wake word)"),
    ("Understanding", "GPT-4o-mini for intent routing and environment-aware conversation"),
    ("Vision", "InsightFace face recognition · YOLOv8 object detection · GPT-4o scene description on Jetson Nano"),
    ("Movement", "Arduino with dual 16-channel PCA9685 drivers · 26 servos across arms, hands, head, jaw"),
    ("Base", "ESP32-S3 · AS5600 magnetic encoders · gyroscope · 4× HC-SR04 ultrasonics"),
    ("Platform", "Open-source InMoov humanoid · ROS 2 (Jazzy) node graph grows alongside the monolith"),
]

KANCHA_BUILD = [
    ("img/robots/kancha_base_unit.jpeg", "The ESP32-S3 drive base — motors, encoders, gyro, ultrasonics.", "Kancha wheeled base unit"),
    ("img/robots/kancha_left_leg.jpeg", "Left leg, assembled.", "Kancha left leg"),
    ("img/robots/kancha_right_leg_design.jpeg", "Right leg — design detail.", "Kancha right leg design"),
    ("img/robots/kancha_palm.jpeg", "The palm and finger servos — part of the 26-servo upper body.", "Kancha palm and fingers"),
    ("img/robots/kancha_right_side_upper_view.jpeg", "Upper body, right side.", "Kancha upper body, right side view"),
    ("img/robots/kancha_head_camera_view.jpeg", "Head assembly — the camera that feeds the vision system.", "Kancha head with camera mount"),
    ("img/robots/kancha_upper_back_wiring.jpeg", "Upper-back wiring — two PCA9685 drivers on 26 servos.", "Kancha upper back wiring"),
    ("img/opt/assembling_after_print_upper_body_960.jpg", "Assembling the upper body after 3D printing.", "Assembling the upper body after 3D printing"),
]

PRODUCT_IMAGES = [
    ("img/robots/kancha_upper_front_view.jpeg", "Upper front view."),
    ("img/robots/kancha_base_unit.jpeg", "The ESP32-S3 drive base."),
    ("img/robots/kancha_palm.jpeg", "The palm and finger servos."),
    ("img/robots/kancha_head_camera_view.jpeg", "The head that feeds the vision system."),
    ("img/robots/kancha_upper_back_wiring.jpeg", "Two drivers on 26 servos."),
    ("img/robots/kancha_left_leg.jpeg", "Left leg, assembled."),
]

KANCHA_VISION = [
    ("Y1", "Out into the world", "Deploy in real demonstration settings — STEM education, exhibitions and public events — while improving durability, including encoder- and stepper-based servos."),
    ("Y2", "Speaks Nepali natively", "Extend native Nepali speech input and output, so Kancha holds a full conversation in Nepali — building on Whisper's multilingual support."),
    ("Y3", "Intelligence, decoupled", "Separate the AI decision layer from the humanoid body so the same reasoning adapts to other forms — starting with a lower-cost desktop version for schools."),
]

OPPORTUNITIES = [
    {
        "title": "Robotics & AI research",
        "tag": "Open position · Research",
        "ne": "रोबोटिक्स र AI अनुसन्धान",
        "copy": "Work inside the live robot build — speech, vision, LLM reasoning, embedded control or mechanical assembly. This is hands-on lab work, not a detached internship.",
        "skills": "Python · OpenCV / PyTorch · ROS 2 · Jetson Nano · ESP32 · 3D printing",
        "link": "robotics/kancha/",
    },
    {
        "title": "Business strategy & partnerships",
        "tag": "Open position · Strategy",
        "ne": "व्यवसाय रणनीति र साझेदारी",
        "copy": "Help turn forty years of prototypes into programs: research proposals, funding maps, university and industry partnerships, product strategy and public storytelling.",
        "skills": "Proposals · Funding research · Partnerships · Product strategy · Outreach",
        "link": "contact/",
    },
    {
        "title": "Research student workspace",
        "tag": "Open workspace · Students",
        "ne": "विद्यार्थी अनुसन्धान कार्यक्षेत्र",
        "copy": "Bring your own idea — even a rough one. We give you a bench, a mentor, access to the robot builds and a path from experiment to paper.",
        "skills": "Computer vision · ML · Speech · Embedded systems · Human-robot interaction",
        "link": "research/",
    },
    {
        "title": "Prototype-to-paper track",
        "tag": "Open call · Students & professionals",
        "ne": "प्रोटोटाइपदेखि पेपरसम्म",
        "copy": "Students and working professionals can build together here. We help shape the question, design the experiment, write the paper and prepare the idea for funding conversations.",
        "skills": "Experiment design · Datasets · Writing · Review · Funding readiness",
        "link": "#workspace",
    },
]

WORKSPACE_STEPS = [
    ("01", "Bring the idea", "A one-page note is enough: the problem, who it helps, what you want to build and what you already know. IT knowledge is welcome; curiosity and discipline matter more."),
    ("02", "Build at the bench", "Work with the lab team on a real prototype. Use the robots, the workshop and our parts — and learn the hardware as well as the model."),
    ("03", "Publish the work", "We guide the research path: question, baseline, experiment, dataset, figures, draft, internal review and submission to a journal or conference."),
    ("04", "Grow together", "Find collaborators, present to partners and shape a funding-ready plan. The goal is work that can continue here in Nepal, not a one-off demo."),
]

OPPORTUNITY_FAQ = [
    ("Who can join High Tech Pioneer?", "Students, researchers, engineers, designers and business-minded builders. Open roles and workspace places are agreed by conversation — send a short note about who you are and what you want to build."),
    ("Do I need IT knowledge?", "For robotics, AI and research workspace roles, working knowledge of Python, computer vision, machine learning or embedded systems helps. For strategy and partnership roles, research writing and funding understanding matter more."),
    ("Can I bring my own research idea?", "Yes. The research student workspace exists for ideas brought in by students and professionals. Bring a rough proposal; we help turn it into an experiment and a paper."),
    ("Will you help publish a paper?", "Yes. We guide experiment design, datasets, figures, writing, review and submission. Authorship follows the actual contribution of each person."),
    ("Is funding guaranteed?", "No. We help make an idea funding-ready — clear problem, prototype, evidence and team — and introduce it to partners. Funding depends on the reviewers and programs involved."),
    ("Can professionals work with the lab?", "Yes. Working professionals, independent builders and small teams are welcome to collaborate on projects that can also become publishable work."),
    ("Can I visit the museum?", f"Yes. For the first time in Nepal, we are opening the lab to everyone: Kancha, the AI wheeled robot, the Devanagari computer story, the supercomputer archive and working hardware from four decades. Call or email before you come. Directions: {MAP_URL}."),
]

MUSEUM_ITEMS = [
    ("img/opt/kancha_front_1400.jpg", "Kancha", "The LLM-driven humanoid — listen, reason, see, move."),
    ("img/opt/hand_assembling_1400.jpg", "Robot workshop", "Servos, fingers and 3D-printed parts on the bench."),
    ("img/opt/supercomputer_1600.jpg", "Supercomputer archive", "Sixteen nodes that made Nepal's first cluster."),
    ("img/opt/office_certificates_1600.jpg", "Forty years of awards", "Certificates from RONAST, CAN and the ICT awards."),
    ("img/opt/cycle_generator_1400.jpg", "Side inventions", "The bicycle generator and other practical detours."),
    ("img/opt/robot_after_3d_print_1400.jpg", "Printed frame", "Where every humanoid build begins."),
]


def e(value: object) -> str:
    return html.escape(str(value), quote=True)


def tx(language: str, nepali: str, english: str) -> str:
    return nepali if language == "ne" else english


def href(depth: int, path: str = "") -> str:
    return f"{'../' * depth}{path}" or ("./" if depth == 0 else "../")


def static(depth: int, path: str) -> str:
    return f"{'../' * depth}static/{path}"


def absolute(path: str = "") -> str:
    return f"{BASE_URL}/{path}"


def absolute_image(path: str) -> str:
    return f"{BASE_URL}/static/{path}"


def ld(data: object) -> str:
    return '<script type="application/ld+json">\n' + json.dumps(data, indent=2, ensure_ascii=False) + "\n</script>"


def machine_date(year: str) -> str:
    return MACHINE_DATES.get(year, year[:4])


def breadcrumb_html(depth: int, items: list[tuple[str, str | None]]) -> str:
    root = "../" * depth
    parts = ['<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>']
    for label, path in items:
        if path is None:
            parts.append(f'<li aria-current="page">{e(label)}</li>')
        else:
            href = f"{root}{path}" if path else (root if depth else "./")
            parts.append(f'<li><a href="{e(href)}">{e(label)}</a></li>')
    parts.append("</ol></nav>")
    return "".join(parts)


def img(depth: int, path: str, alt: str, width: int | None = None, height: int | None = None, eager: bool = False, cssclass: str = "") -> str:
    parts = [f'src="{e(static(depth, path))}"', f'alt="{e(alt)}"']
    if width:
        parts.append(f'width="{width}"')
    if height:
        parts.append(f'height="{height}"')
    if eager:
        parts.append('fetchpriority="high"')
    else:
        parts.append('loading="lazy"')
    if cssclass:
        parts.append(f'class="{e(cssclass)}"')
    return f'<img {" ".join(parts)}>'


def organization_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": ORG_ID,
        "name": "High Tech Pioneer (P) Ltd.",
        "alternateName": ["High Tech Pioneer Nepal", "Hi-Tech Pioneer Pvt. Ltd."],
        "foundingDate": "1984",
        "foundingLocation": {"@type": "Place", "name": "Dillibazar, Kathmandu, Nepal", "hasMap": MAP_URL},
        "location": {"@type": "Place", "name": "High Tech Pioneer Lab", "address": {"@type": "PostalAddress", "streetAddress": "Dillibazar", "addressLocality": "Kathmandu", "addressCountry": "NP"}, "hasMap": MAP_URL},
        "url": BASE_URL,
        "logo": f"{BASE_URL}/static/img/apple-touch-icon.png",
        "image": absolute_image("img/opt/muni_sakya_portrait_900.jpg"),
        "description": "Nepal's first commercial computer hardware company, founded in 1984 in Dillibazar, Kathmandu. It demonstrated the first Devanagari-script computer (1983) and Nepal's first supercomputer (2006), and now builds humanoid robots and applied AI.",
        "email": "info@hightechpioneer.com.np",
        "telephone": ["+977-1-4770284", "+977-1-4770472"],
        "areaServed": [
            {"@type": "City", "name": "Kathmandu"},
            {"@type": "Country", "name": "Nepal"},
        ],
        "knowsAbout": [
            "Computer hardware",
            "Devanagari computing",
            "High performance computing",
            "Humanoid robotics",
            "Computer vision",
            "Speech recognition",
            "Applied AI",
        ],
        "sameAs": [
            "https://en.wikipedia.org/wiki/Muni_Sakya",
            "https://www.recordnepal.com/meet-muni-bahadur-shakya-a-pioneering-nepali-computer-scientist",
            "https://www.can.org.np/page/12",
        ],
        "contactPoint": {
            "@type": "ContactPoint",
            "contactType": "general inquiries",
            "telephone": "+977-1-4770284",
            "email": "info@hightechpioneer.com.np",
            "availableLanguage": ["en", "ne"],
        },
        "address": {"@type": "PostalAddress", "streetAddress": "Dillibazar", "addressLocality": "Kathmandu", "addressCountry": "NP"},
        "founder": {"@id": MUNI_ID},
    }


def website_schema(language: str = "ne") -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": f"{BASE_URL}/#website",
        "name": SITE_NAME,
        "url": absolute(),
        "inLanguage": ["ne", "en"] if language == "ne" else "en",
        "publisher": {"@id": ORG_ID},
    }


def founder_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Person",
        "@id": MUNI_ID,
        "name": "Muni Bahadur Sakya",
        "birthDate": "1942",
        "birthPlace": {"@type": "Place", "name": "Patan, Nepal"},
        "jobTitle": "Founder & CEO",
        "worksFor": {"@id": ORG_ID},
        "image": absolute_image("img/opt/founder_with_supercomputer_1400.jpg"),
        "description": "Nepali computer engineer who built Nepal's first microcomputer (1979), the first Devanagari-script computer (1983) and Nepal's first supercomputer (2006).",
        "award": [
            "National Science Award for Devanagari computing",
            "RONAST honour (2005)",
            "CAN Federation ICT Business Excellence Award (2012)",
            "ICT Pioneer Award (2016)",
        ],
        "sameAs": [
            "https://en.wikipedia.org/wiki/Muni_Sakya",
            "https://www.recordnepal.com/meet-muni-bahadur-shakya-a-pioneering-nepali-computer-scientist",
            "https://www.can.org.np/page/12",
            "https://www.linkedin.com/in/muni-sakya-6a530574/",
        ],
    }


def publication_schema() -> dict:
    items = []
    for index, pub in enumerate(PUBLICATIONS, start=1):
        item = {
            "@type": "ScholarlyArticle",
            "headline": pub["title"],
            "author": [{"@type": "Person", "name": name.strip()} for name in pub["authors"].split(",")],
            "datePublished": pub["date"],
            "publisher": {"@type": "Organization", "name": pub["venue"]},
            "abstract": pub["abstract"],
            "url": pub["url"],
        }
        items.append({"@type": "ListItem", "position": index, "item": item})
    return {"@context": "https://schema.org", "@type": "ItemList", "@id": f"{absolute('research/')}#publications", "itemListElement": items}


def breadcrumb_schema(items: list[tuple[str, str | None]]) -> dict:
    elements = []
    for position, (label, path) in enumerate(items, start=1):
        entry = {"@type": "ListItem", "position": position, "name": label}
        if path is not None:
            entry["item"] = absolute(path)
        elements.append(entry)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": elements}


def kancha_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Thing",
        "@id": KANCHA_ID,
        "name": "Kancha",
        "alternateName": "Kancha AI Humanoid Robot",
        "description": "A voice-controlled InMoov humanoid robot built at the High Tech Pioneer lab in Kathmandu. It is running version 6 of its upgrade and uses wake-word speech recognition, Whisper speech-to-text, GPT-4o-mini intent routing, InsightFace and YOLOv8 vision, and 26 servos to answer with conversation, gestures or movement.",
        "image": absolute_image("img/opt/kancha_front_1400.jpg"),
        "url": absolute("robotics/kancha/"),
        "additionalProperty": [
            {"@type": "PropertyValue", "name": "Upgrade version", "value": "6"},
            {"@type": "PropertyValue", "name": "Servos", "value": "26"},
            {"@type": "PropertyValue", "name": "Named gestures", "value": "30+"},
            {"@type": "PropertyValue", "name": "Ultrasonic obstacle sensors", "value": "4"},
            {"@type": "PropertyValue", "name": "Encoder counts per wheel revolution", "value": "4096"},
        ],
    }


def webpage_schema(page_type: str, path: str, name: str, description: str, image: str, about: dict | None = None, mentions: list[dict] | None = None, language: str = "ne") -> dict:
    schema = {
        "@context": "https://schema.org",
        "@type": page_type,
        "@id": f"{absolute(path)}#webpage",
        "url": absolute(path),
        "name": name,
        "description": description,
        "isPartOf": {"@id": f"{BASE_URL}/#website"},
        "inLanguage": ["ne", "en"] if language == "ne" else "en",
        "primaryImageOfPage": {"@type": "ImageObject", "url": absolute_image(image)},
        "dateModified": LAST_MODIFIED,
    }
    if about is not None:
        schema["about"] = about
    if mentions:
        schema["mentions"] = mentions
    return schema


def faq_schema(items: list[tuple[str, str]] | None = None, path: str = "contact/") -> dict:
    entries = items if items is not None else FAQ
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": f"{absolute(path)}#faq",
        "mainEntity": [
            {"@type": "Question", "name": question, "acceptedAnswer": {"@type": "Answer", "text": answer}}
            for question, answer in entries
        ],
    }


def render_page(
    path: str,
    title: str,
    description: str,
    content: str,
    depth: int,
    current: str | None = None,
    og_title: str | None = None,
    og_description: str | None = None,
    og_image: str = "img/opt/muni_sakya_portrait_900.jpg",
    og_image_alt: str = "Muni Bahadur Sakya, founder of High Tech Pioneer Nepal",
    extra_head: str = "",
    body_class: str = "",
    robots: str = "index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1",
    page_schema: dict | None = None,
    breadcrumbs: list[tuple[str, str | None]] | None = None,
    language: str = "ne",
    nav_prefix: str = "",
    language_href: str = "",
    alternate_path: str | None = None,
) -> str:
    root = "../" * depth
    home_href = href(depth, nav_prefix) if nav_prefix else (root if depth else "./")
    canonical = absolute(path)
    if alternate_path is None:
        alternate_path = f"en/{path}" if path else "en/"
    native_path = "" if language == "en" else path
    english_path = path if language == "en" else alternate_path
    native_path = native_path.removeprefix("en/")
    english_path = english_path if english_path.startswith("en/") else f"en/{english_path}"
    nav_links = []
    for label, url in NAV:
        link = href(depth, f"{nav_prefix}{url}")
        active = ' aria-current="page"' if current == url else ""
        extra = ' class="nav-contact"' if label == "Contact" else ""
        nav_links.append(f'<a href="{e(link)}"{active}{extra}>{e(label)}</a>')
    mobile_links = []
    for label, url in NAV:
        link = href(depth, f"{nav_prefix}{url}")
        active = ' aria-current="page"' if current == url else ""
        mobile_links.append(f'<a href="{e(link)}"{active}>{e(label)}</a>')
    language_label = "English" if language == "ne" else "नेपाली / मिश्रित"
    language_link = f'<a class="language-switch" href="{e(language_href)}" lang="{"en" if language == "ne" else "ne"}">{e(language_label)} <span aria-hidden="true">↗</span></a>'

    structured = ""
    if page_schema is not None:
        structured += ld(page_schema)
    if breadcrumbs:
        structured += ld(breadcrumb_schema(breadcrumbs))
    main_content = breadcrumb_html(depth, breadcrumbs) + content if breadcrumbs else content
    html_lang = "en" if language == "en" else "ne"
    locale = "en_US" if language == "en" else "ne_NP"

    head = f'''<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="author" content="High Tech Pioneer Nepal (P) Ltd.">
<meta name="robots" content="{e(robots)}">
<meta name="theme-color" content="#071018">
<link rel="stylesheet" href="{e(static(depth, "css/site.css"))}">
<link rel="icon" type="image/svg+xml" href="{e(static(depth, "img/logo.svg"))}">
<link rel="icon" type="image/png" sizes="32x32" href="{e(static(depth, "img/opt/favicon_32.png"))}">
<link rel="shortcut icon" href="{e(static(depth, "img/favicon.ico"))}">
<link rel="apple-touch-icon" href="{e(static(depth, "img/apple-touch-icon.png"))}">
<link rel="canonical" href="{e(canonical)}">
<link rel="alternate" hreflang="ne" href="{e(absolute(native_path))}">
<link rel="alternate" hreflang="en" href="{e(absolute(english_path))}">
<link rel="alternate" hreflang="x-default" href="{e(absolute(native_path))}">
<link rel="sitemap" type="application/xml" href="{e(absolute("sitemap.xml"))}">
<link rel="alternate" type="text/plain" href="{e(absolute("llms.txt"))}" title="LLM-readable site index">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(SITE_NAME)}">
<meta property="og:locale" content="{locale}">
<meta property="og:title" content="{e(og_title or title)}">
<meta property="og:description" content="{e(og_description or description)}">
<meta property="og:url" content="{e(canonical)}">
<meta property="og:image" content="{e(absolute_image(og_image))}">
<meta property="og:image:alt" content="{e(og_image_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(og_title or title)}">
<meta name="twitter:description" content="{e(og_description or description)}">
<meta name="twitter:image" content="{e(absolute_image(og_image))}">
{ld(organization_schema())}
{ld(website_schema(language))}
{structured}
{extra_head}
</head>
<body class="{e(body_class)}">
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="shell header-row">
    <a class="brand" href="{e(home_href)}">
      <span class="brand-mark" aria-hidden="true">HTP</span>
      <span class="brand-name">High Tech Pioneer<small>Kathmandu · est. 1984</small></span>
    </a>
    <nav class="site-nav" aria-label="Main navigation">{''.join(nav_links)}</nav>
    {language_link}
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav"><span class="nav-toggle-box" aria-hidden="true"><span></span><span></span></span><span class="sr-only">Menu</span></button>
  </div>
</header>
<div class="mobile-nav" id="mobile-nav" hidden>{''.join(mobile_links)}{language_link}</div>
<main id="main">{main_content}</main>
<footer class="site-footer">
  <div class="shell footer-grid">
    <div class="footer-intro">
      <p class="footer-brand">High Tech Pioneer <small>(P) Ltd.</small></p>
      <p class="footer-note">Nepal's first commercial computer hardware company. First Devanagari computer, 1983. First supercomputer, 2006.</p>
      <p class="footer-stamp">BUILT IN KATHMANDU · SINCE 1984</p>
    </div>
    <div><h2 class="footer-heading">Site</h2><ul>
      <li><a href="{e(href(depth, f"{nav_prefix}robotics/kancha/"))}">Kancha humanoid robot</a></li>
      <li><a href="{e(href(depth, f"{nav_prefix}about/"))}">History &amp; people</a></li>
      <li><a href="{e(href(depth, f"{nav_prefix}research/"))}">Research</a></li>
      <li><a href="{e(href(depth, f"{nav_prefix}opportunities/"))}">Open roles &amp; workspace</a></li>
      <li><a href="{e(href(depth, f"{nav_prefix}contact/"))}">Contact &amp; visits</a></li>
    </ul></div>
    <div><h2 class="footer-heading">Visit</h2><ul>
      <li>Dillibazar, Kathmandu, Nepal</li>
      <li><a href="{e(MAP_URL)}" rel="noopener">Google Maps directions</a></li>
      <li><a href="tel:+97714770284">+977-1-4770284</a></li>
      <li><a href="tel:+97714770472">+977-1-4770472</a></li>
      <li><a href="mailto:info@hightechpioneer.com.np">info@hightechpioneer.com.np</a></li>
    </ul></div>
    <div><h2 class="footer-heading">Elsewhere</h2><ul>
      <li><a href="https://en.wikipedia.org/wiki/Muni_Sakya" rel="noopener">Muni Sakya on Wikipedia</a></li>
      <li><a href="https://github.com/Ramtamang-2058" rel="noopener">Build log on GitHub</a></li>
    </ul></div>
  </div>
  <div class="shell footer-legal"><p>© <span id="year">2026</span> High Tech Pioneer Nepal (P) Ltd.</p><p>Kathmandu · Nepal · 27.7°N 85.3°E</p></div>
</footer>
<script src="{e(static(depth, "js/site.js"))}" defer></script>
</body>
</html>
'''
    return head


def section_head(kicker: str, heading: str, lede: str | None = None, index: str | None = None) -> str:
    number = f'<span class="section-index">{e(index)}</span>' if index else ""
    lead = f'<p class="lede">{e(lede)}</p>' if lede else ""
    return f'<header class="section-head">{number}<p class="kicker"><span class="kicker-dot"></span>{e(kicker)}</p><h2>{e(heading)}</h2>{lead}</header>'


def answer_panel(title: str, rows: list[tuple[str, str]]) -> str:
    items = "".join(f'<div class="answer-item"><h3>{e(question)}</h3><p>{e(answer)}</p></div>' for question, answer in rows)
    return f'<section class="answer-panel"><div class="shell"><h2 class="sr-only">{e(title)}</h2><p class="card-label"><span class="kicker-dot"></span>{e(title)}</p><div class="answer-grid">{items}</div></div></section>'


def faq_block(entries: list[tuple[str, str]] | None = None, kicker: str = "Questions we get asked", heading: str = "Straight answers.", index: str = "02") -> str:
    entries = entries if entries is not None else FAQ
    items = "".join(f'<div class="faq-item"><h3>{e(question)}</h3><p>{e(answer)}</p></div>' for question, answer in entries)
    return f'<section class="section section-alt" id="faq"><div class="shell">{section_head(kicker, heading, index=index)}<div class="faq-list">{items}</div></div></section>'


def factband(depth: int, facts: list[tuple[str, str]]) -> str:
    items = "".join(f'<div class="fact"><strong>{e(value)}</strong><span>{e(label)}</span></div>' for value, label in facts)
    return f'<section class="factband" aria-label="Key facts"><div class="shell factband-row">{items}</div></section>'


def cta(depth: int, kicker: str, heading: str, copy: str, link: str, label: str) -> str:
    return f'''<section class="cta-band"><div class="shell cta-inner">
<div><p class="kicker kicker-light"><span class="kicker-dot"></span>{e(kicker)}</p><h2>{e(heading)}</h2><p>{e(copy)}</p></div>
<a class="button button-dark" href="{e(link)}">{e(label)} <span aria-hidden="true">↗</span></a>
</div></section>'''


def museum_section(depth: int, language: str, prefix: str = "") -> str:
    items = "".join(
        f'<article class="museum-item">{img(depth, path, title + " — " + caption)}<div><h3>{e(title)}</h3><p>{e(caption)}</p></div></article>'
        for path, title, caption in MUSEUM_ITEMS
    )
    return f'''<section class="section section-alt" id="museum"><div class="shell">
<header class="section-head"><span class="section-index">06</span><p class="kicker"><span class="kicker-dot"></span>{e(tx(language, "नेपालको पहिलो खुला प्रयोगशाला संग्रहालय", "Nepal's first open lab museum"))}</p>
<h2>{e(tx(language, "सबैलाई हेर्न, बुझ्न र बनाउन आउनुहोस्।", "Everyone is welcome to look, learn and build."))}</h2>
<p class="lede">{e(tx(language, "पहिलो पटक नेपालमा, हामी प्रयोगशाला सबैका लागि खोल्दैछौँ — कान्छा, AI रोबोट, देवनागरी कम्प्युटर, सुपरकम्प्युटर र चालीस वर्षका उपकरणहरू एउटै ठाउँमा।", "For the first time in Nepal, we are opening the lab to everyone — Kancha, the AI wheeled robot, the Devanagari computer story, the supercomputer archive and working hardware from four decades."))}</p></header>
<div class="museum-grid">{items}</div>
<p><a class="text-link" href="{e(href(depth, f"{prefix}contact/"))}">{e(tx(language, "भ्रमणको समय माग्नुहोस्", "Arrange a visit"))} <span aria-hidden="true">→</span></a></p>
</div></section>'''


def opportunity_cards(depth: int, language: str, prefix: str = "") -> str:
    cards = []
    for item in OPPORTUNITIES:
        link = item["link"]
        target = link if link.startswith("#") else href(depth, f"{prefix}{link}")
        cards.append(f'''<article class="opportunity-card"><p class="card-label">{e(item["tag"])}</p>
<h3 lang="ne">{e(item["ne"])}</h3><h4>{e(item["title"])}</h4><p>{e(item["copy"])}</p>
<p class="opportunity-skills">{e(item["skills"])}</p><a class="text-link" href="{e(target)}">{e(tx(language, "थाहा पाउनुहोस्", "Explore this"))} <span aria-hidden="true">→</span></a></article>''')
    return f'<div class="opportunity-grid">{"".join(cards)}</div>'


def workspace_section(language: str) -> str:
    titles = [
        tx(language, "विचार ल्याउनुहोस्", "Bring the idea"),
        tx(language, "बेन्चमा बनाउनुहोस्", "Build at the bench"),
        tx(language, "काम प्रकाशित गर्नुहोस्", "Publish the work"),
        tx(language, "सँगै बढ्नुहोस्", "Grow together"),
    ]
    steps = "".join(
        f'<li class="workspace-step"><span class="pipe-step">{e(step)}</span><div><h3>{e(titles[index])}</h3><p>{e(body)}</p></div></li>'
        for index, (step, _, body) in enumerate(WORKSPACE_STEPS)
    )
    return f'''<section class="section section-alt" id="workspace"><div class="shell">
<header class="section-head"><span class="section-index">02</span><p class="kicker"><span class="kicker-dot"></span>{e(tx(language, "विद्यार्थी र पेशेवरका लागि खुला कार्यक्षेत्र", "Open workspace for students & professionals"))}</p>
<h2>{e(tx(language, "तपाईँको विचार — हाम्रो बेन्च, सल्लाह र प्रकाशनको बाटो।", "Your idea — our bench, mentors and a path to publication."))}</h2>
<p class="lede">{e(tx(language, "हामी पहिलो पटक नेपालमा विद्यार्थी, अनुसन्धानकर्ता र पेशेवरहरूलाई एउटै कार्यक्षेत्रमा आमन्त्रित गर्दैछौँ। तपाईँको विचारलाई प्रोटोटाइप, पेपर र कोषको लागि तयार योजनामा बदल्न मद्दत गर्छौँ।", "For the first time in Nepal, we are inviting students, researchers and professionals into one open workspace. We help turn an idea into a prototype, a paper and a funding-ready plan."))}</p></header>
<ol class="workspace-steps">{steps}</ol>
</div></section>'''


def story_cards(depth: int) -> str:
    cards = []
    for story in STORIES:
        media_src = static(depth, story["src"])
        if story["type"] == "video":
            visual = f'''<a class="story-media story-video" data-video href="{e(media_src)}" aria-label="Play video: {e(story["title"])}">
<video preload="none" muted playsinline data-src="{e(media_src)}" poster="{e(static(depth, story["poster"]))}"></video>
<span class="story-play" aria-hidden="true">▶</span></a>'''
        else:
            visual = f'<a class="story-media" href="{e(media_src)}">{img(depth, story["src"], story["title"])}</a>'
        cards.append(f'<figure class="story">{visual}<figcaption><strong>{e(story["title"])}</strong><span>{e(story["caption"])}</span></figcaption></figure>')
    return f'''<div class="stories-wrap">
<button class="stories-arrow" type="button" data-scroll="-1" aria-label="Scroll stories back">←</button>
<div class="stories" data-stories>{''.join(cards)}</div>
<button class="stories-arrow" type="button" data-scroll="1" aria-label="Scroll stories forward">→</button>
</div>'''


def pub_items(depth: int, publications: list[dict], full: bool = False) -> str:
    items = []
    for pub in publications:
        year = pub["date"][:4]
        title = f'<a href="{e(pub["url"])}" rel="noopener">{e(pub["title"])}</a>'
        abstract = f'<p class="pub-abstract">{e(pub["abstract"])}</p>' if full else ""
        tags = ""
        if full and pub.get("tags"):
            tags = '<p class="pub-tags">' + "".join(f'<span>{e(tag)}</span>' for tag in pub["tags"]) + "</p>"
        items.append(f'<li class="pub"><p class="pub-venue">{e(pub["venue"])} · {e(year)}</p><h2 class="pub-title">{title}</h2><p class="pub-authors">{e(pub["authors"])}</p>{abstract}{tags}</li>')
    return "".join(items)


def home_content(depth: int, language: str = "ne", prefix: str = "") -> str:
    return f'''<section class="hero hero-home"><div class="shell hero-grid">
<div class="hero-copy">
<p class="kicker"><span class="kicker-dot"></span>{e(tx(language, "Dillibazar, Kathmandu · १९८४ देखि", "Dillibazar, Kathmandu · Established 1984"))}</p>
<h1 lang="{'ne' if language == 'ne' else 'en'}">{e(tx(language, "कम्प्युटरलाई नेपाली पढ्न सिकाउने कम्पनी।", "The company that taught the computer to read Nepali."))}</h1>
<p class="lede">{e(tx(language, "१९८३ मा मुनि बहादुर सक्याले देवनागरी पढ्न सक्ने पहिलो कम्प्युटर देखाउनुभयो। १९८४ मा उहाँले हाइटेक पाइयोनर खोल्नुभयो — नेपालको पहिलो कम्प्युटर हार्डवेयर कम्पनी। आज पनि हामी काठमाडौँमै बनाउँछौँ।", "In 1983, Muni Bahadur Sakya demonstrated the first computer that could read and display Devanagari script. In 1984 he founded High Tech Pioneer — Nepal's first commercial computer hardware company. We have been building at home ever since."))}</p>
<div class="actions"><a class="button" href="{e(href(depth, f"{prefix}about/"))}">{e(tx(language, "चालीस वर्षका पहिलोहरू", "Four decades of firsts"))} <span aria-hidden="true">→</span></a><a class="button button-ghost" href="{e(href(depth, f"{prefix}robotics/kancha/"))}">{e(tx(language, "कान्छालाई भेट्नुहोस्", "Meet Kancha, our robot"))}</a></div>
<p class="hero-footnote">{e(tx(language, "०१ / देवनागरीदेखि ह्युमनोइडसम्म · काम गर्ने प्रयोगशाला", "01 / From Devanagari to humanoids · A working lab"))}</p>
</div>
<figure class="hero-figure frame">
{img(depth, "img/opt/muni_sakya_portrait_900.jpg", "Muni Bahadur Sakya, founder of High Tech Pioneer, in his Kathmandu office", 900, 600, eager=True)}
<figcaption><span>Muni Bahadur Sakya</span> — founder. Nepal's first microcomputer (1979), the first Devanagari computer (1983), Nepal's first supercomputer (2006).</figcaption>
</figure>
</div></section>
{answer_panel("High Tech Pioneer in brief", [
    ("Who are they?", "High Tech Pioneer (P) Ltd. is a Kathmandu hardware company founded in 1984 in Dillibazar — Nepal's first commercial computer hardware company."),
    ("What did they build first?", "Founder Muni Bahadur Sakya demonstrated the first computer that could read and display Devanagari script in December 1983."),
    ("What are they building now?", "The lab builds Kancha, a voice-controlled InMoov humanoid robot, and an AI wheeled robot on Jetson Nano."),
    ("Where is the lab?", "Dillibazar, Kathmandu, Nepal. Visitors are welcome by arrangement."),
])}
{factband(depth, HOME_FACTS)}
<section class="section" id="now"><div class="shell">
{section_head("What we build now", "Two robots, one lab.", index="01")}
<div class="project-grid">
<article class="project-card">
{img(depth, "img/opt/kancha_front_1400.jpg", "Kancha, the InMoov humanoid robot built at the High Tech Pioneer lab", 1400, 1050)}
<div class="project-body"><p class="card-label">Robotics / Embodied AI</p><h3><a href="{e(href(depth, f"{prefix}robotics/kancha/"))}">Kancha — InMoov humanoid robot</a></h3>
<p>A life-size, 3D-printed humanoid built and programmed in Kathmandu. Whisper speech recognition for Nepali and English, a vision-language model for scene understanding, face and emotion recognition, and a Python master control system with graceful fallbacks — a robot that sees, listens and answers.</p>
<p class="project-meta">Software lead: Ram Kumar Tamang · Research: Subash Sigdel · Hardware: lab team</p>
<p><a class="text-link" href="{e(href(depth, f"{prefix}robotics/kancha/"))}">How Kancha works <span aria-hidden="true">→</span></a></p></div>
</article>
<article class="project-card">
{img(depth, "img/opt/hand_assembling_1400.jpg", "Calibrating the mechanical hand of the humanoid robot", 1400, 788)}
<div class="project-body"><p class="card-label">Edge AI / Computer vision</p><h3>AI wheeled robot</h3>
<p>An autonomous mobile platform on NVIDIA Jetson Nano: real-time object detection, voice commands, visitor recognition and ultrasonic obstacle avoidance — engineered end-to-end in Nepal for Nepali users.</p>
<p class="project-meta">Edge AI · Computer vision · Devanagari speech</p></div>
</article>
</div>
<div class="labnotes">
<figure>{img(depth, "img/opt/labnote_encoder_calibration_1400.jpg", "Hand-written calculations of radius values from magnetic encoder readings", 1400, 1050)}<figcaption>Lab note — deriving radius values from magnetic encoder readings.</figcaption></figure>
<figure>{img(depth, "img/opt/labnote_wheel_revolution_1400.jpg", "Working out wheel revolution counts for robot odometry", 1400, 1050)}<figcaption>Lab note — wheel revolution counts for odometry.</figcaption></figure>
</div>
</div></section>
<section class="section section-alt" id="stories"><div class="shell">
{section_head("From the workshop", "Live from Dillibazar.", index="02")}
{story_cards(depth)}
<p class="stories-hint">Videos open directly from the lab archive — assembly and handshake tests. Click a frame to play.</p>
</div></section>
<section class="section" id="heritage"><div class="shell heritage-grid">
<figure class="heritage-figure frame">{img(depth, "img/opt/supercomputer_1600.jpg", "Nepal's first supercomputer, a sixteen-node cluster built by Muni Bahadur Sakya", 1600, 1067)}
<figcaption>Nepal's first supercomputer — sixteen commodity machines clustered with OpenMosix and OSCAR, demonstrated 17 May 2006.</figcaption></figure>
<div class="heritage-copy">
<p class="kicker"><span class="kicker-dot"></span>Heritage</p>
<h2>We were building computers here before it was obvious.</h2>
<p>A hand-soldered microcomputer in 1979. Devanagari on screen in 1983. Nineteen Nepali-language computers for the Agriculture Development Bank in 1985. A computer-card factory in 1995. A speaking Nepali robot in 2005. Each one happened because a small team refused to accept that hardware had to be imported.</p>
<p>That instinct is unchanged. The tools are better now — 3D printers, embedded GPUs, open models — but the method is the same: build it here, make it work, write down what we learn.</p>
<a class="text-link" href="{e(href(depth, f"{prefix}about/"))}">Read the full timeline <span aria-hidden="true">→</span></a>
</div></div></section>
<section class="section section-alt" id="latest-research"><div class="shell">
{section_head("Research", "Published by our people.", index="03")}
<ul class="pub-list">{pub_items(depth, PUBLICATIONS[:2])}</ul>
<a class="text-link" href="{e(href(depth, f"{prefix}research/"))}">All publications <span aria-hidden="true">→</span></a>
</div></section>
{museum_section(depth, language, prefix)}
{cta(depth, tx(language, "खुला भूमिकाहरू", "Open roles"), tx(language, "सँगै बनाऔँ।", "Build with us."), tx(language, "अनुसन्धान, रणनीति र विद्यार्थी कार्यक्षेत्र — सबैका लागि ढोका खुला छ।", "Research, strategy and a student workspace — the door is open to everyone."), href(depth, f"{prefix}opportunities/"), tx(language, "अवसरहरू हेर्नुहोस्", "See open roles"))}
'''


def about_content(depth: int, language: str = "ne", prefix: str = "") -> str:
    timeline = "".join(
        f'<li class="milestone"><time class="milestone-year" datetime="{e(machine_date(year))}">{e(year)}</time><div class="milestone-body"><h3>{e(title)}</h3><p>{e(body)}</p></div></li>'
        for year, title, body in MILESTONES
    )
    archive = "".join(
        f'<figure>{img(depth, path, alt)}<figcaption>{e(caption)}</figcaption></figure>'
        for path, caption, alt in ARCHIVE
    )
    team = []
    for person in TEAM:
        links = "".join(f'<a href="{e(url)}" rel="noopener">{e(label)}</a>' for label, url in person["links"])
        link_block = f'<p class="team-links">{links}</p>' if links else ""
        team.append(f'<article class="team-card">{img(depth, person["photo"], person["name"] + ", " + person["role"])}<div class="team-body"><p class="card-label">{e(person["role"])}</p><h3>{e(person["name"])}</h3><p class="team-bio">{e(person["bio"])}</p>{link_block}</div></article>')
    return f'''<section class="page-head"><div class="shell"><p class="kicker"><span class="kicker-dot"></span>{e(tx(language, "हाम्रो इतिहास", "About / History &amp; People"))}</p><h1>{e(tx(language, "काठमाडौँमै बनाउँदै, चालीस वर्ष।", "Forty years of building in Kathmandu."))}</h1><p class="lede">{e(tx(language, "एउटा सानो प्रयोगशाला, लामो सम्झना, र हार्डवेयर आफैँ बनाउने बानी।", "A small lab, a long memory, and a habit of making the hardware itself."))}</p></div></section>
{answer_panel("Who founded High Tech Pioneer?", [
    ("Founder", "Muni Bahadur Sakya, born in Patan in 1942, founded High Tech Pioneer in Dillibazar, Kathmandu in 1984."),
    ("Firsts", "He built Nepal's first microcomputer (1979), the first Devanagari-script computer (1983) and Nepal's first supercomputer (2006)."),
    ("Recognition", "RONAST honour (2005), CAN ICT Business Excellence Award (2012) and ICT Pioneer Award (2016)."),
    ("Today", "The lab is building Kancha, an LLM-driven humanoid robot, and an AI wheeled robot."),
])}
<section class="section"><div class="shell founder-grid">
<figure class="founder-figure frame">{img(depth, "img/opt/founder_with_supercomputer_1400.jpg", "Muni Bahadur Sakya standing beside Nepal's first supercomputer", 1400, 933)}
<figcaption><span>Muni Bahadur Sakya</span> with the sixteen-node cluster he built — 2006.</figcaption></figure>
<div class="founder-copy"><p class="kicker"><span class="kicker-dot"></span>The founder</p><h2>Muni Bahadur Sakya</h2>
<p class="lede">Born in Patan in 1942. Radio engineering in Calcutta (1962), computer engineering in England (1970), mainframes in France — then home, to build.</p>
<p>He assembled Nepal's first microcomputer in 1979 from parts gathered across three continents. In December 1983 his CP/M machine displayed the national anthem in Devanagari script — the first computer to read Nepali — earning a national Science Award. He founded High Tech Pioneer in 1984, opened Nepal's first computer-card factory in 1995, built a Nepali-speaking robot in 2005 and demonstrated the country's first supercomputer in May 2006.</p>
<p>Honoured by RONAST (2005), the CAN Federation ICT Business Excellence Award (2012) and the ICT Pioneer Award (2016). His work is documented by <a href="https://en.wikipedia.org/wiki/Muni_Sakya" rel="noopener">Wikipedia</a>, <a href="https://www.recordnepal.com/meet-muni-bahadur-shakya-a-pioneering-nepali-computer-scientist" rel="noopener">The Record</a> and <a href="https://www.can.org.np/page/12" rel="noopener">CAN Federation</a>.</p>
</div></div></section>
<section class="section section-alt" id="timeline"><div class="shell">
{section_head("Timeline", "Firsts, year by year.", index="01")}
<ol class="timeline">{timeline}</ol>
</div></section>
<section class="section" id="gallery"><div class="shell">
{section_head("Archive", "Kept working, kept everything.", index="02")}
<div class="archive-grid">{archive}</div>
</div></section>
<section class="section section-alt" id="people"><div class="shell">
{section_head("People", "Who's here now.", index="03")}
<div class="team-grid">{''.join(team)}</div>
</div></section>
{cta(depth, tx(language, "१९८४ देखि", "Since 1984"), tx(language, "प्रयोगशाला आउनुहोस्।", "Visit the lab."), tx(language, "दिल्लीबजार, काठमाडौँ। विद्यार्थी, इन्जिनियर र अनुसन्धानकर्ताहरू सबै स्वागत छन्।", "Dillibazar, Kathmandu. Students, engineers and researchers welcome."), href(depth, f"{prefix}contact/"), tx(language, "सम्पर्क गर्नुहोस्", "Get in touch"))}
'''


def research_content(depth: int, language: str = "ne", prefix: str = "") -> str:
    return f'''<section class="page-head"><div class="shell"><p class="kicker"><span class="kicker-dot"></span>{e(tx(language, "अनुसन्धान", "Research"))}</p><h1>{e(tx(language, "हामी के प्रकाशित गर्छौँ।", "What we publish."))}</h1>
<p class="lede">{e(tx(language, "हाम्रो टोलीका कागजात र नोटहरू। हामी सार्वजनिक रूपमा प्रमाणित काम मात्र सूचीबद्ध गर्छौँ — सम्मेलन कार्यवाही वा खुला पहुँचका कागजातहरू।", "Selected papers and notes by our team members. We only list work with a public, verifiable record — conference proceedings or openly accessible documents."))}</p></div></section>
{answer_panel("Our research in brief", [
    ("What we list", "Open, verifiable papers and notes authored by people who work at the High Tech Pioneer lab."),
    ("Topics", "Computer vision, segmentation, UAV imagery, machine learning and robotics."),
    ("Attribution", "Papers belong to their named authors and collaborators; High Tech Pioneer is a hardware lab."),
])}
<section class="section"><div class="shell">
<ul class="pub-list pub-list-full">{pub_items(depth, PUBLICATIONS, full=True)}</ul>
<aside class="collab-note"><p class="card-label">Note on authorship</p><h2>Open work, named people.</h2><p>These publications belong to their individual authors; several were written in collaboration with universities and research institutes rather than under the company's name. High Tech Pioneer is, at heart, a hardware lab — we list this work because it is open, verifiable, and carried by people who build here.</p></aside>
</div></section>
{workspace_section(language)}
{cta(depth, tx(language, "खुला कार्यक्षेत्र", "Open workspace"), tx(language, "तपाईँको विचार ल्याउनुहोस्।", "Bring your idea."), tx(language, "विद्यार्थी र पेशेवरहरूका लागि अनुसन्धान, प्रकाशन र वृद्धिको बाटो खुला छ।", "Research, publication and growth paths are open to students and professionals."), href(depth, f"{prefix}opportunities/"), tx(language, "अवसरहरू हेर्नुहोस्", "See opportunities"))}
'''


def contact_content(depth: int, language: str = "ne", prefix: str = "") -> str:
    return f'''<section class="page-head"><div class="shell"><p class="kicker"><span class="kicker-dot"></span>{e(tx(language, "सम्पर्क / प्रयोगशाला भ्रमण", "Contact / Lab visits"))}</p><h1>{e(tx(language, "ढोका खुला छ।", "The door is open."))}</h1><p class="lede">{e(tx(language, "दिल्लीबजार, काठमाडौँ — चालीस वर्षका मेसिनहरू एउटै कार्यशालामा।", "Dillibazar, Kathmandu — forty years of machines in one workshop."))}</p></div></section>
<section class="section"><div class="shell contact-grid">
<div class="contact-block"><p class="card-label">Address</p><h2>Find the workshop</h2><address>High Tech Pioneer (P) Ltd.<br>Dillibazar, Kathmandu<br>Nepal</address>
<p class="contact-note">The workshop, the robots and the archive of forty years of machines are all in one place. Call ahead if you want the tour.</p>
<p><a class="text-link" href="{e(MAP_URL)}" rel="noopener">Directions to the lab <span aria-hidden="true">→</span></a></p></div>
<div class="contact-block"><p class="card-label">Phone</p><h2>Call the lab</h2><ul class="contact-list">
<li><a href="tel:+97714770284">+977-1-4770284</a></li>
<li><a href="tel:+97714770472">+977-1-4770472</a></li>
<li><a href="tel:+9779864252381">+977-9864252381</a><span>mobile / WhatsApp</span></li>
</ul></div>
<div class="contact-block"><p class="card-label">Email</p><h2>Write to us</h2><ul class="contact-list"><li><a href="mailto:info@hightechpioneer.com.np">info@hightechpioneer.com.np</a></li></ul>
<p class="contact-note">For internships, research collaboration or press — one line about who you are and what you'd like to build.</p></div>
<div class="contact-block"><p class="card-label">Internships</p><h2>Come build something</h2><p>We take a small number of interns each year to work directly on the robot builds: 3D printing, servo calibration, computer vision and speech systems. Most of our past interns came through word of mouth — a short email is enough.</p></div>
</div></section>
{faq_block()}
{museum_section(depth, language, prefix)}
{cta(depth, tx(language, "संग्रहालय भ्रमण", "Museum visit"), tx(language, "सबैलाई स्वागत छ।", "Everyone is welcome."), tx(language, "कान्छा, AI रोबोट, देवनागरी कम्प्युटर र सुपरकम्प्युटर आर्काइव हेर्न फोन वा इमेल गर्नुहोस्।", "Call or email to see Kancha, the AI robot, the Devanagari computer and the supercomputer archive."), "tel:+97714770284", tx(language, "फोन गर्नुहोस्", "Call the lab"))}
'''


def kancha_content(depth: int, language: str = "ne", prefix: str = "") -> str:
    legacy = "".join(f'<li><span>{e(year)}</span><p>{e(text)}</p></li>' for year, text in KANCHA_LEGACY)
    pipeline = "".join(f'<li><span class="pipe-step">{e(step)}</span><div><h3>{e(title)}</h3><p>{e(body)}</p></div></li>' for step, title, body in KANCHA_PIPELINE)
    features = "".join(f'<article class="feature-card"><span class="feature-no">{e(str(index)).zfill(2)}</span><h3>{e(title)}</h3><p>{e(body)}</p></article>' for index, (title, body) in enumerate(KANCHA_FEATURES, start=1))
    specs = "".join(f'<div class="spec"><span class="spec-label">{e(label)}</span><p>{e(value)}</p></div>' for label, value in KANCHA_SPECS)
    build = "".join(f'<figure>{img(depth, path, alt)}<figcaption>{e(caption)}</figcaption></figure>' for path, caption, alt in KANCHA_BUILD)
    product_images = "".join(f'<figure>{img(depth, path, caption)}<figcaption>{e(caption)}</figcaption></figure>' for path, caption in PRODUCT_IMAGES)
    vision = "".join(f'<li><span class="pipe-step">{e(step)}</span><div><h3>{e(title)}</h3><p>{e(body)}</p></div></li>' for step, title, body in KANCHA_VISION)
    return f'''<section class="page-head"><div class="shell"><p class="kicker"><span class="kicker-dot"></span>{e(tx(language, "रोबोटिक्स / InMoov ह्युमनोइड · संस्करण ६", "Robotics / InMoov Humanoid · Version 6"))}</p><h1>Kancha.</h1>
<p class="lede">{e(tx(language, "कान्छा अहिले आफ्नो अपग्रेडको संस्करण ६ मा चलिरहेको छ। यो काठमाडौँको हाइटेक पाइयोनर प्रयोगशालामा बनेको आवाज-नियन्त्रित ह्युमनोइड रोबोट हो — सुन्छ, कोठा हेर्छ, र कुरा, इशारा वा चालले जवाफ दिन्छ।", "Kancha is currently running version 6 of its upgrade. It is a voice-controlled humanoid robot built at the High Tech Pioneer Lab in Kathmandu — it hears you, sees the room, and answers with conversation, a gesture or a movement."))}</p></div></section>
{answer_panel("Kancha in brief", [
    ("Current version", "Kancha is running version 6 of its upgrade."),
    ("What it is", "Kancha is a life-size, 3D-printed InMoov humanoid robot built and programmed at the High Tech Pioneer lab in Kathmandu."),
    ("How it decides", "A wake word and Whisper speech-to-text feed GPT-4o-mini, which chooses conversation, a vision query or one of 30+ physical gestures in the moment."),
    ("How it sees", "A Jetson Nano runs InsightFace face recognition, YOLOv8 object detection and GPT-4o scene description."),
    ("How it moves", "26 servos drive the body; an ESP32-S3 wheeled base uses four ultrasonic sensors to stop at obstacles."),
])}
<section class="section"><div class="shell kancha-hero">
<figure class="kancha-hero-figure frame">{img(depth, "img/opt/kancha_front_1400.jpg", "Kancha, the InMoov humanoid robot — upper body with head, arms and torso built at the HTP Lab", 1400, 1050, eager=True)}</figure>
<div class="kancha-hero-copy"><p class="kicker"><span class="kicker-dot"></span>The robot that reasons in the moment</p><h2>Not scripted. <span class="accent-text">Decided live.</span></h2>
<p>Kancha listens for a wake word, converts your speech to text, and uses a large language model to decide <em>how</em> to respond — as conversation, a vision query, or one of 30+ physical gestures. Most InMoov builds worldwide run pre-scripted routines; Kancha's behaviour is chosen in the moment, not looked up from a script.</p>
<p>Built on the open-source InMoov platform, it addresses a gap in Nepal's robotics landscape by integrating real-time voice, LLM reasoning, computer vision and physical response into a single working pipeline.</p>
<div class="actions"><a class="button" href="#features">What it does</a><a class="button button-ghost" href="#build">See the build</a></div>
</div></div></section>
{factband(depth, KANCHA_FACTS)}
<section class="legacy-strip"><div class="shell legacy-row"><div class="legacy-head"><p class="kicker kicker-light"><span class="kicker-dot"></span>Built on a Nepali legacy</p><h2>From a speaking robot to one that reasons.</h2></div><ol class="legacy-steps">{legacy}</ol></div></section>
<section class="section section-alt" id="how"><div class="shell">
{section_head("How it works", "One continuous pipeline: hear → think → see → move.", index="01")}
<ol class="pipeline">{pipeline}</ol>
</div></section>
<section class="section" id="features"><div class="shell">
{section_head("Key features", "What Kancha can actually do.", index="02")}
<div class="feature-grid">{features}</div>
</div></section>
<section class="section section-alt"><div class="shell">
{section_head("Technology", "The stack behind the smile.", index="03")}
<div class="spec-grid">{specs}</div>
</div></section>
<section class="section" id="legacy"><div class="shell kancha-hero reverse">
<figure class="kancha-hero-figure frame">{img(depth, "img/robots/kancha_upper_front_view.jpeg", "Front upper view of the Kancha humanoid robot", 960, 1280)}</figure>
<div class="kancha-hero-copy"><p class="kicker"><span class="kicker-dot"></span>Why it stands out</p><h2>A Nepali successor to Nepal's first robot.</h2>
<p>Kancha is built at HTP Lab, the same lab founded by <strong>Muni Bahadur Sakya</strong> — Nepal's first computer scientist, who built a Nepali-speaking, obstacle-aware robot in 2004–05 and received the ICT Pioneer Award in 2016.</p>
<p>Kancha continues that lineage — from rule-based robotics to LLM-driven reasoning — a small team working with open hardware to build something otherwise mostly demonstrated by well-funded laboratories abroad.</p>
</div></div></section>
<section class="section section-alt" id="build"><div class="shell">
{section_head("Anatomy of the build", "Every part earned its place by hand.", "What looks like a friendly face is a stack of quietly hard-won engineering — a wheeled base that measures its own distance, legs milled to fit, hands with independent fingers, and a head whose camera doubles as its eyes. A portrait of the build, part by part.", index="04")}
<div class="build-grid">{build}</div>
</div></section>
<section class="section" id="media"><div class="shell">
{section_head("Product media", "Kancha in action.", "Demo footage and fresh photos straight from the lab — Kancha listening, reasoning and moving in real time.", index="05")}
<div class="nomination-video"><video controls playsinline preload="metadata" poster="{e(static(depth, "img/opt/kancha_front_1400.jpg"))}" src="{e(static(depth, "videos/handshke_robot.mp4"))}"></video><p class="nomination-note">Kancha in action — hear, think, see, move.</p></div>
<div class="build-grid">{product_images}</div>
<p class="nomination-share"><span>Share Kancha:</span><code><a href="{e(href(depth, f"{prefix}share/kancha-media/"))}">hightechpioneer.com.np/share/kancha-media</a></code></p>
</div></section>
<section class="section section-alt"><div class="shell">
{section_head("Three-year vision", "Where Kancha is headed.", index="06")}
<ol class="pipeline">{vision}</ol>
</div></section>
{cta(depth, tx(language, "आउनुहोस्", "Come by"), tx(language, "कान्छालाई भेट्नुहोस्।", "Meet Kancha."), tx(language, "संस्करण ६ मा चलिरहेको कान्छा हेर्न विद्यार्थी, इन्जिनियर र अनुसन्धानकर्ताहरू सबै स्वागत छन्।", "See Kancha on version 6 — students, engineers and researchers are all welcome."), href(depth, f"{prefix}contact/"), tx(language, "प्रयोगशाला आउनुहोस्", "Visit the lab"))}
'''


def share_content(depth: int, language: str = "ne", prefix: str = "") -> str:
    images = "".join(f'<figure>{img(depth, path, caption)}<figcaption>{e(caption)}</figcaption></figure>' for path, caption in PRODUCT_IMAGES)
    return f'''<div class="shell share-page">
<a class="share-brand" href="{e(href(depth, prefix))}"><span class="brand-mark" aria-hidden="true">HTP</span><span>High Tech Pioneer<small>Kathmandu · est. 1984</small></span></a>
<p class="kicker"><span class="kicker-dot"></span>{e(tx(language, "रोबोटिक्स / उत्पादन मिडिया · संस्करण ६", "Robotics / Product media · Version 6"))}</p>
<h1>Kancha — AI Humanoid Robot</h1>
<p class="lede">{e(tx(language, "कान्छा संस्करण ६ मा चलिरहेको छ। यो आवाज-नियन्त्रित ह्युमनोइड हो — सुन्छ, कोठा हेर्छ, र कुरा, इशारा वा चालले जवाफ दिन्छ।", "Kancha is running on version 6. It is a voice-controlled humanoid that hears you, sees the room, and answers with conversation, a gesture or a movement."))}</p>
<div class="share-video"><video controls playsinline preload="metadata" poster="{e(static(depth, "img/opt/kancha_front_1400.jpg"))}" src="{e(static(depth, "videos/handshke_robot.mp4"))}"></video><p>Kancha in action — hear, think, see, move.</p></div>
<h2>From the build</h2><div class="gallery">{images}</div>
<p class="share-foot">High Tech Pioneer Nepal (P) Ltd. · Dillibazar, Kathmandu · <a href="{e(href(depth, f"{prefix}robotics/kancha/"))}">More about Kancha</a> · <a href="{e(href(depth, prefix))}">hightechpioneer.com.np</a></p>
</div>
'''


def not_found_content(depth: int, language: str = "ne", prefix: str = "") -> str:
    return f'''<section class="not-found"><div class="shell">
<p class="kicker"><span class="kicker-dot"></span>{e(tx(language, "त्रुटि ४०४ / बेन्चबाहिर", "Error 404 / Off the bench"))}</p>
<h1>{e(tx(language, "यो पृष्ठ छैन।", "That page doesn't exist."))}</h1>
<p class="lede">{e(tx(language, "तपाईँले खोजेको मेसिन सारिएको, नाम बदलिएको वा अझै बेन्चमै हुन सक्छ।", "The machine you're looking for may have been moved, renamed or still be on the workbench."))}</p>
<div class="actions"><a class="button" href="{e(href(depth, prefix))}">{e(tx(language, "घर जानुहोस्", "Go home"))}</a><a class="button button-ghost" href="{e(href(depth, f"{prefix}robotics/kancha/"))}">{e(tx(language, "कान्छालाई भेट्नुहोस्", "Meet Kancha"))}</a></div>
<ul class="not-found-links"><li><a href="{e(href(depth, f"{prefix}about/"))}">{e(tx(language, "इतिहास र मानिसहरू", "History &amp; people"))}</a></li><li><a href="{e(href(depth, f"{prefix}research/"))}">{e(tx(language, "अनुसन्धान", "Research"))}</a></li><li><a href="{e(href(depth, f"{prefix}opportunities/"))}">{e(tx(language, "अवसरहरू", "Opportunities"))}</a></li><li><a href="{e(href(depth, f"{prefix}contact/"))}">{e(tx(language, "सम्पर्क", "Contact"))}</a></li></ul>
</div></section>
'''


def opportunities_content(depth: int, language: str = "ne", prefix: str = "") -> str:
    return f'''<section class="page-head"><div class="shell"><p class="kicker"><span class="kicker-dot"></span>{e(tx(language, "अवसर / खुला भूमिकाहरू", "Opportunities / Open roles"))}</p><h1>{e(tx(language, "सँगै केही राम्रो बनाऔँ।", "Let's build something better together."))}</h1>
<p class="lede">{e(tx(language, "पहिलो पटक नेपालमा, हामी विद्यार्थी, पेशेवर र अनुसन्धानकर्ताहरूलाई खुला प्रयोगशालामा आमन्त्रित गर्दैछौँ। IT ज्ञान, व्यवसाय रणनीति वा आफ्नै विचार — सबैका लागि ठाउँ छ।", "For the first time in Nepal, we are opening the lab to students, professionals and researchers. IT knowledge, business strategy or your own idea — there is room for all of it."))}</p></div></section>
{answer_panel(tx(language, "अवसरहरू एक नजरमा", "Opportunities at a glance"), [
    (tx(language, "खुला भूमिकाहरू", "Open roles"), tx(language, "रोबोटिक्स र AI अनुसन्धान, व्यवसाय रणनीति र साझेदारी।", "Robotics and AI research, business strategy and partnerships.")),
    (tx(language, "विद्यार्थी कार्यक्षेत्र", "Student workspace"), tx(language, "आफ्नो विचार ल्याउनुहोस्; बेन्च, सल्लाह र प्रकाशनको बाटो पाउनुहोस्।", "Bring your idea; get a bench, a mentor and a path to publication.")),
    (tx(language, "पेशेवरहरू", "Professionals"), tx(language, "काम गर्ने पेशेवर र साना टोलीहरू पनि सहकार्य गर्न सक्छन्।", "Working professionals and small teams can collaborate too.")),
    (tx(language, "कोष", "Funding"), tx(language, "हामी विचारलाई कोष-तयार बनाउँछौँ; कोष प्राप्ति guaranteed हुँदैन।", "We help make ideas funding-ready; funding itself is not guaranteed.")),
])}
<section class="section"><div class="shell">
{section_head(tx(language, "खुला भूमिकाहरू", "Open positions"), tx(language, "हामीसँग काम गर्नुहोस्।", "Work with us."), tx(language, "यी भूमिकाहरू वार्तालापबाट तय हुन्छन् — छोटो परिचय र के बनाउन चाहनुहुन्छ भन्ने एक लाइन पर्याप्त छ।", "These roles are agreed by conversation — a short introduction and one line about what you want to build is enough."), index="01")}
{opportunity_cards(depth, language, prefix)}
</div></section>
{workspace_section(language)}
<section class="section"><div class="shell">
{section_head(tx(language, "सबैका लागि खुला", "Open to everyone"), tx(language, "नेपालमै पहिलो पटक।", "A first for Nepal."), tx(language, "कान्छा संस्करण ६ मा चलिरहेको छ; हामी प्रयोगशाला र संग्रहालय सबैलाई देखाउन चाहन्छौँ।", "Kancha is running on version 6, and we want everyone to see the lab and the museum."), index="03")}
<div class="museum-grid">{''.join(f'<article class="museum-item">{img(depth, path, title + " — " + caption)}<div><h3>{e(title)}</h3><p>{e(caption)}</p></div></article>' for path, title, caption in MUSEUM_ITEMS)}</div>
</div></section>
{faq_block(OPPORTUNITY_FAQ, tx(language, "सोधिने प्रश्नहरू", "Questions we get asked"), tx(language, "स्पष्ट जवाफ।", "Straight answers."), "04")}
{cta(depth, tx(language, "पहिलो कदम", "First step"), tx(language, "एक लाइन लेख्नुहोस्।", "Send one line."), tx(language, "को तपाईँ, के विचार र के बनाउन चाहनुहुन्छ — बाँकी हामीसँगै गर्छौँ।", "Who you are, your idea and what you want to build — we take it from there."), href(depth, f"{prefix}contact/"), tx(language, "सम्पर्क गर्नुहोस्", "Contact the lab"))}
'''


def sitemap() -> str:
    pages = [
        ("", "1.0"), ("robotics/kancha/", "0.9"), ("about/", "0.8"),
        ("research/", "0.7"), ("opportunities/", "0.7"), ("contact/", "0.6"),
        ("share/kancha-media/", "0.5"),
    ]
    entries = []
    for language_paths in (pages, [(f"en/{path}", priority) for path, priority in pages]):
        for path, priority in language_paths:
            native = path.removeprefix("en/")
            english = path if path.startswith("en/") else f"en/{path}"
            alternates = (
                f'<xhtml:link rel="alternate" hreflang="ne" href="{e(absolute(native))}"/>'
                f'<xhtml:link rel="alternate" hreflang="en" href="{e(absolute(english))}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{e(absolute(native))}"/>'
            )
            entries.append(f'<url><loc>{e(absolute(path))}</loc><lastmod>{LAST_MODIFIED}</lastmod>{alternates}<priority>{priority}</priority></url>')
    urls = "".join(entries)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n'


def robots() -> str:
    agents = ["Googlebot", "Bingbot", "OAI-SearchBot", "Claude-SearchBot", "PerplexityBot", "*"]
    groups = "\n\n".join(f"User-agent: {agent}\nAllow: /" for agent in agents)
    return f"{groups}\n\nSitemap: {absolute('sitemap.xml')}\n"


def llms_txt() -> str:
    lines = [
        "# High Tech Pioneer Nepal",
        "",
        "> Nepal's first commercial computer hardware company, founded in 1984 in Dillibazar, Kathmandu. Home of the first Devanagari computer (1983), Nepal's first supercomputer (2006), and today Kancha, an AI humanoid robot.",
        "",
        "## Key facts",
        "",
        "- Founded: 1984, Dillibazar, Kathmandu, Nepal.",
        "- Founder: Muni Bahadur Sakya, born 1942 in Patan.",
        "- 1979: Nepal's first microcomputer, assembled from parts sourced across three countries.",
        "- December 1983: first computer able to read and display Devanagari script.",
        "- 1995: Nepal's first commercial computer-card manufacturer.",
        "- 17 May 2006: Nepal's first supercomputer, a sixteen-node OpenMosix/OSCAR cluster.",
        "- Today: Kancha, a voice-controlled InMoov humanoid robot running version 6 of its upgrade, and an AI wheeled robot.",
        "- Open roles: robotics and AI research, business strategy and partnerships, research student workspace, prototype-to-paper track.",
        "- Visits: Nepal's first open lab museum — Kancha, AI robots, Devanagari computing and the supercomputer archive.",
        "- Languages: mixed Nepali/English default; full English version under /en/.",
        f"- Contact: info@hightechpioneer.com.np, +977-1-4770284.",
        f"- Lab map: {MAP_URL}.",
        "",
        "## Pages",
        "",
        f"- [Home]({absolute()}): company overview, current robots, workshop stories.",
        f"- [Kancha]({absolute('robotics/kancha/')}): how the humanoid robot hears, reasons, sees and moves.",
        f"- [History & People]({absolute('about/')}): founder biography, full timeline and team.",
        f"- [Research]({absolute('research/')}): verifiable papers and notes by team members.",
        f"- [Open roles & workspace]({absolute('opportunities/')}): IT research, business strategy, student ideas, paper guidance and funding readiness.",
        f"- [Contact]({absolute('contact/')}): address, phones, email, visits and internships.",
        f"- [Kancha media]({absolute('share/kancha-media/')}): video and build photos.",
        f"- [English edition]({absolute('en/')}): complete English version of the site.",
        "",
        "Last reviewed: 2026-12-15.",
        "",
    ]
    return "\n".join(lines)


def llms_full_txt() -> str:
    lines = [llms_txt(), "## Timeline", ""]
    for year, title, body in MILESTONES:
        lines.append(f"- {year} — {title}: {body}")
    lines.extend(["", "## Team", ""])
    for person in TEAM:
        lines.append(f"- {person['name']} — {person['role']}: {person['bio']}")
    lines.extend(["", "## Publications", ""])
    for pub in PUBLICATIONS:
        lines.append(f"- {pub['title']} ({pub['venue']}, {pub['date']}). Authors: {pub['authors']}. {pub['url']}")
    lines.extend(["", "## Open roles & workspace", ""])
    for item in OPPORTUNITIES:
        lines.append(f"- {item['title']}: {item['copy']} Skills: {item['skills']}")
    for question, answer in OPPORTUNITY_FAQ:
        lines.append(f"- Q: {question} A: {answer}")
    lines.append("")
    return "\n".join(lines)


def write(path: str, content: str) -> None:
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def write_english_page(
    path: str,
    title: str,
    description: str,
    content: str,
    depth: int,
    current: str | None,
    og_title: str,
    og_description: str,
    og_image: str,
    og_image_alt: str,
    body_class: str,
    page_schema: dict | None,
    breadcrumbs: list[tuple[str, str | None]] | None = None,
    extra_head: str = "",
    robots: str = "index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1",
) -> None:
    en_breadcrumbs = [(label, f"en/{url}" if url is not None else None) for label, url in breadcrumbs] if breadcrumbs else None
    destination = f"en/{path}" if path.endswith(".html") else (f"en/{path}index.html" if path else "en/index.html")
    write(destination, render_page(
        path=f"en/{path}",
        title=title,
        description=description,
        content=content,
        depth=depth,
        current=current,
        og_title=og_title,
        og_description=og_description,
        og_image=og_image,
        og_image_alt=og_image_alt,
        extra_head=extra_head,
        body_class=body_class,
        robots=robots,
        page_schema=page_schema,
        breadcrumbs=en_breadcrumbs,
        language="en",
        nav_prefix="en/",
        language_href=href(depth, ""),
        alternate_path=path,
    ))


def build() -> None:
    write("index.html", render_page(
        path="",
        title="High Tech Pioneer Nepal — Robotics & AI Lab in Kathmandu since 1984",
        description="Nepal's first computer hardware company (1984): first Devanagari computer, first supercomputer in Nepal. Today we build humanoid robots and AI in Kathmandu.",
        content=home_content(0),
        depth=0,
        current="",
        og_title="High Tech Pioneer Nepal — Pioneering technology since 1984",
        og_description="First Devanagari computer (1983), Nepal's first supercomputer (2006), and today Kancha, an AI humanoid robot built in Kathmandu.",
        og_image="img/opt/founder_with_supercomputer_1400.jpg",
        og_image_alt="Muni Bahadur Sakya beside Nepal's first supercomputer, a sixteen-node cluster",
        body_class="page-home",
        language_href=href(0, "en/"),
        page_schema=webpage_schema(
            "WebPage", "", "High Tech Pioneer Nepal — Robotics & AI Lab in Kathmandu",
            "Nepal's first computer hardware company (1984): first Devanagari computer, first supercomputer in Nepal. Today we build humanoid robots and AI in Kathmandu.",
            "img/opt/founder_with_supercomputer_1400.jpg",
            about={"@id": ORG_ID},
            mentions=[{"@id": MUNI_ID}, {"@id": KANCHA_ID}],
        ),
    ))
    write("about/index.html", render_page(
        path="about/",
        title="History & People — Muni Bahadur Sakya and High Tech Pioneer Nepal",
        description="Nepal's first microcomputer (1979), first Devanagari computer (1983) and first supercomputer (2006) — the story of Muni Bahadur Sakya and the team today.",
        content=about_content(1),
        depth=1,
        current="about/",
        og_title="Forty years of building in Kathmandu — High Tech Pioneer history",
        og_description="From Nepal's first microcomputer in 1979 to its first supercomputer in 2006: the story of Muni Bahadur Sakya and the High Tech Pioneer team.",
        og_image="img/opt/founder_with_supercomputer_1400.jpg",
        og_image_alt="Muni Bahadur Sakya standing beside Nepal's first supercomputer",
        extra_head=ld(founder_schema()),
        body_class="page-about",
        language_href=href(1, "en/about/"),
        page_schema=webpage_schema(
            "AboutPage", "about/", "History & People — High Tech Pioneer Nepal",
            "Nepal's first microcomputer (1979), first Devanagari computer (1983) and first supercomputer (2006) — the story of Muni Bahadur Sakya and the team today.",
            "img/opt/founder_with_supercomputer_1400.jpg",
            about={"@id": MUNI_ID},
            mentions=[{"@id": ORG_ID}],
        ),
        breadcrumbs=[("Home", ""), ("History & People", None)],
    ))
    write("research/index.html", render_page(
        path="research/",
        title="Research Papers — Robotics, Vision & AI · High Tech Pioneer Nepal",
        description="Robotics, computer vision and machine learning papers by High Tech Pioneer team members, published with universities and institutes. Open work from Nepal.",
        content=research_content(1),
        depth=1,
        current="research/",
        og_title="Research by the High Tech Pioneer team",
        og_description="Robotics, computer vision and machine learning papers from people who build at the High Tech Pioneer lab in Kathmandu.",
        og_image="img/opt/labnote_encoder_calibration_1400.jpg",
        og_image_alt="Hand-written lab notes deriving radius values from encoder readings",
        extra_head=ld(publication_schema()),
        body_class="page-research",
        language_href=href(1, "en/research/"),
        page_schema={
            **webpage_schema(
                "CollectionPage", "research/", "Research Papers — High Tech Pioneer Nepal",
                "Robotics, computer vision and machine learning papers by High Tech Pioneer team members, published with universities and institutes.",
                "img/opt/labnote_encoder_calibration_1400.jpg",
                about={"@id": ORG_ID},
            ),
            "mainEntity": {"@id": f"{absolute('research/')}#publications"},
        },
        breadcrumbs=[("Home", ""), ("Research", None)],
    ))
    write("contact/index.html", render_page(
        path="contact/",
        title="Contact & Lab Visits — High Tech Pioneer, Dillibazar, Kathmandu",
        description="Visit the High Tech Pioneer lab in Dillibazar, Kathmandu. Phone, WhatsApp and email for lab tours, robotics and AI internships, collaboration and press.",
        content=contact_content(1),
        depth=1,
        current="contact/",
        og_title="Visit the High Tech Pioneer lab in Kathmandu",
        og_description="Lab tours, robotics and AI internships, research collaboration and press — call, WhatsApp or email the team in Dillibazar, Kathmandu.",
        og_image="img/opt/kancha_front_1400.jpg",
        og_image_alt="Kancha, the humanoid robot at the High Tech Pioneer lab",
        extra_head=ld(faq_schema()),
        body_class="page-contact",
        language_href=href(1, "en/contact/"),
        page_schema=webpage_schema(
            "ContactPage", "contact/", "Contact & Lab Visits — High Tech Pioneer",
            "Visit the High Tech Pioneer lab in Dillibazar, Kathmandu. Phone, WhatsApp and email for lab tours, robotics and AI internships, collaboration and press.",
            "img/opt/kancha_front_1400.jpg",
            about={"@id": ORG_ID},
        ),
        breadcrumbs=[("Home", ""), ("Contact", None)],
    ))
    write("robotics/kancha/index.html", render_page(
        path="robotics/kancha/",
        title="Kancha — AI Humanoid Robot Built in Nepal · High Tech Pioneer",
        description="Kancha is a voice-controlled InMoov humanoid robot built in Kathmandu: Whisper speech, LLM reasoning, face and object recognition, and 26 servos.",
        content=kancha_content(2),
        depth=2,
        current="robotics/kancha/",
        og_title="Kancha — an AI humanoid robot built in Nepal",
        og_description="It hears you, sees the room and answers with conversation, a gesture or a movement. Built at the High Tech Pioneer lab in Kathmandu.",
        og_image="img/opt/kancha_front_1400.jpg",
        og_image_alt="Kancha, the InMoov humanoid robot built at the High Tech Pioneer lab",
        extra_head=ld(kancha_schema()),
        body_class="page-kancha",
        language_href=href(2, "en/robotics/kancha/"),
        page_schema=webpage_schema(
            "WebPage", "robotics/kancha/", "Kancha — AI Humanoid Robot Built in Nepal",
            "Kancha is a voice-controlled InMoov humanoid robot built in Kathmandu: Whisper speech, LLM reasoning, face and object recognition, and 26 servos.",
            "img/opt/kancha_front_1400.jpg",
            about={"@id": KANCHA_ID},
            mentions=[{"@id": ORG_ID}, {"@id": MUNI_ID}],
        ),
        breadcrumbs=[("Home", ""), ("Kancha", None)],
    ))
    write("share/kancha-media/index.html", render_page(
        path="share/kancha-media/",
        title="Kancha — Product Media · High Tech Pioneer",
        description="Watch Kancha, the AI humanoid robot built at the High Tech Pioneer lab in Kathmandu — demo video and photos from the build.",
        content=share_content(2),
        depth=2,
        og_title="Kancha — AI Humanoid Robot built in Nepal",
        og_description="Demo video and build photos of Kancha, a voice-controlled humanoid robot from the High Tech Pioneer lab, Kathmandu.",
        og_image="img/opt/kancha_front_1400.jpg",
        og_image_alt="Kancha, the InMoov humanoid robot built at the High Tech Pioneer lab",
        body_class="page-share",
        language_href=href(2, "en/share/kancha-media/"),
        page_schema=webpage_schema(
            "WebPage", "share/kancha-media/", "Kancha — Product Media",
            "Demo video and build photos of Kancha, a voice-controlled humanoid robot from the High Tech Pioneer lab, Kathmandu.",
            "img/opt/kancha_front_1400.jpg",
            about={"@id": KANCHA_ID},
        ),
        breadcrumbs=[("Home", ""), ("Kancha media", None)],
    ))
    write("opportunities/index.html", render_page(
        path="opportunities/",
        title="Open Roles & Research Workspace — High Tech Pioneer Nepal",
        description="Open robotics and AI research roles, business strategy partnerships, a research student workspace, paper guidance and funding-ready project support in Kathmandu.",
        content=opportunities_content(1),
        depth=1,
        current="opportunities/",
        og_title="Open roles, research workspace and museum visits — High Tech Pioneer",
        og_description="Students, researchers and professionals can bring ideas to the lab, build prototypes, publish papers and prepare for funding.",
        og_image="img/opt/hand_assembling_1400.jpg",
        og_image_alt="Robot hand assembly on the workbench at the High Tech Pioneer lab",
        extra_head=ld(faq_schema(OPPORTUNITY_FAQ, path="opportunities/")),
        body_class="page-opportunities",
        language_href=href(1, "en/opportunities/"),
        page_schema={
            **webpage_schema(
                "WebPage", "opportunities/", "Open Roles & Research Workspace — High Tech Pioneer",
                "Open robotics and AI research roles, business strategy partnerships, a research student workspace, paper guidance and funding-ready project support in Kathmandu.",
                "img/opt/hand_assembling_1400.jpg",
                about={"@id": ORG_ID},
            ),
            "mainEntity": {"@id": f"{absolute('opportunities/')}#faq"},
        },
        breadcrumbs=[("Home", ""), ("Open Roles", None)],
    ))
    write("404.html", render_page(
        path="404.html",
        title="Page not found — High Tech Pioneer Nepal",
        description="The page you asked for is not in the High Tech Pioneer archive.",
        content=not_found_content(0),
        depth=0,
        og_title="Page not found — High Tech Pioneer Nepal",
        robots="noindex, follow",
        body_class="page-404",
        language_href=href(0, "en/404.html"),
    ))
    write_english_page(
        "", "High Tech Pioneer Nepal — Robotics & AI Lab in Kathmandu since 1984",
        "Nepal's first computer hardware company (1984): first Devanagari computer, first supercomputer in Nepal. Today we build humanoid robots and AI in Kathmandu.",
        home_content(1, "en", "en/"), 1, "",
        "High Tech Pioneer Nepal — Pioneering technology since 1984",
        "First Devanagari computer (1983), Nepal's first supercomputer (2006), and today Kancha, an AI humanoid robot built in Kathmandu.",
        "img/opt/founder_with_supercomputer_1400.jpg",
        "Muni Bahadur Sakya beside Nepal's first supercomputer, a sixteen-node cluster",
        "page-home",
        webpage_schema("WebPage", "en/", "High Tech Pioneer Nepal — Robotics & AI Lab in Kathmandu", "Nepal's first computer hardware company (1984): first Devanagari computer, first supercomputer in Nepal. Today we build humanoid robots and AI in Kathmandu.", "img/opt/founder_with_supercomputer_1400.jpg", about={"@id": ORG_ID}, mentions=[{"@id": MUNI_ID}, {"@id": KANCHA_ID}], language="en"),
    )
    write_english_page(
        "about/", "History & People — Muni Bahadur Sakya and High Tech Pioneer Nepal",
        "Nepal's first microcomputer (1979), first Devanagari computer (1983) and first supercomputer (2006) — the story of Muni Bahadur Sakya and the team today.",
        about_content(2, "en", "en/"), 2, "about/",
        "Forty years of building in Kathmandu — High Tech Pioneer history",
        "From Nepal's first microcomputer in 1979 to its first supercomputer in 2006: the story of Muni Bahadur Sakya and the High Tech Pioneer team.",
        "img/opt/founder_with_supercomputer_1400.jpg",
        "Muni Bahadur Sakya standing beside Nepal's first supercomputer",
        "page-about",
        webpage_schema("AboutPage", "en/about/", "History & People — High Tech Pioneer Nepal", "Nepal's first microcomputer (1979), first Devanagari computer (1983) and first supercomputer (2006) — the story of Muni Bahadur Sakya and the team today.", "img/opt/founder_with_supercomputer_1400.jpg", about={"@id": MUNI_ID}, mentions=[{"@id": ORG_ID}], language="en"),
        [("Home", ""), ("History & People", None)],
        ld(founder_schema()),
    )
    write_english_page(
        "research/", "Research Papers — Robotics, Vision & AI · High Tech Pioneer Nepal",
        "Robotics, computer vision and machine learning papers by High Tech Pioneer team members, published with universities and institutes. Open work from Nepal.",
        research_content(2, "en", "en/"), 2, "research/",
        "Research by the High Tech Pioneer team",
        "Robotics, computer vision and machine learning papers from people who build at the High Tech Pioneer lab in Kathmandu.",
        "img/opt/labnote_encoder_calibration_1400.jpg",
        "Hand-written lab notes deriving radius values from encoder readings",
        "page-research",
        {
            **webpage_schema("CollectionPage", "en/research/", "Research Papers — High Tech Pioneer Nepal", "Robotics, computer vision and machine learning papers by High Tech Pioneer team members, published with universities and institutes.", "img/opt/labnote_encoder_calibration_1400.jpg", about={"@id": ORG_ID}, language="en"),
            "mainEntity": {"@id": f"{absolute('en/research/')}#publications"},
        },
        [("Home", ""), ("Research", None)],
        ld(publication_schema()),
    )
    write_english_page(
        "opportunities/", "Open Roles & Research Workspace — High Tech Pioneer Nepal",
        "Open robotics and AI research roles, business strategy partnerships, a research student workspace, paper guidance and funding-ready project support in Kathmandu.",
        opportunities_content(2, "en", "en/"), 2, "opportunities/",
        "Open roles, research workspace and museum visits — High Tech Pioneer",
        "Students, researchers and professionals can bring ideas to the lab, build prototypes, publish papers and prepare for funding.",
        "img/opt/hand_assembling_1400.jpg",
        "Robot hand assembly on the workbench at the High Tech Pioneer lab",
        "page-opportunities",
        {
            **webpage_schema("WebPage", "en/opportunities/", "Open Roles & Research Workspace — High Tech Pioneer", "Open robotics and AI research roles, business strategy partnerships, a research student workspace, paper guidance and funding-ready project support in Kathmandu.", "img/opt/hand_assembling_1400.jpg", about={"@id": ORG_ID}, language="en"),
            "mainEntity": {"@id": f"{absolute('en/opportunities/')}#faq"},
        },
        [("Home", ""), ("Open Roles", None)],
        ld(faq_schema(OPPORTUNITY_FAQ, path="en/opportunities/")),
    )
    write_english_page(
        "contact/", "Contact & Lab Visits — High Tech Pioneer, Dillibazar, Kathmandu",
        "Visit the High Tech Pioneer lab in Dillibazar, Kathmandu. Phone, WhatsApp and email for lab tours, robotics and AI internships, collaboration and press.",
        contact_content(2, "en", "en/"), 2, "contact/",
        "Visit the High Tech Pioneer lab in Kathmandu",
        "Lab tours, robotics and AI internships, research collaboration and press — call, WhatsApp or email the team in Dillibazar, Kathmandu.",
        "img/opt/kancha_front_1400.jpg",
        "Kancha, the humanoid robot at the High Tech Pioneer lab",
        "page-contact",
        webpage_schema("ContactPage", "en/contact/", "Contact & Lab Visits — High Tech Pioneer", "Visit the High Tech Pioneer lab in Dillibazar, Kathmandu. Phone, WhatsApp and email for lab tours, robotics and AI internships, collaboration and press.", "img/opt/kancha_front_1400.jpg", about={"@id": ORG_ID}, language="en"),
        [("Home", ""), ("Contact", None)],
        ld(faq_schema(path="en/contact/")),
    )
    write_english_page(
        "robotics/kancha/", "Kancha — AI Humanoid Robot Built in Nepal · High Tech Pioneer",
        "Kancha is a voice-controlled InMoov humanoid robot running version 6 of its upgrade: Whisper speech, LLM reasoning, face and object recognition, and 26 servos.",
        kancha_content(3, "en", "en/"), 3, "robotics/kancha/",
        "Kancha — an AI humanoid robot built in Nepal",
        "It hears you, sees the room and answers with conversation, a gesture or a movement. Kancha is running version 6 at the High Tech Pioneer lab in Kathmandu.",
        "img/opt/kancha_front_1400.jpg",
        "Kancha, the InMoov humanoid robot built at the High Tech Pioneer lab",
        "page-kancha",
        webpage_schema("WebPage", "en/robotics/kancha/", "Kancha — AI Humanoid Robot Built in Nepal", "Kancha is a voice-controlled InMoov humanoid robot running version 6 of its upgrade: Whisper speech, LLM reasoning, face and object recognition, and 26 servos.", "img/opt/kancha_front_1400.jpg", about={"@id": KANCHA_ID}, mentions=[{"@id": ORG_ID}, {"@id": MUNI_ID}], language="en"),
        [("Home", ""), ("Kancha", None)],
        ld(kancha_schema()),
    )
    write_english_page(
        "share/kancha-media/", "Kancha — Product Media · High Tech Pioneer",
        "Watch Kancha, the AI humanoid robot running version 6 at the High Tech Pioneer lab in Kathmandu — demo video and photos from the build.",
        share_content(3, "en", "en/"), 3, None,
        "Kancha — AI Humanoid Robot built in Nepal",
        "Demo video and build photos of Kancha, a voice-controlled humanoid robot from the High Tech Pioneer lab, Kathmandu.",
        "img/opt/kancha_front_1400.jpg",
        "Kancha, the InMoov humanoid robot built at the High Tech Pioneer lab",
        "page-share",
        webpage_schema("WebPage", "en/share/kancha-media/", "Kancha — Product Media", "Demo video and build photos of Kancha, a voice-controlled humanoid robot from the High Tech Pioneer lab, Kathmandu.", "img/opt/kancha_front_1400.jpg", about={"@id": KANCHA_ID}, language="en"),
        [("Home", ""), ("Kancha media", None)],
    )
    write_english_page(
        "404.html", "Page not found — High Tech Pioneer Nepal",
        "The page you asked for is not in the High Tech Pioneer archive.",
        not_found_content(1, "en", "en/"), 1, None,
        "Page not found — High Tech Pioneer Nepal",
        "The page you asked for is not in the High Tech Pioneer archive.",
        "img/opt/muni_sakya_portrait_900.jpg",
        "Muni Bahadur Sakya, founder of High Tech Pioneer Nepal",
        "page-404",
        None,
        robots="noindex, follow",
    )
    write("sitemap.xml", sitemap())
    write("robots.txt", robots())
    write("llms.txt", llms_txt())
    write("llms-full.txt", llms_full_txt())
    write(".nojekyll", "")


if __name__ == "__main__":
    build()
