"""Copy and structure for the generated case study pages. Plain text only:
build.py adds the non-breaking spaces and the .nwh spans. Slides are (image, alt, caption)."""

PAGES = {
    'ironman': {
        'name': 'IRONMAN',
        'tags': ['Experience strategy', 'Design systems', 'Research'],
        'title': 'Going the distance for IRONMAN’s fans and athletes.',
        'lede': 'IRONMAN’s content platform was reaching end of life, and leadership wanted a new site on an ambitious clock. We launched the Pro Series first, in 75 days, then rebuilt Ironman.com on a design system their team could run on their own.',
        'client': 'IRONMAN',
        'role': 'Strategic oversight, experience design + research',
        'scope': 'Pro Series launch + Ironman.com rebuild',
        'hero': {
            'img': 'case-ironman-options-grid.jpg',
            'alt': 'IRONMAN Pro Series brand option explorations',
        },
        'problem': (
            'Thousands of pages and a platform at the end of its life.',
            'IRONMAN needed to move thousands of pages to a new architecture on a timeline set by its leadership team, without losing the athletes and fans who already loved the brand. The old platform made every update harder than it needed to be.',
        ),
        'solution': (
            'Launch the Pro Series first, then rebuild the rest.',
            'We phased it for speed. A Pro Series experience built around athlete stories went live first. Then we turned ironman.com into one platform for first-timers and seasoned competitors, with race data built in and a design system made for Builder Studio.',
        ),
        'results': {
            'title': 'Fans noticed in the first 12 hours.',
            'lede': 'Pro triathletes and fans were sharing screenshots of the new site within a day, and pros started emailing in to finish their bios so they’d look as good as everyone else’s.',
            'stats': [
                ('75', 'Days from kickoff to the Pro Series launch.'),
                ('40K', 'New users on the Pro Series site on launch day.'),
                ('+33%', 'Year-over-year actions taken on Ironman.com.'),
                ('+9%', 'Year-over-year user engagement on Ironman.com.'),
            ],
            'quote': (
                'In the last 12 hours we’ve seen lots of chatter on social media, our pro triathletes and fans sharing site grabs and ‘wows.’',
                'Global VP of Marketing, IRONMAN',
            ),
        },
        'beliefs': [
            (
                'Ship the thing that people are waiting for first.',
                'A 75-day Pro Series launch earned the trust and the runway to rebuild the larger IRONMAN website.',
            ),
            (
                'A design system is done when the client can run it.',
                'We built components for Builder Studio so IRONMAN’s team could manage thousands of pages on their own.',
            ),
            (
                'Start with how people feel about the brand.',
                'Journey mapping showed us what IRONMAN means to its athletes, and we designed around that.',
            ),
        ],
        'work': {
            'title': 'What we shipped.',
            'lede': 'A Pro Series launch, a rebuilt ironman.com, and the system behind both.',
            'slides': [
                (
                    'case-ironman-home.jpg',
                    'ironman.com homepage comp',
                    'The homepage, one front door for first-timers and pros',
                ),
                ('case-ironman-races.jpg', 'All races page with a map view', 'Every race on one map'),
                (
                    'case-ironman-course.jpg',
                    'Course overview page',
                    'Course overview, with the data a racer checks first',
                ),
                ('case-ironman-results.jpg', 'Athlete results page', 'Results, the race data built in'),
                ('case-ironman-registration.jpg', 'Athlete registration page', 'Registration'),
                ('case-ironman-life.jpg', 'IRONMAN Life page', 'IRONMAN Life, the stories layer'),
                ('case-ironman-article.jpg', 'Article page', 'An article page'),
                ('case-ironman-styleguide-wide.jpg', 'IRONMAN visual style guide', 'The system behind it all'),
            ],
            'wide': True,
        },
        'how': {
            'title': 'Pro Series first, then the rest of the site.',
            'lede': 'We did the research once, then used it to decide what to ship first.',
            'moves': [
                (
                    'Discovery',
                    'Followed what athletes and fans did at every step, and found where the brand’s pull came from.',
                ),
                ('Prioritization', 'Ranked the work by impact against effort, and started with the quick wins.'),
                (
                    'Visual exploration',
                    'Worked through directions with IRONMAN’s brand team that stayed on brand and left room for stories.',
                ),
                ('Wireframing', 'Low and high fidelity, reviewed with stakeholders before any visual design.'),
                (
                    'Design system',
                    'Components built for Builder Studio, so the team could manage thousands of pages without us.',
                ),
            ],
        },
        'next': ('fs-central', 'Eight minutes to eight seconds: FS Central.'),
    },
    'fs-central': {
        'name': 'FS Central',
        'tags': ['Product', 'Research', 'Sales enablement'],
        'title': 'Eight minutes to eight seconds.',
        'lede': 'FS Investments’ sales team was hunting for collateral in a wiki nobody could search. I took the problem to the President of Sales, stepped into a product role, and built FS Central on Salesforce Lightning.',
        'client': 'FS Investments',
        'role': 'Head of Design, de facto Head of Product',
        'scope': 'Research, strategy, design, launch',
        'hero': {
            'img': 'case-fscentral-hero.jpg',
            'alt': 'FS Central interface, tiled pattern of content cards',
        },
        'problem': (
            'A sales team stuck hunting instead of selling.',
            'FS was growing fast, with new products and new clients. Finding the right piece of collateral in the old intranet took about eight minutes, and outdated files raised the risk of non-compliant communications.',
        ),
        'solution': (
            'One place for every piece of sales content.',
            'FS Central organized materials by product line and methodology and lived inside Salesforce, right in email and account records. We rolled it out with a pilot group and trained people in their own sales meetings.',
        ),
        'results': {
            'title': 'Faster answers, and a bigger seat at the table.',
            'lede': 'Sales conversations got better with visual previews, and the win led to full ownership of the company’s website redesign.',
            'stats': [
                ('8 sec', 'To find any piece of sales collateral, down from eight minutes.'),
                ('200', 'People across the sales organization using FS Central.'),
            ],
            'quote': (
                'Intuitive navigation, easy to grab anything I need, even in impromptu conversations.',
                'Regional Sales Director',
            ),
        },
        'beliefs': [
            (
                'Watch people work before you design for them.',
                'Sitting in on live sales calls showed us how much speed mattered in the moment.',
            ),
            (
                'If you find the problem, offer to own it.',
                'I brought the findings to the President of Sales and asked to lead the fix, well outside my job description.',
            ),
            (
                'Put the tool where people already work.',
                'Building inside Salesforce meant nobody had to learn a new place to look.',
            ),
        ],
        'work': {
            'title': 'What we shipped.',
            'lede': 'A collateral system inside Salesforce, from research to rollout.',
            'slides': [
                (
                    'case-fscentral-devices-tight.jpg',
                    'FS Central shown on laptop, tablet, and mobile',
                    'Built for impromptu conversations, so reps could grab anything on the go',
                ),
            ],
        },
        'how': {
            'title': 'Research in the sales calls, then a pilot.',
            'lede': 'We watched people sell before we drew anything, and we tested with a small group before everyone got it.',
            'moves': [
                ('Stakeholder interviews', 'Found the content gaps across every sales role.'),
                (
                    'Ethnographic studies',
                    'Sat in on live sales calls and saw how much faster retrieval needed to be.',
                ),
                ('UX audit', 'Logged the systemic failures, from broken links to inconsistent naming.'),
                (
                    'Prioritization',
                    'Agreed the must-haves: organized categories, fast search, and something the team could maintain themselves.',
                ),
                ('Wireframing', 'Low and high fidelity, kept plain so the materials stood out.'),
                ('Usability testing', 'Workshops that timed people finding things. They found them.'),
                (
                    'Launch',
                    'A pilot group first, then everyone, with training done inside the sales meetings people already had.',
                ),
            ],
        },
        'next': ('rec', 'An AI assistant with a real person’s warmth.'),
    },
    'rec': {
        'name': 'REC',
        'tags': ['AI', 'Mobile', 'Research'],
        'title': 'An AI assistant with a real person’s warmth.',
        'lede': 'REC, a Philadelphia makerspace, was opening in Miami and outgrowing its manual processes. We built a member app, then Scarlet AI, an assistant inspired by their Membership Director, live in under 30 days.',
        'client': 'REC',
        'role': 'Led design + research',
        'scope': 'UX, UI, AI consulting, mobile app',
        'hero': {
            'img': 'case-rec-hero.jpg',
            'alt': 'REC makerspace interior in Philadelphia',
        },
        'problem': (
            'A personal touch that couldn’t scale.',
            'Member management, space booking and community connection all ran on manual work. Opening a second location would stretch the team thin and dilute the relationships that made REC special.',
        ),
        'solution': (
            'Build the app first, then add the AI.',
            'We designed a custom mobile app for onboarding, booking and a creative directory. Then we prototyped and launched Scarlet AI, an OpenAI assistant that knows everything the real Scarlet knows, built in a secure Azure environment.',
        ),
        'results': {
            'title': 'Members met Scarlet AI in under a month.',
            'lede': 'She answers questions and manages bookings in a voice members already know.',
            'stats': [
                ('<30', 'Days to conceptualize and launch Scarlet AI.'),
                ('1,000+', 'User interactions in the first 30 days.'),
            ],
        },
        'beliefs': [
            (
                'AI should sound like your best person.',
                'Scarlet AI works because it carries the knowledge and personality members already trusted.',
            ),
            (
                'Prototype with the people who’ll use it.',
                'Real staff tested the assistant early, and their feedback shaped how it talks.',
            ),
            (
                'Get the basics right, then add the assistant.',
                'The app came first, so Scarlet AI had a working product to live in.',
            ),
        ],
        'work': {
            'title': 'What we shipped.',
            'lede': 'A member app, Scarlet AI, a UI kit and a secure build.',
            'slides': [
                (
                    'case-rec-screens1.jpg',
                    'REC mobile app, spaces and community screens',
                    'The member app: spaces, booking and community',
                ),
                ('case-rec-scarlet-intro.jpg', 'Say hello to Scarlet, REC’s AI assistant', 'Say hello to Scarlet'),
                (
                    'case-rec-scarlet-chat.jpg',
                    'Scarlet AI chat interface, booking a recording studio',
                    'Scarlet AI booking a recording studio, in REC’s own voice',
                ),
            ],
        },
        'how': {
            'title': 'The app first, then the assistant.',
            'lede': 'We learned the place, tested the assistant with the real Scarlet’s coworkers, and built it somewhere secure.',
            'moves': [
                (
                    'Discovery + strategy',
                    'Mapped how members used REC, so the second location could grow without losing the feel of the first.',
                ),
                (
                    'AI consulting',
                    'Worked with REC on what an assistant should and should not do, so it added to the staff instead of standing in for them.',
                ),
                (
                    'Rapid prototyping',
                    'A proof of concept tested with staff, revised until it sounded like Scarlet and knew what she knows.',
                ),
                (
                    'UX and UI',
                    'Wireframes, UI kit and handoff for onboarding, booking, equipment and the community directory.',
                ),
                (
                    'Secure implementation',
                    'The assistant built in a locked-down Azure environment, so member data stayed put.',
                ),
            ],
        },
        'next': ('climate-vision', 'Making climate risk make sense to a homebuyer.'),
    },
    'climate-vision': {
        'name': 'Climate Vision',
        'tags': ['Product', 'Brand', 'Launch'],
        'title': 'Making climate risk make sense to a homebuyer.',
        'lede': 'American Family Insurance’s innovation studio needed Climate Vision to stand out at SXSW. We built the MVP, the brand, the booth and the film, then tested it live with more than 200 attendees.',
        'client': 'Climate Vision, American Family Insurance',
        'role': 'Experience + strategy lead',
        'scope': 'UX, UI, brand, video, booth, SXSW launch',
        'hero': {
            'video': 'case-climate-video.mp4',
            'poster': 'case-climate-hero.jpg',
            'alt': 'Climate Vision demo film',
        },
        'problem': (
            'Complicated data, and one chance to explain it.',
            'Climate data is hard to read, and SXSW is loud. With more than 340,000 people expected, Climate Vision had to explain itself in seconds and be believed on the spot.',
        ),
        'solution': (
            'One story, told through product, booth and film.',
            'We built a crisp MVP, a booth that pulled people in, and a demo video that told the whole story in just over a minute, all on a tight timeline.',
        ),
        'results': {
            'title': 'Live testing turned into funding.',
            'lede': 'The product moved into first-stage funding, with a full build-out and marketing site started after SXSW.',
            'stats': [
                ('200+', 'Live attendees tested the MVP at SXSW.'),
                ('84%', 'Successful task completion rate.'),
            ],
            'quote': (
                'Feels like Apple. Looks clean and mindful. You nailed what we need for SXSW.',
                'Head of the Tenney 110 studio',
            ),
        },
        'beliefs': [
            (
                'A calm screen explains more than another chart.',
                'People understood their climate risk from one simple view, which no amount of extra data would have done.',
            ),
            (
                'Test where people actually are.',
                'The booth doubled as a usability lab, so feedback came from real people in real time.',
            ),
            (
                'Product, booth and film said the same thing.',
                'One voice across all three, so people recognized Climate Vision wherever they ran into it.',
            ),
        ],
        'work': {
            'title': 'What we shipped.',
            'lede': 'An MVP, a brand, a booth and a film, ready for SXSW.',
            'slides': [
                (
                    'case-climate-screens1.jpg',
                    'Climate Vision mobile app screens, climate risk report UI',
                    'The MVP, built for a crowded conference floor',
                ),
                (
                    'case-climate-booth.jpg',
                    'Climate Vision team at the SXSW exhibitor booth',
                    'The booth, which doubled as the usability lab',
                ),
                (
                    'case-climate-hero.jpg',
                    'Climate Vision mosaic pattern of homes and landscapes',
                    'The brand: a mosaic of homes and landscapes',
                ),
            ],
        },
        'how': {
            'title': 'Everything built for one week in Austin.',
            'lede': 'Product, brand, booth and film, on one timeline, all tested in the same room.',
            'moves': [
                ('Discovery', 'Settled what a homebuyer needed to know, and what to say first.'),
                ('Wireframing', 'Low-fidelity prototypes to get the flow and the order of information right.'),
                (
                    'Visual identity',
                    'A clean, quiet brand that looked like something you could trust with your house.',
                ),
                ('Prototyping', 'A high-fidelity MVP built to be tried standing up, on a loud floor.'),
                ('Booth design', 'A space that got people to stop, then got them to try it.'),
                (
                    'Demo video',
                    'Scripted and produced a film that explained Climate Vision in just over a minute.',
                ),
                ('Live testing', 'Watched more than 200 people use it at SXSW and kept score.'),
            ],
        },
        'next': ('fs-brand', 'Seven brands into one.'),
    },
    'fs-brand': {
        'name': 'FS Investments brand',
        'tags': ['Brand', 'Design systems', 'Leadership'],
        'title': 'Seven brands into one.',
        'lede': 'FS Investments was growing fast with seven product brands, all lost in a sea of financial-services blue. I led the in-house team alongside outside brand partners to unify them, then consolidated the scattered product websites into one platform.',
        'client': 'FS Investments',
        'role': 'Head of Design, Product Owner',
        'scope': 'Brand architecture, naming, governance, website platform',
        'hero': {
            'img': 'case-fsbrand-hero.jpg',
            'alt': 'FS Investments headquarters exterior',
        },
        'problem': (
            'Seven brands nobody could tell apart.',
            'The brand architecture confused the market and slowed teams down. A dozen disconnected product sites needed a developer for every small change, and advisors had no clear picture of the firm.',
        ),
        'solution': (
            'One brand system, and a website to match.',
            'We built a unified brand architecture with a naming taxonomy, sub-brand rules and governance, then consolidated the product sites into one platform with a design system and content tools the team could manage on its own.',
        ),
        'results': {
            'title': 'A brand built to grow with the business.',
            'lede': 'It supported 300% business growth over the next three years, plus two acquisitions, and building the in-house team cut agency spend dramatically.',
            'stats': [
                ('95%', 'Brand deployment within four months.'),
                ('400', 'Employees trained, with 90% satisfaction.'),
                ('300%', 'Business growth supported over the next three years.'),
                ('$900K', 'Annual agency spend, down from $6M after building the in-house team.'),
            ],
        },
        'beliefs': [
            (
                'A brand only works if people can use it.',
                'Twenty-plus templates and a standards microsite let teams get it right without asking.',
            ),
            (
                'Ambassadors beat brand police.',
                'Fifteen people across the business carried the brand into their own teams.',
            ),
            (
                'Make room for what hasn’t launched yet.',
                'The naming system had space for two new business lines and two acquisitions before any of them existed.',
            ),
        ],
        'work': {
            'title': 'What we shipped.',
            'lede': 'A brand architecture, the tools to use it, and one website for the whole firm.',
            'slides': [
                (
                    'case-fsbrand-report.jpg',
                    'FS Investments brand report spread, The New Normal and Beyond',
                    'From the annual report to signage, deployed in four months',
                ),
            ],
        },
        'how': {
            'title': 'Listen first, then build something the team could run.',
            'lede': 'Interviews inside and outside the firm, then a system with the templates and training to go with it.',
            'moves': [
                (
                    'Discovery',
                    'Employee and customer interviews, plus a look at the competition and how much of it was blue.',
                ),
                (
                    'Strategy',
                    'Seven product brands folded into one naming system, with guidelines that left room for sub-brands.',
                ),
                (
                    'Creative development',
                    'Twenty-plus templates, an identity system that could stretch to new products, and a brand standards microsite.',
                ),
                ('Deployment', '95% of the brand live within four months, signage to websites to collateral.'),
                ('Training', 'Four hundred people trained and fifteen ambassadors seeded across the business.'),
            ],
        },
        'next': ('figpals', 'When beloved characters go missing.'),
    },
    'figpals': {
        'name': 'Figpals',
        'tags': ['AI', 'Figma Make', 'Concept'],
        'title': 'When beloved characters go missing.',
        'lede': 'Figma asked me to show what Make could do. I turned their April Fools’ Figpals into a missing-persons case, the Department of Missing Figpals, and built most of it in a day.',
        'client': 'Figma',
        'role': 'AI design strategist',
        'scope': 'Concept, design, Make prototyping',
        'hero': {
            'video': 'case-figpals-video.mp4',
            'poster': 'case-figpals-poster.jpg',
            'alt': 'The Department of Missing Figpals',
        },
        'problem': (
            'Show off a new AI tool in a way people remember.',
            'Make was Figma’s new AI design-to-code tool. The showcase had to prove what it could do and still feel like something designers would want to play with.',
        ),
        'solution': (
            'A missing-persons site for cursors.',
            'Each Figpal got a profile, a personality and a backstory, plus a sightings feature so the community could join the search. I built it in Make, iterating on interactions straight from prompts.',
        ),
        'results': {
            'title': 'Most of it shipped in a day.',
            'lede': 'The Figma team loved it, and it became my favorite proof of how fast AI can take an idea from concept to real.',
            'stats': [
                ('1 day', 'To build the bulk of the site in Make.'),
            ],
            'quote': ('This all turned out so amazing, sooooooooo impressed by your Make skillz.', 'The Figma team'),
        },
        'beliefs': [
            (
                'A game shows a tool better than a feature list.',
                'People wanted to solve the mystery, and learned what Make could do along the way.',
            ),
            (
                'Start from what people already love.',
                'The Figpals came with built-in affection, so the story had a head start.',
            ),
            (
                'AI makes the build fast. You still need the idea.',
                'Make handled the build in a day because the concept was clear before the first prompt.',
            ),
        ],
        'how': {
            'title': 'A clear idea, then Make.',
            'lede': 'The concept was settled before the first prompt, which is why the build only took a day.',
            'moves': [
                (
                    'Ideation',
                    'Worked with the Figma team on how to use the affection people already had for the Figpals. Missing persons gave every character a story.',
                ),
                ('Build', 'Make’s prompt-to-code handled the interactions and layouts, in hours instead of days.'),
                (
                    'Community',
                    'The sightings feature gave people a way to join in, and that is what made it spread.',
                ),
            ],
        },
        'next': ('o3-operating-system', 'Rebuilding a team while it was already running.'),
    },
}
