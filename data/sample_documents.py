"""
Sample documents for NER evaluation across diverse domains.
Ground-truth annotations follow IOB2 tagging scheme.
"""

DOCUMENTS = [
    {
        "id": "doc_001",
        "domain": "Technology / Business",
        "title": "Tech Acquisition News",
        "text": (
            "Microsoft Corporation announced on Monday that it has acquired Activision Blizzard "
            "for approximately $68.7 billion, making it the largest gaming acquisition in history. "
            "Satya Nadella, CEO of Microsoft, stated that the deal will close by June 2023. "
            "The headquarters of Activision Blizzard is located in Santa Monica, California, "
            "while Microsoft is based in Redmond, Washington."
        ),
        "ground_truth": [
            ("Microsoft Corporation", "ORG"),
            ("Monday", "DATE"),
            ("Activision Blizzard", "ORG"),
            ("$68.7 billion", "MONEY"),
            ("Satya Nadella", "PERSON"),
            ("Microsoft", "ORG"),
            ("June 2023", "DATE"),
            ("Activision Blizzard", "ORG"),
            ("Santa Monica", "GPE"),
            ("California", "GPE"),
            ("Microsoft", "ORG"),
            ("Redmond", "GPE"),
            ("Washington", "GPE"),
        ],
    },
    {
        "id": "doc_002",
        "domain": "Medical / Healthcare",
        "title": "Clinical Trial Report",
        "text": (
            "Dr. Sarah Johnson at Johns Hopkins University conducted a clinical trial involving "
            "350 patients diagnosed with Type 2 Diabetes. The study, published in The New England "
            "Journal of Medicine in March 2024, found that the drug Metformin reduced blood sugar "
            "levels by 34% over a 12-month period. The trial was funded by the National Institutes "
            "of Health with a grant of $2.4 million."
        ),
        "ground_truth": [
            ("Sarah Johnson", "PERSON"),
            ("Johns Hopkins University", "ORG"),
            ("350", "CARDINAL"),
            ("Type 2 Diabetes", "DISEASE"),
            ("The New England Journal of Medicine", "ORG"),
            ("March 2024", "DATE"),
            ("Metformin", "PRODUCT"),
            ("34%", "PERCENT"),
            ("12-month", "DATE"),
            ("National Institutes of Health", "ORG"),
            ("$2.4 million", "MONEY"),
        ],
    },
    {
        "id": "doc_003",
        "domain": "Legal / Government",
        "title": "Supreme Court Ruling",
        "text": (
            "The United States Supreme Court ruled 6-3 in favor of the Department of Justice "
            "in the landmark case Brown v. Board of Education. Chief Justice John Roberts "
            "delivered the majority opinion on Thursday, January 18, 2024. "
            "The ruling, which affects over 50 million students across the United States, "
            "was praised by Senator Elizabeth Warren of Massachusetts and criticized by "
            "Governor Ron DeSantis of Florida."
        ),
        "ground_truth": [
            ("United States Supreme Court", "ORG"),
            ("Department of Justice", "ORG"),
            ("Brown v. Board of Education", "LAW"),
            ("John Roberts", "PERSON"),
            ("Thursday, January 18, 2024", "DATE"),
            ("50 million", "CARDINAL"),
            ("United States", "GPE"),
            ("Elizabeth Warren", "PERSON"),
            ("Massachusetts", "GPE"),
            ("Ron DeSantis", "PERSON"),
            ("Florida", "GPE"),
        ],
    },
    {
        "id": "doc_004",
        "domain": "Finance / Economics",
        "title": "Quarterly Financial Report",
        "text": (
            "Goldman Sachs Group reported a net profit of $3.2 billion for the third quarter of "
            "fiscal year 2024, exceeding analyst expectations by 12%. The bank, founded in 1869 "
            "in New York City, saw its revenue rise to $12.7 billion. CEO David Solomon "
            "announced plans to expand operations in London and Singapore by Q2 2025. "
            "The stock, traded on the New York Stock Exchange under ticker GS, rose 4.5% "
            "to $412 on Wednesday."
        ),
        "ground_truth": [
            ("Goldman Sachs Group", "ORG"),
            ("$3.2 billion", "MONEY"),
            ("third quarter", "DATE"),
            ("fiscal year 2024", "DATE"),
            ("12%", "PERCENT"),
            ("1869", "DATE"),
            ("New York City", "GPE"),
            ("$12.7 billion", "MONEY"),
            ("David Solomon", "PERSON"),
            ("London", "GPE"),
            ("Singapore", "GPE"),
            ("Q2 2025", "DATE"),
            ("New York Stock Exchange", "ORG"),
            ("GS", "ORG"),
            ("4.5%", "PERCENT"),
            ("$412", "MONEY"),
            ("Wednesday", "DATE"),
        ],
    },
    {
        "id": "doc_005",
        "domain": "Sports",
        "title": "FIFA World Cup Report",
        "text": (
            "Argentina defeated France 4-2 on penalties in the FIFA World Cup Final held at "
            "Lusail Stadium in Qatar on December 18, 2022. Lionel Messi, who scored twice "
            "in the match, was awarded the Golden Ball trophy. Coach Didier Deschamps led France "
            "to the final for the second consecutive time. The tournament was watched by over "
            "1.5 billion viewers worldwide, and FIFA President Gianni Infantino declared it "
            "the greatest World Cup in history."
        ),
        "ground_truth": [
            ("Argentina", "GPE"),
            ("France", "GPE"),
            ("FIFA World Cup Final", "EVENT"),
            ("Lusail Stadium", "FAC"),
            ("Qatar", "GPE"),
            ("December 18, 2022", "DATE"),
            ("Lionel Messi", "PERSON"),
            ("twice", "CARDINAL"),
            ("Golden Ball", "AWARD"),
            ("Didier Deschamps", "PERSON"),
            ("France", "GPE"),
            ("second", "ORDINAL"),
            ("1.5 billion", "CARDINAL"),
            ("FIFA", "ORG"),
            ("Gianni Infantino", "PERSON"),
        ],
    },
    {
        "id": "doc_006",
        "domain": "Science / Research",
        "title": "NASA Mars Mission Update",
        "text": (
            "NASA's Perseverance rover, launched from Cape Canaveral Air Force Station on "
            "July 30, 2020, successfully collected 23 rock samples from the Jezero Crater "
            "on Mars. Dr. Jennifer Trosper, Project Manager at NASA's Jet Propulsion Laboratory "
            "in Pasadena, California, announced the breakthrough on Tuesday. The European Space "
            "Agency and NASA plan a joint mission to retrieve the samples by 2033 at a "
            "combined cost of approximately $10 billion."
        ),
        "ground_truth": [
            ("NASA", "ORG"),
            ("Perseverance", "PRODUCT"),
            ("Cape Canaveral Air Force Station", "FAC"),
            ("July 30, 2020", "DATE"),
            ("23", "CARDINAL"),
            ("Jezero Crater", "LOC"),
            ("Mars", "LOC"),
            ("Jennifer Trosper", "PERSON"),
            ("NASA", "ORG"),
            ("Jet Propulsion Laboratory", "ORG"),
            ("Pasadena", "GPE"),
            ("California", "GPE"),
            ("Tuesday", "DATE"),
            ("European Space Agency", "ORG"),
            ("NASA", "ORG"),
            ("2033", "DATE"),
            ("$10 billion", "MONEY"),
        ],
    },
    {
        "id": "doc_007",
        "domain": "Entertainment / Culture",
        "title": "Academy Awards Coverage",
        "text": (
            "Oppenheimer, directed by Christopher Nolan and produced by Universal Pictures, "
            "won seven Academy Awards at the 96th Oscars ceremony held at the Dolby Theatre "
            "in Hollywood, Los Angeles on March 10, 2024. Cillian Murphy won Best Actor for "
            "his portrayal of J. Robert Oppenheimer, while Emma Stone took home Best Actress "
            "for Poor Things. The ceremony was hosted by Jimmy Kimmel and broadcast on ABC."
        ),
        "ground_truth": [
            ("Oppenheimer", "WORK_OF_ART"),
            ("Christopher Nolan", "PERSON"),
            ("Universal Pictures", "ORG"),
            ("seven", "CARDINAL"),
            ("Academy Awards", "EVENT"),
            ("96th Oscars", "EVENT"),
            ("Dolby Theatre", "FAC"),
            ("Hollywood", "GPE"),
            ("Los Angeles", "GPE"),
            ("March 10, 2024", "DATE"),
            ("Cillian Murphy", "PERSON"),
            ("Best Actor", "AWARD"),
            ("J. Robert Oppenheimer", "PERSON"),
            ("Emma Stone", "PERSON"),
            ("Best Actress", "AWARD"),
            ("Poor Things", "WORK_OF_ART"),
            ("Jimmy Kimmel", "PERSON"),
            ("ABC", "ORG"),
        ],
    },
    {
        "id": "doc_008",
        "domain": "Politics / International",
        "title": "G7 Summit Declaration",
        "text": (
            "Leaders from the Group of Seven nations gathered in Hiroshima, Japan for the "
            "49th G7 Summit from May 19-21, 2023. U.S. President Joe Biden, UK Prime Minister "
            "Rishi Sunak, French President Emmanuel Macron, German Chancellor Olaf Scholz, "
            "and Japanese Prime Minister Fumio Kishida signed a joint declaration on "
            "artificial intelligence governance. The summit committed $600 million in aid "
            "to developing nations and addressed the ongoing conflict in Ukraine."
        ),
        "ground_truth": [
            ("Group of Seven", "ORG"),
            ("Hiroshima", "GPE"),
            ("Japan", "GPE"),
            ("49th G7 Summit", "EVENT"),
            ("May 19-21, 2023", "DATE"),
            ("Joe Biden", "PERSON"),
            ("U.S.", "GPE"),
            ("Rishi Sunak", "PERSON"),
            ("UK", "GPE"),
            ("Emmanuel Macron", "PERSON"),
            ("French", "NORP"),
            ("Olaf Scholz", "PERSON"),
            ("German", "NORP"),
            ("Fumio Kishida", "PERSON"),
            ("Japanese", "NORP"),
            ("$600 million", "MONEY"),
            ("Ukraine", "GPE"),
        ],
    },
]

# Sentences for token-level evaluation
CONLL_STYLE_SENTENCES = [
    {
        "tokens": ["Barack", "Obama", "was", "born", "in", "Honolulu", ",", "Hawaii", "."],
        "labels": ["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"],
    },
    {
        "tokens": ["Apple", "Inc.", "was", "founded", "by", "Steve", "Jobs", "in", "1976", "."],
        "labels": ["B-ORG", "I-ORG", "O", "O", "O", "B-PER", "I-PER", "O", "B-DATE", "O"],
    },
    {
        "tokens": ["The", "Eiffel", "Tower", "is", "located", "in", "Paris", ",", "France", "."],
        "labels": ["O", "B-LOC", "I-LOC", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"],
    },
    {
        "tokens": ["Amazon", "CEO", "Andy", "Jassy", "announced", "$1.5", "billion", "investment", "."],
        "labels": ["B-ORG", "O", "B-PER", "I-PER", "O", "B-MONEY", "I-MONEY", "O", "O"],
    },
    {
        "tokens": ["The", "World", "Health", "Organization", "reported", "cases", "in", "Italy", "."],
        "labels": ["O", "B-ORG", "I-ORG", "I-ORG", "O", "O", "O", "B-LOC", "O"],
    },
    {
        "tokens": ["Elon", "Musk", "founded", "SpaceX", "in", "2002", "in", "Hawthorne", "."],
        "labels": ["B-PER", "I-PER", "O", "B-ORG", "O", "B-DATE", "O", "B-LOC", "O"],
    },
    {
        "tokens": ["The", "United", "Nations", "met", "in", "New", "York", "City", "on", "Monday", "."],
        "labels": ["O", "B-ORG", "I-ORG", "O", "O", "B-LOC", "I-LOC", "I-LOC", "O", "B-DATE", "O"],
    },
    {
        "tokens": ["Taylor", "Swift", "performed", "at", "Madison", "Square", "Garden", "in", "New", "York", "."],
        "labels": ["B-PER", "I-PER", "O", "O", "B-LOC", "I-LOC", "I-LOC", "O", "B-LOC", "I-LOC", "O"],
    },
    {
        "tokens": ["Google", "DeepMind", "published", "research", "in", "Nature", "journal", "in", "March", "2024", "."],
        "labels": ["B-ORG", "I-ORG", "O", "O", "O", "B-ORG", "O", "O", "B-DATE", "I-DATE", "O"],
    },
    {
        "tokens": ["The", "Federal", "Reserve", "raised", "interest", "rates", "by", "0.25%", "on", "Wednesday", "."],
        "labels": ["O", "B-ORG", "I-ORG", "O", "O", "O", "O", "B-PERCENT", "O", "B-DATE", "O"],
    },
    {
        "tokens": ["Novak", "Djokovic", "won", "his", "24th", "Grand", "Slam", "title", "at", "Wimbledon", "."],
        "labels": ["B-PER", "I-PER", "O", "O", "O", "B-EVENT", "I-EVENT", "O", "O", "B-LOC", "O"],
    },
    {
        "tokens": ["Meta", "Platforms", "reported", "$39.1", "billion", "revenue", "in", "Q3", "2024", "."],
        "labels": ["B-ORG", "I-ORG", "O", "B-MONEY", "I-MONEY", "O", "O", "B-DATE", "I-DATE", "O"],
    },
]
