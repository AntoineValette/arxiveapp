from Article import Article


def test_article_type_validation():
    """ "
    vérifie les types  et les valeurs des attributs d'un article par défaut
    """
    article = Article(Id="test_id")
    assert isinstance(article.Id, str)
    assert isinstance(article.title, str)
    assert isinstance(article.pub_date, str)
    assert isinstance(article.update_date, str)
    assert isinstance(article.categories, str)
    assert isinstance(article.authors, str)
    assert isinstance(article.summary, str)

    # Vérifier les valeurs par défaut
    assert article.Id == "test_id"
    assert article.title == ""
    assert article.pub_date == "2000-01-01 00:00:00"
    assert article.update_date == "2000-01-01 00:00:00"
    assert article.authors == ""
    assert article.categories == ""
    assert article.summary == ""


def test_article_custom_values():
    """
    Créer un article avec des valeurs spécifiques
    """

    # le but est de tester la Classe Article, donc on 'utilise pas valid_article()
    article = Article(
        Id="http://arxiv.org/abs/2501.10360v1",
        title="FaceXBench: Evaluating Multimodal LLMs on Face Understanding",
        pub_date="2025-01-17 18:59:55",
        update_date="2025-01-17 18:59:55",
        authors="['Kartik Narayan', 'Vibashan VS', 'Vishal M. Patel']",
        categories="['cs.CV']",
        summary="""TMultimodal Large Language Models (MLLMs) demonstrate impressive
problem-solving abilities across a wide range of tasks and domains. However,
their capacity for face understanding has not been systematically studied. To
address this gap, we introduce FaceXBench, a comprehensive benchmark designed
to evaluate MLLMs on complex face understanding tasks. FaceXBench includes
5,000 multimodal multiple-choice questions derived from 25 public datasets and
a newly created dataset, FaceXAPI. These question....""",
    )

    # Vérifier les valeurs
    assert article.Id == "http://arxiv.org/abs/2501.10360v1"
    assert (
        article.title == "FaceXBench: Evaluating Multimodal LLMs on Face Understanding"
    )
    assert article.pub_date == "2025-01-17 18:59:55"
    assert article.update_date == "2025-01-17 18:59:55"
    assert article.authors == "['Kartik Narayan', 'Vibashan VS', 'Vishal M. Patel']"
    # assert article.primary_cat == "cs.CV"
    assert article.categories == "['cs.CV']"
    assert (
        article.summary
        == """TMultimodal Large Language Models (MLLMs) demonstrate impressive
problem-solving abilities across a wide range of tasks and domains. However,
their capacity for face understanding has not been systematically studied. To
address this gap, we introduce FaceXBench, a comprehensive benchmark designed
to evaluate MLLMs on complex face understanding tasks. FaceXBench includes
5,000 multimodal multiple-choice questions derived from 25 public datasets and
a newly created dataset, FaceXAPI. These question...."""
    )
