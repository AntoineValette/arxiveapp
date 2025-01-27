from Article import Article

def test_article_init_simple():
    """
    scénario d'affichage d'un article par défaut
    """
    article = Article(Id="test_id")

    expected_output = (
        "Id : test_id\n"
        "Title : \n"
        "Publication Date : 2000-01-01 00:00:00\n"
        "Update Date : 2000-01-01 00:00:00\n"
        "Authors : \n"
        "Categories : \n"
        "Summary : ...\n"
    )

    assert str(article) == expected_output


def test_article_str_():
    """
    scénario d'affichage d'un article
    """
    article = Article(
        Id="mon ID",
        title="Titre",
        pub_date="2025-01-17 18:59:55",
        update_date="2025-01-17 18:59:55",
        authors='Dupont',
        categories='cs.CV, cs.ML',
        summary="""Mon résumé"""
    )

    expected_output = (
        "Id : mon ID\n"
        "Title : Titre\n"
        "Publication Date : 2025-01-17 18:59:55\n"
        "Update Date : 2025-01-17 18:59:55\n"
        "Authors : Dupont\n"
        "Categories : cs.CV, cs.ML\n"
        "Summary : Mon résumé...\n"
    )

    assert str(article) == expected_output



