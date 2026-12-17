"""Small synthetic reading histories. No Goodreads records."""
TITLES = [
    ("Harry Potter", "J. K. Rowling", "magic school friendship adventure fantasy"),
    ("Twilight", "Stephenie Meyer", "vampire romance school supernatural"),
    ("Dune", "Frank Herbert", "science fiction empire space politics desert"),
    ("Mistborn", "Brandon Sanderson", "fantasy empire magic rebellion"),
    ("The Hobbit", "J. R. R. Tolkien", "fantasy adventure dragon quest"),
    ("Foundation", "Isaac Asimov", "science fiction space empire politics"),
    ("Dracula", "Bram Stoker", "gothic vampire horror supernatural"),
    ("A Wizard of Earthsea", "Ursula K. Le Guin", "magic school dragon fantasy"),
    ("Piranesi", "Susanna Clarke", "fantasy mystery labyrinth magic"),
    ("The Martian", "Andy Weir", "space survival science fiction adventure"),
    ("Jane Eyre", "Charlotte Brontë", "gothic mystery romance"),
    ("The Left Hand of Darkness", "Ursula K. Le Guin", "science fiction politics survival"),
    ("The Night Circus", "Erin Morgenstern", "romance magic fantasy mystery"),
    ("Frankenstein", "Mary Shelley", "gothic horror science fiction"),
    ("The Princess Bride", "William Goldman", "fantasy romance adventure quest"),
]
BOOKS = {f"b{i:02}": dict(title=t, authors=[a], text=x)
         for i, (t, a, x) in enumerate(TITLES, 1)}
# Positive interactions only in this fixture. Each row represents one reader.
TRAIN = [
    [1, 4, 5, 8], [1, 5, 8, 15], [4, 5, 8, 9], [1, 4, 9, 13],
    [3, 6, 10, 12], [3, 4, 6, 12], [3, 6, 10], [6, 10, 12, 14],
    [2, 7, 11, 14], [2, 7, 13], [7, 11, 14], [2, 11, 13, 15],
    [5, 9, 13, 15], [1, 8, 13], [3, 4, 5], [9, 11, 13],
]
# Disjoint readers for a smoke test. Never fit on these rows.
TEST = [([1, 5], [8, 4]), ([3, 10], [6, 12]), ([2, 11], [7, 13]),
        ([4, 8], [1, 9]), ([7, 14], [11]), ([6, 12], [3, 10])]
