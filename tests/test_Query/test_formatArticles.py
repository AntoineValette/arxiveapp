from Query import formatArticles

class FauxArticle:
    """Classe pour simuler les articles"""
    #Necessaire car les requetes renvoient des objets dont les attributs sont les colonnes de la table arXiv
    #Si je devais refaire mon travail, j'aurais fait en sorte de pouvoir réutiliser la classe Article...
    #Mais quand je l'ai créé, la classe articles était bien différente...
    def __init__(self, Id, Title, Publication_Date, Update_Date, Authors, Categories, Summary):
        self.Id = Id
        self.Title = Title
        self.Publication_Date = Publication_Date
        self.Update_Date = Update_Date
        self.Authors = Authors
        self.Categories = Categories
        self.Summary = Summary

def test_formatArticles():
    #un exemple de query à mettre en forme
    query = [
        FauxArticle(
            Id="http://arxiv.org/abs/1234.56789v1",
            Title="Test Article 1",
            Publication_Date="2025-01-01",
            Update_Date="2025-01-02",
            Authors="['Author One', 'Author Two']",
            Categories="['cs.AI', 'cs.LG']",
            Summary="This is a test summary for article 1."
        ),
        FauxArticle(
            Id="http://arxiv.org/abs/9876.54321v1",
            Title="Test Article 2",
            Publication_Date="2025-02-01",
            Update_Date="2025-02-02",
            Authors="['Author Three']",
            Categories="['cs.CV']",
            Summary="This is a test summary for article 2."
        ),
    ]

    expected_output = [
        {
            "Id": "http://arxiv.org/abs/1234.56789v1",
            "Title": "Test Article 1",
            "Publication_Date": "2025-01-01",
            "Update_Date": "2025-01-02",
            "Authors": "['Author One', 'Author Two']",
            "Categories": "['cs.AI', 'cs.LG']",
            "Summary": "This is a test summary for article 1."
        },
        {
            "Id": "http://arxiv.org/abs/9876.54321v1",
            "Title": "Test Article 2",
            "Publication_Date": "2025-02-01",
            "Update_Date": "2025-02-02",
            "Authors": "['Author Three']",
            "Categories": "['cs.CV']",
            "Summary": "This is a test summary for article 2."
        },
    ]

    output = formatArticles(query)
    assert output == expected_output

def test_formatArticles_empty():
        query = []
        expected_output = []
        output = formatArticles(query)
        assert output == expected_output