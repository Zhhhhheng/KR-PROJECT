

from pathlib import Path
from collections import Counter

from owlready2 import (
    get_ontology, Thing, ObjectProperty, FunctionalProperty,
    InverseFunctionalProperty, AsymmetricProperty, IrreflexiveProperty,
    AnnotationProperty, AllDisjoint, Not, PropertyChain, sync_reasoner,
)


BASE_IRI = "http://example.org/books.owl"
OUTPUT_FILE = Path(__file__).with_name("books_latest.owl")
RUN_REASONER = False  # Set True only when Java/HermiT is configured.

onto = get_ontology(BASE_IRI)

INDIVIDUAL_NAMES = [
    "theHobbit",
    "deHobbit",
    "hpGobletOfFire",
    "harryPotter",
    "w1",
    "hugoAward",
    "jkRowling",
    "nijntje",
    "dickBruna",
    "dutch",
    "penguinRandomHouse",
    "isbn9780451524935",
    "nineteenEightyFour",
    "theHobbitHardcover",
    "theHobbitPaperback",
    "theHobbitEbook",
    "theHobbitAudio",
    "centralLibrary",
    "hobbitCopy1",
    "loan1",
    "youngAdultAudience",
    "mathContent",
    "mathBook",
    "childrenAudience",
    "bookYA",
    "hobbitWork",
    "bookAdaptation",
    "bookA",
    "bookB",
    "jrrTolkien",
    "csLewis",
    "janeAusten",
    "ebWhite",
    "ericCarle",
    "roaldDahl",
    "georgeOrwell",
    "loisLowry",
    "theLionWitchWardrobe",
    "prideAndPrejudice",
    "charlottesWeb",
    "veryHungryCaterpillar",
    "matilda",
    "animalFarm",
    "theGiver",
    "philosophersStone",
    "chamberOfSecrets",
    "chroniclesOfNarnia",
    "newberyMedal",
    "w2",
    "english",
    "friendshipContent",
    "adventureContent",
    "schoolLibrary",
    "charlottesWebCopy1",
    "adultAudience",
    "illustratorX"
]

# Each dictionary is one row from the latest workbook's "ABox Assertions" sheet.
ABOX_ASSERTIONS = [
    {
        "subject": "theHobbit",
        "type": "Class assertion",
        "predicate": "Fantasy",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbit",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "childrenAudience",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbit",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "jrrTolkien",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbit",
        "type": "Object-property assertion",
        "predicate": "hasCopy",
        "object": "hobbitCopy1",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbit",
        "type": "Object-property assertion",
        "predicate": "editionOf",
        "object": "hobbitWork",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbit",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "deHobbit",
        "type": "Class assertion",
        "predicate": "Book",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "deHobbit",
        "type": "Object-property assertion",
        "predicate": "translationOf",
        "object": "theHobbit",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "deHobbit",
        "type": "Object-property assertion",
        "predicate": "editionOf",
        "object": "hobbitWork",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "deHobbit",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "jrrTolkien",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "deHobbit",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "dutch",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "hpGobletOfFire",
        "type": "Class assertion",
        "predicate": "Fantasy",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.thehugoawards.org/hugo-history/2001-hugo-awards/"
    },
    {
        "subject": "hpGobletOfFire",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "jkRowling",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.thehugoawards.org/hugo-history/2001-hugo-awards/"
    },
    {
        "subject": "hpGobletOfFire",
        "type": "Object-property assertion",
        "predicate": "partOfSeries",
        "object": "harryPotter",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.thehugoawards.org/hugo-history/2001-hugo-awards/"
    },
    {
        "subject": "hpGobletOfFire",
        "type": "Object-property assertion",
        "predicate": "received",
        "object": "w1",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.thehugoawards.org/hugo-history/2001-hugo-awards/"
    },
    {
        "subject": "hpGobletOfFire",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.thehugoawards.org/hugo-history/2001-hugo-awards/"
    },
    {
        "subject": "harryPotter",
        "type": "Class assertion",
        "predicate": "Series",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain vocabulary",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "w1",
        "type": "Class assertion",
        "predicate": "AwardWin",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Awards",
        "data_role": "Domain data",
        "source": "https://www.thehugoawards.org/hugo-history/2001-hugo-awards/"
    },
    {
        "subject": "w1",
        "type": "Object-property assertion",
        "predicate": "ofAward",
        "object": "hugoAward",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Awards",
        "data_role": "Domain data",
        "source": "https://www.thehugoawards.org/hugo-history/2001-hugo-awards/"
    },
    {
        "subject": "hugoAward",
        "type": "Class assertion",
        "predicate": "LiteraryAward",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Awards",
        "data_role": "Domain vocabulary",
        "source": "https://www.thehugoawards.org/hugo-history/2001-hugo-awards/"
    },
    {
        "subject": "jkRowling",
        "type": "Class assertion",
        "predicate": "Person",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "People",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "nijntje",
        "type": "Class assertion",
        "predicate": "Book",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.miffy.com/"
    },
    {
        "subject": "nijntje",
        "type": "Anonymous class assertion",
        "predicate": "Universal restriction",
        "object": "∀containsContent.Friendship",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.miffy.com/"
    },
    {
        "subject": "nijntje",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "dickBruna",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.miffy.com/"
    },
    {
        "subject": "nijntje",
        "type": "Object-property assertion",
        "predicate": "hasIllustrator",
        "object": "dickBruna",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.miffy.com/"
    },
    {
        "subject": "nijntje",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "childrenAudience",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.miffy.com/"
    },
    {
        "subject": "nijntje",
        "type": "Object-property assertion",
        "predicate": "containsContent",
        "object": "friendshipContent",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.miffy.com/"
    },
    {
        "subject": "nijntje",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "dutch",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.miffy.com/"
    },
    {
        "subject": "dickBruna",
        "type": "Class assertion",
        "predicate": "Person",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "People",
        "data_role": "Domain data",
        "source": "https://www.miffy.com/"
    },
    {
        "subject": "dutch",
        "type": "Class assertion",
        "predicate": "Language",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Languages",
        "data_role": "Domain vocabulary",
        "source": "Project vocabulary / language individual."
    },
    {
        "subject": "penguinRandomHouse",
        "type": "Class assertion",
        "predicate": "Publisher",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Publishing",
        "data_role": "Domain data",
        "source": "https://www.penguinrandomhouse.com/"
    },
    {
        "subject": "isbn9780451524935",
        "type": "Class assertion",
        "predicate": "ISBN",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Publishing",
        "data_role": "Domain data",
        "source": "https://www.penguinrandomhouse.com/books/326569/1984-by-george-orwell-with-a-foreword-by-thomas-pynchon/9780451524935/"
    },
    {
        "subject": "nineteenEightyFour",
        "type": "Class assertion",
        "predicate": "Fiction",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.penguinrandomhouse.com/books/326569/1984-by-george-orwell-with-a-foreword-by-thomas-pynchon/9780451524935/"
    },
    {
        "subject": "nineteenEightyFour",
        "type": "Object-property assertion",
        "predicate": "hasISBN",
        "object": "isbn9780451524935",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.penguinrandomhouse.com/books/326569/1984-by-george-orwell-with-a-foreword-by-thomas-pynchon/9780451524935/"
    },
    {
        "subject": "nineteenEightyFour",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "georgeOrwell",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.penguinrandomhouse.com/books/326569/1984-by-george-orwell-with-a-foreword-by-thomas-pynchon/9780451524935/"
    },
    {
        "subject": "nineteenEightyFour",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.penguinrandomhouse.com/books/326569/1984-by-george-orwell-with-a-foreword-by-thomas-pynchon/9780451524935/"
    },
    {
        "subject": "theHobbitHardcover",
        "type": "Class assertion",
        "predicate": "Hardcover",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitHardcover",
        "type": "Object-property assertion",
        "predicate": "editionOf",
        "object": "hobbitWork",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitHardcover",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "jrrTolkien",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitHardcover",
        "type": "Object-property assertion",
        "predicate": "hasPublisher",
        "object": "penguinRandomHouse",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitHardcover",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitPaperback",
        "type": "Class assertion",
        "predicate": "Paperback",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitPaperback",
        "type": "Object-property assertion",
        "predicate": "editionOf",
        "object": "hobbitWork",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitPaperback",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "jrrTolkien",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitPaperback",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitEbook",
        "type": "Class assertion",
        "predicate": "EBook",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitEbook",
        "type": "Object-property assertion",
        "predicate": "editionOf",
        "object": "hobbitWork",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitEbook",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "jrrTolkien",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitEbook",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitAudio",
        "type": "Class assertion",
        "predicate": "Audiobook",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitAudio",
        "type": "Object-property assertion",
        "predicate": "editionOf",
        "object": "hobbitWork",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitAudio",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "jrrTolkien",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "theHobbitAudio",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "centralLibrary",
        "type": "Class assertion",
        "predicate": "Library",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic library / circulation test data; not a claim about a real institution or transaction."
    },
    {
        "subject": "hobbitCopy1",
        "type": "Class assertion",
        "predicate": "LibraryCopy",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic library / circulation test data; not a claim about a real institution or transaction."
    },
    {
        "subject": "hobbitCopy1",
        "type": "Object-property assertion",
        "predicate": "heldBy",
        "object": "centralLibrary",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic library / circulation test data; not a claim about a real institution or transaction."
    },
    {
        "subject": "loan1",
        "type": "Class assertion",
        "predicate": "Loan",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic library / circulation test data; not a claim about a real institution or transaction."
    },
    {
        "subject": "loan1",
        "type": "Object-property assertion",
        "predicate": "loanFor",
        "object": "hobbitCopy1",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic library / circulation test data; not a claim about a real institution or transaction."
    },
    {
        "subject": "youngAdultAudience",
        "type": "Class assertion",
        "predicate": "YoungAdultAudience",
        "object": None,
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Audience & content",
        "data_role": "Domain vocabulary",
        "source": "Project vocabulary."
    },
    {
        "subject": "mathContent",
        "type": "Class assertion",
        "predicate": "EducationalContent",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "mathBook",
        "type": "Class assertion",
        "predicate": "NonFiction",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "mathBook",
        "type": "Object-property assertion",
        "predicate": "containsContent",
        "object": "mathContent",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "mathBook",
        "type": "Object-property assertion",
        "predicate": "hasIllustrator",
        "object": "illustratorX",
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "mathBook",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "childrenAudience",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "childrenAudience",
        "type": "Class assertion",
        "predicate": "ChildrenAudience",
        "object": None,
        "status": "Proposed revision",
        "origin": "Existing in OWL",
        "module": "Audience & content",
        "data_role": "Domain vocabulary",
        "source": "Project vocabulary."
    },
    {
        "subject": "bookYA",
        "type": "Class assertion",
        "predicate": "Fiction",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "bookYA",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "youngAdultAudience",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "hobbitWork",
        "type": "Class assertion",
        "predicate": "LiteraryWork",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "bookAdaptation",
        "type": "Class assertion",
        "predicate": "Fiction",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "bookAdaptation",
        "type": "Object-property assertion",
        "predicate": "adaptationOf",
        "object": "hobbitWork",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "bookA",
        "type": "Class assertion",
        "predicate": "Fiction",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "bookA",
        "type": "Object-property assertion",
        "predicate": "hasSequel",
        "object": "bookB",
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "bookB",
        "type": "Class assertion",
        "predicate": "Fiction",
        "object": None,
        "status": "Existing assertion",
        "origin": "Existing in OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test data; not a claim about a real publication."
    },
    {
        "subject": "jrrTolkien",
        "type": "Class assertion",
        "predicate": "Person",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "People",
        "data_role": "Domain data",
        "source": "https://www.tolkienestate.com/writing/"
    },
    {
        "subject": "csLewis",
        "type": "Class assertion",
        "predicate": "Person",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "People",
        "data_role": "Domain data",
        "source": "https://www.cslewis.com/us/about-cs-lewis/"
    },
    {
        "subject": "janeAusten",
        "type": "Class assertion",
        "predicate": "Person",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "People",
        "data_role": "Domain data",
        "source": "https://anthology.lib.virginia.edu/work/Austen/austen-pride"
    },
    {
        "subject": "ebWhite",
        "type": "Class assertion",
        "predicate": "Person",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "People",
        "data_role": "Domain data",
        "source": "https://www.caa.com/entertainmenttalent/books/author/e-b-white/book/charlottes-web/"
    },
    {
        "subject": "ericCarle",
        "type": "Class assertion",
        "predicate": "Person",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "People",
        "data_role": "Domain data",
        "source": "https://eric-carle.com/about-eric-carle/"
    },
    {
        "subject": "roaldDahl",
        "type": "Class assertion",
        "predicate": "Person",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "People",
        "data_role": "Domain data",
        "source": "https://www.roalddahl.com/stories/matilda"
    },
    {
        "subject": "georgeOrwell",
        "type": "Class assertion",
        "predicate": "Person",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "People",
        "data_role": "Domain data",
        "source": "https://www.orwellfoundation.com/the-orwell-foundation/about/about-george-orwell/"
    },
    {
        "subject": "loisLowry",
        "type": "Class assertion",
        "predicate": "Person",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "People",
        "data_role": "Domain data",
        "source": "https://www.ala.org/winner/giver"
    },
    {
        "subject": "theLionWitchWardrobe",
        "type": "Class assertion",
        "predicate": "Fantasy",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.cslewisinstitute.org/resources/the-lion-the-witch-and-the-wardrobe/"
    },
    {
        "subject": "theLionWitchWardrobe",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "csLewis",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.cslewisinstitute.org/resources/the-lion-the-witch-and-the-wardrobe/"
    },
    {
        "subject": "theLionWitchWardrobe",
        "type": "Object-property assertion",
        "predicate": "partOfSeries",
        "object": "chroniclesOfNarnia",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.cslewisinstitute.org/resources/the-lion-the-witch-and-the-wardrobe/"
    },
    {
        "subject": "theLionWitchWardrobe",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "childrenAudience",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.cslewisinstitute.org/resources/the-lion-the-witch-and-the-wardrobe/"
    },
    {
        "subject": "theLionWitchWardrobe",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.cslewisinstitute.org/resources/the-lion-the-witch-and-the-wardrobe/"
    },
    {
        "subject": "theLionWitchWardrobe",
        "type": "Object-property assertion",
        "predicate": "containsContent",
        "object": "adventureContent",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.cslewisinstitute.org/resources/the-lion-the-witch-and-the-wardrobe/"
    },
    {
        "subject": "prideAndPrejudice",
        "type": "Class assertion",
        "predicate": "Fiction",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://anthology.lib.virginia.edu/work/Austen/austen-pride"
    },
    {
        "subject": "prideAndPrejudice",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "janeAusten",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://anthology.lib.virginia.edu/work/Austen/austen-pride"
    },
    {
        "subject": "prideAndPrejudice",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://anthology.lib.virginia.edu/work/Austen/austen-pride"
    },
    {
        "subject": "prideAndPrejudice",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "adultAudience",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://anthology.lib.virginia.edu/work/Austen/austen-pride"
    },
    {
        "subject": "charlottesWeb",
        "type": "Class assertion",
        "predicate": "Fiction",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.caa.com/entertainmenttalent/books/author/e-b-white/book/charlottes-web/"
    },
    {
        "subject": "charlottesWeb",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "ebWhite",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.caa.com/entertainmenttalent/books/author/e-b-white/book/charlottes-web/"
    },
    {
        "subject": "charlottesWeb",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.caa.com/entertainmenttalent/books/author/e-b-white/book/charlottes-web/"
    },
    {
        "subject": "charlottesWeb",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "childrenAudience",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.caa.com/entertainmenttalent/books/author/e-b-white/book/charlottes-web/"
    },
    {
        "subject": "charlottesWeb",
        "type": "Object-property assertion",
        "predicate": "containsContent",
        "object": "friendshipContent",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.caa.com/entertainmenttalent/books/author/e-b-white/book/charlottes-web/"
    },
    {
        "subject": "charlottesWeb",
        "type": "Object-property assertion",
        "predicate": "hasCopy",
        "object": "charlottesWebCopy1",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.caa.com/entertainmenttalent/books/author/e-b-white/book/charlottes-web/"
    },
    {
        "subject": "veryHungryCaterpillar",
        "type": "Class assertion",
        "predicate": "Fiction",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.penguinrandomhouse.com/books/301943/the-very-hungry-caterpillar-by-eric-carle/"
    },
    {
        "subject": "veryHungryCaterpillar",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "ericCarle",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.penguinrandomhouse.com/books/301943/the-very-hungry-caterpillar-by-eric-carle/"
    },
    {
        "subject": "veryHungryCaterpillar",
        "type": "Object-property assertion",
        "predicate": "hasIllustrator",
        "object": "ericCarle",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.penguinrandomhouse.com/books/301943/the-very-hungry-caterpillar-by-eric-carle/"
    },
    {
        "subject": "veryHungryCaterpillar",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "childrenAudience",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.penguinrandomhouse.com/books/301943/the-very-hungry-caterpillar-by-eric-carle/"
    },
    {
        "subject": "veryHungryCaterpillar",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.penguinrandomhouse.com/books/301943/the-very-hungry-caterpillar-by-eric-carle/"
    },
    {
        "subject": "matilda",
        "type": "Class assertion",
        "predicate": "Fiction",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.roalddahl.com/stories/matilda"
    },
    {
        "subject": "matilda",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "roaldDahl",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.roalddahl.com/stories/matilda"
    },
    {
        "subject": "matilda",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "childrenAudience",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.roalddahl.com/stories/matilda"
    },
    {
        "subject": "matilda",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.roalddahl.com/stories/matilda"
    },
    {
        "subject": "animalFarm",
        "type": "Class assertion",
        "predicate": "Fiction",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.orwellfoundation.com/the-orwell-foundation/orwell/books-by-orwell/animal-farm/"
    },
    {
        "subject": "animalFarm",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "georgeOrwell",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.orwellfoundation.com/the-orwell-foundation/orwell/books-by-orwell/animal-farm/"
    },
    {
        "subject": "animalFarm",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.orwellfoundation.com/the-orwell-foundation/orwell/books-by-orwell/animal-farm/"
    },
    {
        "subject": "animalFarm",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "adultAudience",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.orwellfoundation.com/the-orwell-foundation/orwell/books-by-orwell/animal-farm/"
    },
    {
        "subject": "theGiver",
        "type": "Class assertion",
        "predicate": "Fiction",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.ala.org/winner/giver"
    },
    {
        "subject": "theGiver",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "loisLowry",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.ala.org/winner/giver"
    },
    {
        "subject": "theGiver",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "youngAdultAudience",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.ala.org/winner/giver"
    },
    {
        "subject": "theGiver",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.ala.org/winner/giver"
    },
    {
        "subject": "theGiver",
        "type": "Object-property assertion",
        "predicate": "received",
        "object": "w2",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://www.ala.org/winner/giver"
    },
    {
        "subject": "philosophersStone",
        "type": "Class assertion",
        "predicate": "Fantasy",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "philosophersStone",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "jkRowling",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "philosophersStone",
        "type": "Object-property assertion",
        "predicate": "partOfSeries",
        "object": "harryPotter",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "philosophersStone",
        "type": "Object-property assertion",
        "predicate": "hasSequel",
        "object": "chamberOfSecrets",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "philosophersStone",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "philosophersStone",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "childrenAudience",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "chamberOfSecrets",
        "type": "Class assertion",
        "predicate": "Fantasy",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "chamberOfSecrets",
        "type": "Object-property assertion",
        "predicate": "hasAuthor",
        "object": "jkRowling",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "chamberOfSecrets",
        "type": "Object-property assertion",
        "predicate": "partOfSeries",
        "object": "harryPotter",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "chamberOfSecrets",
        "type": "Object-property assertion",
        "predicate": "inLanguage",
        "object": "english",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "chamberOfSecrets",
        "type": "Object-property assertion",
        "predicate": "hasTargetAudience",
        "object": "childrenAudience",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain data",
        "source": "https://stories.jkrowling.com/faqs/"
    },
    {
        "subject": "chroniclesOfNarnia",
        "type": "Class assertion",
        "predicate": "Series",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Books & formats",
        "data_role": "Domain vocabulary",
        "source": "https://www.cslewis.com/us/about-cs-lewis/"
    },
    {
        "subject": "newberyMedal",
        "type": "Class assertion",
        "predicate": "LiteraryAward",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Awards",
        "data_role": "Domain vocabulary",
        "source": "https://www.ala.org/awards/books-media/john-newbery-medal"
    },
    {
        "subject": "w2",
        "type": "Class assertion",
        "predicate": "AwardWin",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Awards",
        "data_role": "Domain data",
        "source": "https://www.ala.org/winner/giver"
    },
    {
        "subject": "w2",
        "type": "Object-property assertion",
        "predicate": "ofAward",
        "object": "newberyMedal",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Awards",
        "data_role": "Domain data",
        "source": "https://www.ala.org/winner/giver"
    },
    {
        "subject": "english",
        "type": "Class assertion",
        "predicate": "Language",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Languages",
        "data_role": "Domain vocabulary",
        "source": "Project vocabulary / language individual."
    },
    {
        "subject": "friendshipContent",
        "type": "Class assertion",
        "predicate": "Friendship",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic content instance; class meaning defined by project ontology."
    },
    {
        "subject": "adventureContent",
        "type": "Class assertion",
        "predicate": "Content",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic content instance; class meaning defined by project ontology."
    },
    {
        "subject": "schoolLibrary",
        "type": "Class assertion",
        "predicate": "Library",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic library instance."
    },
    {
        "subject": "charlottesWebCopy1",
        "type": "Class assertion",
        "predicate": "LibraryCopy",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic library-copy instance."
    },
    {
        "subject": "charlottesWebCopy1",
        "type": "Object-property assertion",
        "predicate": "heldBy",
        "object": "schoolLibrary",
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic library-copy instance."
    },
    {
        "subject": "adultAudience",
        "type": "Class assertion",
        "predicate": "AdultAudience",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Audience & content",
        "data_role": "Domain vocabulary",
        "source": "Project vocabulary."
    },
    {
        "subject": "illustratorX",
        "type": "Class assertion",
        "predicate": "Person",
        "object": None,
        "status": "Proposed addition",
        "origin": "Proposed for OWL",
        "module": "Test",
        "data_role": "Synthetic test data",
        "source": "Synthetic test individual; not a real person."
    }
]

# Metadata from the workbook's "Named Individuals" sheet.
INDIVIDUAL_METADATA = [{'name': 'theHobbit',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'A representative published edition of The Hobbit; no longer used as the abstract '
                 'work.',
  'source': 'https://www.tolkienestate.com/writing/'},
 {'name': 'deHobbit',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'Dutch translated edition of The Hobbit; linked to the same underlying literary '
                 'work.',
  'source': 'https://www.tolkienestate.com/writing/'},
 {'name': 'hpGobletOfFire',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'Harry Potter and the Goblet of Fire, a fantasy book in the Harry Potter series.',
  'source': 'https://www.thehugoawards.org/hugo-history/2001-hugo-awards/'},
 {'name': 'harryPotter',
  'data_role': 'Domain vocabulary',
  'origin': 'Existing in OWL',
  'description': 'The Harry Potter book series.',
  'source': 'https://stories.jkrowling.com/faqs/'},
 {'name': 'w1',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'Reified award-win event for Harry Potter and the Goblet of Fire.',
  'source': 'https://www.thehugoawards.org/hugo-history/2001-hugo-awards/'},
 {'name': 'hugoAward',
  'data_role': 'Domain vocabulary',
  'origin': 'Existing in OWL',
  'description': 'The Hugo Award, represented as a literary award.',
  'source': 'https://www.thehugoawards.org/hugo-history/2001-hugo-awards/'},
 {'name': 'jkRowling',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'J.K. Rowling.',
  'source': 'https://stories.jkrowling.com/faqs/'},
 {'name': 'nijntje',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'A Dutch Nijntje/Miffy picture-book record. The local closure is intentionally '
                 'retained only for this individual.',
  'source': 'https://www.miffy.com/'},
 {'name': 'dickBruna',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'Dick Bruna, author and illustrator of Nijntje.',
  'source': 'https://www.miffy.com/'},
 {'name': 'dutch',
  'data_role': 'Domain vocabulary',
  'origin': 'Existing in OWL',
  'description': 'The Dutch language.',
  'source': 'Project vocabulary / language individual.'},
 {'name': 'penguinRandomHouse',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'Publisher individual used for The Hobbit hardcover edition.',
  'source': 'https://www.penguinrandomhouse.com/'},
 {'name': 'isbn9780451524935',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'ISBN individual linked to the Nineteen Eighty-Four edition.',
  'source': 'https://www.penguinrandomhouse.com/books/326569/1984-by-george-orwell-with-a-foreword-by-thomas-pynchon/9780451524935/'},
 {'name': 'nineteenEightyFour',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'A specific edition record for Nineteen Eighty-Four by George Orwell.',
  'source': 'https://www.penguinrandomhouse.com/books/326569/1984-by-george-orwell-with-a-foreword-by-thomas-pynchon/9780451524935/'},
 {'name': 'theHobbitHardcover',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'Hardcover edition of The Hobbit, linked to the abstract work.',
  'source': 'https://www.tolkienestate.com/writing/'},
 {'name': 'theHobbitPaperback',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'Paperback edition of The Hobbit, linked to the abstract work.',
  'source': 'https://www.tolkienestate.com/writing/'},
 {'name': 'theHobbitEbook',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'Electronic edition of The Hobbit, linked to the abstract work.',
  'source': 'https://www.tolkienestate.com/writing/'},
 {'name': 'theHobbitAudio',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'Audiobook edition of The Hobbit, linked to the abstract work.',
  'source': 'https://www.tolkienestate.com/writing/'},
 {'name': 'centralLibrary',
  'data_role': 'Synthetic test data',
  'origin': 'Existing in OWL',
  'description': 'The library holding the recorded Hobbit copy.',
  'source': 'Synthetic library / circulation test data; not a claim about a real institution or '
            'transaction.'},
 {'name': 'hobbitCopy1',
  'data_role': 'Synthetic test data',
  'origin': 'Existing in OWL',
  'description': 'A particular copy of The Hobbit held by Central Library.',
  'source': 'Synthetic library / circulation test data; not a claim about a real institution or '
            'transaction.'},
 {'name': 'loan1',
  'data_role': 'Synthetic test data',
  'origin': 'Existing in OWL',
  'description': 'A loan record for the Hobbit library copy.',
  'source': 'Synthetic library / circulation test data; not a claim about a real institution or '
            'transaction.'},
 {'name': 'youngAdultAudience',
  'data_role': 'Domain vocabulary',
  'origin': 'Existing in OWL',
  'description': 'Named audience individual representing young-adult readers.',
  'source': 'Project vocabulary.'},
 {'name': 'mathContent',
  'data_role': 'Synthetic test data',
  'origin': 'Existing in OWL',
  'description': 'Synthetic educational-content individual used to test educational-book '
                 'classification.',
  'source': 'Synthetic test data; not a claim about a real publication.'},
 {'name': 'mathBook',
  'data_role': 'Synthetic test data',
  'origin': 'Existing in OWL',
  'description': 'Synthetic non-fiction example used to test educational and illustrated-book '
                 'classifications.',
  'source': 'Synthetic test data; not a claim about a real publication.'},
 {'name': 'childrenAudience',
  'data_role': 'Domain vocabulary',
  'origin': 'Existing in OWL',
  'description': 'Named audience individual representing child readers; not a child person.',
  'source': 'Project vocabulary.'},
 {'name': 'bookYA',
  'data_role': 'Synthetic test data',
  'origin': 'Existing in OWL',
  'description': 'Synthetic fiction book used to test the YoungAdultBook definition.',
  'source': 'Synthetic test data; not a claim about a real publication.'},
 {'name': 'hobbitWork',
  'data_role': 'Domain data',
  'origin': 'Existing in OWL',
  'description': 'The abstract literary work underlying the various editions of The Hobbit.',
  'source': 'https://www.tolkienestate.com/writing/'},
 {'name': 'bookAdaptation',
  'data_role': 'Synthetic test data',
  'origin': 'Existing in OWL',
  'description': 'Synthetic book adapted from the Hobbit literary work, used to test AdaptedBook.',
  'source': 'Synthetic test data; not a claim about a real publication.'},
 {'name': 'bookA',
  'data_role': 'Synthetic test data',
  'origin': 'Existing in OWL',
  'description': 'Synthetic first book in a two-book sequel example.',
  'source': 'Synthetic test data; not a claim about a real publication.'},
 {'name': 'bookB',
  'data_role': 'Synthetic test data',
  'origin': 'Existing in OWL',
  'description': 'Synthetic second book in a two-book sequel example.',
  'source': 'Synthetic test data; not a claim about a real publication.'},
 {'name': 'jrrTolkien',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'J.R.R. Tolkien, author of The Hobbit.',
  'source': 'https://www.tolkienestate.com/writing/'},
 {'name': 'csLewis',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'C.S. Lewis, author of The Lion, the Witch and the Wardrobe.',
  'source': 'https://www.cslewis.com/us/about-cs-lewis/'},
 {'name': 'janeAusten',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'Jane Austen, author of Pride and Prejudice.',
  'source': 'https://anthology.lib.virginia.edu/work/Austen/austen-pride'},
 {'name': 'ebWhite',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': "E.B. White, author of Charlotte's Web.",
  'source': 'https://www.caa.com/entertainmenttalent/books/author/e-b-white/book/charlottes-web/'},
 {'name': 'ericCarle',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'Eric Carle, author and illustrator of The Very Hungry Caterpillar.',
  'source': 'https://eric-carle.com/about-eric-carle/'},
 {'name': 'roaldDahl',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'Roald Dahl, author of Matilda.',
  'source': 'https://www.roalddahl.com/stories/matilda'},
 {'name': 'georgeOrwell',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'George Orwell, author of Animal Farm and Nineteen Eighty-Four.',
  'source': 'https://www.orwellfoundation.com/the-orwell-foundation/about/about-george-orwell/'},
 {'name': 'loisLowry',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'Lois Lowry, author of The Giver.',
  'source': 'https://www.ala.org/winner/giver'},
 {'name': 'theLionWitchWardrobe',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'The Lion, the Witch and the Wardrobe, a fantasy title in The Chronicles of '
                 'Narnia.',
  'source': 'https://www.cslewisinstitute.org/resources/the-lion-the-witch-and-the-wardrobe/'},
 {'name': 'prideAndPrejudice',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'Pride and Prejudice, a work of fiction by Jane Austen.',
  'source': 'https://anthology.lib.virginia.edu/work/Austen/austen-pride'},
 {'name': 'charlottesWeb',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': "Charlotte's Web by E.B. White; a child-audience fiction book with a library "
                 'copy.',
  'source': 'https://www.caa.com/entertainmenttalent/books/author/e-b-white/book/charlottes-web/'},
 {'name': 'veryHungryCaterpillar',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'The Very Hungry Caterpillar, written and illustrated by Eric Carle.',
  'source': 'https://www.penguinrandomhouse.com/books/301943/the-very-hungry-caterpillar-by-eric-carle/'},
 {'name': 'matilda',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'Matilda by Roald Dahl.',
  'source': 'https://www.roalddahl.com/stories/matilda'},
 {'name': 'animalFarm',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'Animal Farm by George Orwell.',
  'source': 'https://www.orwellfoundation.com/the-orwell-foundation/orwell/books-by-orwell/animal-farm/'},
 {'name': 'theGiver',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'The Giver by Lois Lowry; 1994 John Newbery Medal winner.',
  'source': 'https://www.ala.org/winner/giver'},
 {'name': 'philosophersStone',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': "Harry Potter and the Philosopher's Stone, first book in the series.",
  'source': 'https://stories.jkrowling.com/faqs/'},
 {'name': 'chamberOfSecrets',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': 'Harry Potter and the Chamber of Secrets, second book in the series.',
  'source': 'https://stories.jkrowling.com/faqs/'},
 {'name': 'chroniclesOfNarnia',
  'data_role': 'Domain vocabulary',
  'origin': 'Proposed for OWL',
  'description': 'The Chronicles of Narnia book series.',
  'source': 'https://www.cslewis.com/us/about-cs-lewis/'},
 {'name': 'newberyMedal',
  'data_role': 'Domain vocabulary',
  'origin': 'Proposed for OWL',
  'description': 'The John Newbery Medal.',
  'source': 'https://www.ala.org/awards/books-media/john-newbery-medal'},
 {'name': 'w2',
  'data_role': 'Domain data',
  'origin': 'Proposed for OWL',
  'description': "Reified award-win event for The Giver's 1994 John Newbery Medal.",
  'source': 'https://www.ala.org/winner/giver'},
 {'name': 'english',
  'data_role': 'Domain vocabulary',
  'origin': 'Proposed for OWL',
  'description': 'The English language.',
  'source': 'Project vocabulary / language individual.'},
 {'name': 'friendshipContent',
  'data_role': 'Synthetic test data',
  'origin': 'Proposed for OWL',
  'description': 'A named content individual used in the Friendship content examples.',
  'source': 'Synthetic content instance; class meaning defined by project ontology.'},
 {'name': 'adventureContent',
  'data_role': 'Synthetic test data',
  'origin': 'Proposed for OWL',
  'description': 'A generic content individual used in the Narnia test record.',
  'source': 'Synthetic content instance; class meaning defined by project ontology.'},
 {'name': 'schoolLibrary',
  'data_role': 'Synthetic test data',
  'origin': 'Proposed for OWL',
  'description': 'A synthetic school-library individual for the holdings query.',
  'source': 'Synthetic library instance.'},
 {'name': 'charlottesWebCopy1',
  'data_role': 'Synthetic test data',
  'origin': 'Proposed for OWL',
  'description': "Synthetic library copy of Charlotte's Web held by the school library.",
  'source': 'Synthetic library-copy instance.'},
 {'name': 'adultAudience',
  'data_role': 'Domain vocabulary',
  'origin': 'Proposed for OWL',
  'description': 'Named audience individual representing adult readers.',
  'source': 'Project vocabulary.'},
 {'name': 'illustratorX',
  'data_role': 'Synthetic test data',
  'origin': 'Proposed for OWL',
  'description': 'Synthetic illustrator individual used only by the mathBook test case; avoids '
                 'assigning a fictitious role to Dick Bruna.',
  'source': 'Synthetic test individual; not a real person.'}]

if not isinstance(INDIVIDUAL_METADATA, list) or not all(
    isinstance(item, dict) and 'name' in item for item in INDIVIDUAL_METADATA
):
    raise TypeError('INDIVIDUAL_METADATA must be a list of metadata dictionaries.')

# ---------------------------------------------------------------------------
# 2. TBox: named classes
# ---------------------------------------------------------------------------

with onto:
    # Core classes
    class Book(Thing): pass
    class Series(Thing): pass
    class Person(Thing): pass
    class Audience(Thing): pass
    class Content(Thing): pass
    class MatureContent(Content): pass
    class Friendship(Content): pass
    class LiteraryAward(Thing): pass
    class AwardWin(Thing): pass
    class Language(Thing): pass

    # Book genres
    class Fiction(Book): pass
    class NonFiction(Book): pass
    class Fantasy(Fiction): pass

    # Audience value partition
    class ChildrenAudience(Audience): pass
    class YoungAdultAudience(Audience): pass
    class AdultAudience(Audience): pass

    # Publishing and edition classes
    class Organization(Thing): pass
    class Publisher(Organization): pass
    class ISBN(Thing): pass
    class Hardcover(Book): pass
    class Paperback(Book): pass
    class EBook(Book): pass
    class Audiobook(Book): pass

    # Other classes
    class EducationalContent(Content): pass
    class LiteraryWork(Thing): pass
    class Adaptation(LiteraryWork): pass
    class Library(Organization): pass
    class LibraryCopy(Thing): pass
    class Loan(Thing): pass

    # Annotation properties preserve provenance and the test/domain distinction.
    class dataRole(AnnotationProperty): pass
    class sourceEvidence(AnnotationProperty): pass
    class recordOrigin(AnnotationProperty): pass
    class descriptionNote(AnnotationProperty): pass

    # Covering axiom and disjointness axioms.
    Book.equivalent_to.append(Fiction | NonFiction)
    AllDisjoint([Fiction, NonFiction])
    AllDisjoint([Person, Book])
    AllDisjoint([Series, Book])
    AllDisjoint([Audience, Person])
    AllDisjoint([Content, Book])
    AllDisjoint([LiteraryAward, Book])
    AllDisjoint([Language, Book])
    AllDisjoint([Friendship, MatureContent])
    AllDisjoint([LibraryCopy, Book])

    # Audience value partition: every Audience is one of the three categories.
    Audience.equivalent_to.append(
        ChildrenAudience | YoungAdultAudience | AdultAudience
    )
    AllDisjoint([ChildrenAudience, YoungAdultAudience, AdultAudience])

# ---------------------------------------------------------------------------
# 3. RBox: object properties, domains, ranges and property characteristics
# ---------------------------------------------------------------------------

with onto:
    class hasAuthor(ObjectProperty):
        domain = [Book]
        range = [Person]

    class isAuthorOf(ObjectProperty):
        domain = [Person]
        range = [Book]
        inverse_property = hasAuthor

    class hasIllustrator(ObjectProperty):
        domain = [Book]
        range = [Person]

    class hasTargetAudience(ObjectProperty):
        domain = [Book]
        range = [Audience]

    class containsContent(ObjectProperty):
        domain = [Book]
        range = [Content]

    class partOfSeries(ObjectProperty):
        domain = [Book]
        range = [Series]

    class translationOf(ObjectProperty):
        domain = [Book]
        range = [Book]

    class inLanguage(ObjectProperty, FunctionalProperty):
        domain = [Book]
        range = [Language]

    class received(ObjectProperty):
        domain = [Book]
        range = [AwardWin]

    class ofAward(ObjectProperty):
        domain = [AwardWin]
        range = [LiteraryAward]

    class hasPublisher(ObjectProperty):
        domain = [Book]
        range = [Publisher]

    class hasISBN(ObjectProperty, FunctionalProperty, InverseFunctionalProperty):
        domain = [Book]
        range = [ISBN]

    class hasCopy(ObjectProperty):
        domain = [Book]
        range = [LibraryCopy]

    class heldBy(ObjectProperty):
        domain = [LibraryCopy]
        range = [Library]

    class loanFor(ObjectProperty):
        domain = [Loan]
        range = [LibraryCopy]

    class hasSequel(ObjectProperty, AsymmetricProperty, IrreflexiveProperty):
        domain = [Book]
        range = [Book]

    class hasPreviousBook(ObjectProperty):
        domain = [Book]
        range = [Book]
        inverse_property = hasSequel

    class adaptationOf(ObjectProperty):
        domain = [Book]
        range = [LiteraryWork]

    class editionOf(ObjectProperty, FunctionalProperty):
        domain = [Book]
        range = [LiteraryWork]

    class heldIn(ObjectProperty):
        domain = [Book]
        range = [Library]

    # A property_chain entry must be an Owlready2 PropertyChain object,
    # not a plain Python list of ObjectProperty classes.
    heldIn.property_chain.append(PropertyChain([hasCopy, heldBy]))


with onto:
    # This is the named individual used in {dutch}.
    dutch = Language("dutch")

    # Defined classes (EquivalentClasses axioms)
    class Author(Thing):
        equivalent_to = [Person & isAuthorOf.some(Book)]

    class TranslatedBook(Thing):
        equivalent_to = [
            Book & translationOf.some(Book) & inLanguage.some(Language)
        ]

    class SeriesBook(Thing):
        equivalent_to = [Book & partOfSeries.some(Series)]

    class IllustratedBook(Thing):
        equivalent_to = [Book & hasIllustrator.some(Person)]

    class PictureBook(Thing):
        equivalent_to = [
            IllustratedBook & hasTargetAudience.some(ChildrenAudience)
        ]

    class ChildrensFantasyBook(Thing):
        equivalent_to = [
            Fantasy & hasTargetAudience.some(ChildrenAudience)
        ]

    class ChildFriendlyBook(Thing):
        equivalent_to = [
            Book
            & containsContent.some(Content)
            & containsContent.only(Not(MatureContent))
        ]

    class PrizeWinningBook(Thing):
        equivalent_to = [
            Book & received.some(
                AwardWin & ofAward.some(LiteraryAward)
            )
        ]

    class AwardWinningAuthor(Thing):
        equivalent_to = [
            Author & isAuthorOf.some(PrizeWinningBook)
        ]

    class DutchBook(Thing):
        equivalent_to = [Book & inLanguage.value(dutch)]

    class PublishedBook(Thing):
        equivalent_to = [Book & hasPublisher.some(Publisher)]

    class EducationalBook(Thing):
        equivalent_to = [Book & containsContent.some(EducationalContent)]

    class YoungAdultBook(Thing):
        equivalent_to = [
            Book & hasTargetAudience.some(YoungAdultAudience)
        ]

    class IllustratedEducationalBook(Thing):
        equivalent_to = [EducationalBook & IllustratedBook]

    class ChildrensEducationalBook(Thing):
        equivalent_to = [
            EducationalBook & hasTargetAudience.some(ChildrenAudience)
        ]

    class SequelBook(Thing):
        equivalent_to = [Book & hasPreviousBook.some(Book)]

    class BookWithSequel(Thing):
        equivalent_to = [Book & hasSequel.some(Book)]

    class AdaptedBook(Thing):
        equivalent_to = [Book & adaptationOf.some(LiteraryWork)]

    class LibraryAvailableBook(Thing):
        equivalent_to = [
            Book & hasCopy.some(
                LibraryCopy & heldBy.some(Library)
            )
        ]

    class MonolingualBook(Thing):
        equivalent_to = [Book & inLanguage.exactly(1, Language)]

    class TranslatedChildrenBook(Thing):
        equivalent_to = [
            TranslatedBook & hasTargetAudience.some(ChildrenAudience)
        ]

    # Reification: an AwardWin is connected to at least one LiteraryAward.
    AwardWin.is_a.append(ofAward.some(LiteraryAward))


with onto:
    individuals = {}
    for name in INDIVIDUAL_NAMES:
        if name == "dutch":
            individuals[name] = dutch
        else:
            individuals[name] = Thing(name)

    # Preserve the data role (Domain data / Domain vocabulary / Synthetic test data),
    # origin, description and source as annotation assertions.
    if len(INDIVIDUAL_METADATA) != len(individuals):
        raise ValueError(
            f'Expected metadata for {len(individuals)} individuals, '
            f'got {len(INDIVIDUAL_METADATA)}.'
        )

    for item in INDIVIDUAL_METADATA:
        individual = individuals[item["name"]]
        individual.dataRole.append(item["data_role"])
        individual.recordOrigin.append(item["origin"])
        if item.get("description"):
            individual.descriptionNote.append(item["description"])
        if item.get("source"):
            individual.sourceEvidence.append(item["source"])

    assertion_status_count = Counter()

    for row in ABOX_ASSERTIONS:
        subject_name = row["subject"]
        assertion_type = row["type"]
        predicate = row["predicate"]
        object_name = row["object"]

        if subject_name not in individuals:
            raise ValueError(f"Unknown ABox subject: {subject_name}")

        subject = individuals[subject_name]
        assertion_status_count[row["status"]] += 1

        if assertion_type == "Class assertion":
            cls = onto[predicate]
            if cls is None:
                raise ValueError(f"Unknown class in ABox: {predicate}")
            if cls not in subject.is_a:
                subject.is_a.append(cls)

        elif assertion_type == "Object-property assertion":
            prop = onto[predicate]
            if prop is None:
                raise ValueError(f"Unknown object property in ABox: {predicate}")
            if object_name not in individuals:
                raise ValueError(
                    f"Unknown object filler {object_name} for {predicate}"
                )
            obj = individuals[object_name]
            values = prop[subject]
            if obj not in values:
                values.append(obj)

        elif assertion_type == "Anonymous class assertion":
            # The workbook currently uses this only for nijntje's local closure:
            # nijntje : forall containsContent.Friendship
            if (
                predicate == "Universal restriction"
                and object_name == "∀containsContent.Friendship"
            ):
                subject.is_a.append(containsContent.only(Friendship))
            else:
                raise ValueError(
                    "Unsupported anonymous class assertion: "
                    f"{subject_name} / {predicate} / {object_name}"
                )
        else:
            raise ValueError(f"Unsupported ABox assertion type: {assertion_type}")

# ---------------------------------------------------------------------------
# 6. Validation and serialization
# ---------------------------------------------------------------------------

assert len(individuals) == 56, f"Expected 56 active individuals, got {len(individuals)}"
assert len(ABOX_ASSERTIONS) == 138, (
    f"Expected 138 ABox assertions, got {len(ABOX_ASSERTIONS)}"
)

# Check that each property in the ABox exists in the ontology.
used_properties = {
    row["predicate"] for row in ABOX_ASSERTIONS
    if row["type"] == "Object-property assertion"
}
missing_properties = [name for name in used_properties if onto[name] is None]
if missing_properties:
    raise ValueError(f"Undefined object properties in ABox: {missing_properties}")

if RUN_REASONER:
    print("Running HermiT reasoner...")
    with onto:
        sync_reasoner(infer_property_values=True)
    print("HermiT reasoning completed.")

onto.save(file=str(OUTPUT_FILE), format="rdfxml")

print("\nOWL ontology generated successfully:")
print(f"  Output: {OUTPUT_FILE}")
print(f"  Named individuals: {len(list(onto.individuals()))}")
print(f"  Classes: {len(list(onto.classes()))}")
print(f"  Object properties: {len(list(onto.object_properties()))}")
print(f"  ABox assertions imported: {len(ABOX_ASSERTIONS)}")
print(f"  Assertion status counts: {dict(assertion_status_count)}")
print(f"  Reasoner executed: {RUN_REASONER}")
