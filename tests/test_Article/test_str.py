from Article import Article
from tests.test_helpers import Author

def test_article_init_simple():
    """
    scénario d'affichage d'un article par défaut
    """
    article = Article(id="test_id")

    expected_output = (
        f"Id : test_id\n"
        f"Title : \n"
        f"Publication Date : 2000-01-01 00:00:00\n"
        f"Update Date : 2000-01-01 00:00:00\n"
        f"Authors : \n"
        f"Primary Category : \n"
        f"Secondary Categories : \n"
        f"Summary : ...\n"
    )

    assert str(article) == expected_output


def test_article_str_articleModifieManuellement():
    """
    scénario d'affichage d'un article créé manuellement
    (normalement, impossible en prod car la classe article n'est pas utilisée entre la base de données et l'app)
    """
    article = Article(
        id="mon ID",
        title="Titre",
        pub_date="2025-01-17 18:59:55",
        update_date="2025-01-17 18:59:55",
        authors='Dupont',
        primary_cat="cs.CV",
        secondary_cat='cs.CV, cs.ML',
        summary="""Mon résumé"""
    )

    expected_output = (
        f"Id : mon ID\n"
        f"Title : Titre\n"
        f"Publication Date : 2025-01-17 18:59:55\n"
        f"Update Date : 2025-01-17 18:59:55\n"
        f"Authors : Dupont\n"
        f"Primary Category : cs.CV\n"
        f"Secondary Categories : cs.CV, cs.ML\n"
        f"Summary : Mon résumé...\n"
    )

    assert str(article) == expected_output


def test_article_str():
    """
    scénario d'affichage d'un article issu de l'api ArXiv
    La particularité : les auteurs sont des objets
    """
    # Créer des objets Author => arXiv renvoie des objets...
    authors = [Author(name='Kartik Narayan'), Author(name='Vibashan VS'), Author(name='Vishal M. Patel')]

    article = Article(
        id="http://arxiv.org/abs/2501.10360v1",
        title="FaceXBench: Evaluating Multimodal LLMs on Face Understanding",
        pub_date="2025-01-17 18:59:55",
        update_date="2025-01-17 18:59:55",
        authors=authors,  # Liste d'objets Author
        primary_cat="cs.CV",
        secondary_cat=[{'term': 'cs.CV'}, {'term': 'cs.AI'}],
        summary="""Multimodal Large Language Models (MLLMs) demonstrate impressive
        problem-solving abilities across a wide range of tasks and domains. However,
        their capacity for face understanding has not been systematically studied. To
        address this gap, we introduce FaceXBench, a comprehensive benchmark designed
        to evaluate MLLMs on complex face understanding tasks. FaceXBench includes
        5,000 multimodal multiple-choice questions derived from 25 public datasets and
        a newly created dataset, FaceXAPI. These questions are part of our extensive analysis..."""
    )

    truncated_summary = article.summary[:500] + "..."

    expected_output = (
        f"Id : http://arxiv.org/abs/2501.10360v1\n"
        f"Title : FaceXBench: Evaluating Multimodal LLMs on Face Understanding\n"
        f"Publication Date : 2025-01-17 18:59:55\n"
        f"Update Date : 2025-01-17 18:59:55\n"
        f"Authors : Kartik Narayan, Vibashan VS, Vishal M. Patel\n"
        f"Primary Category : cs.CV\n"
        f"Secondary Categories : cs.CV, cs.AI\n"
        f"Summary : {truncated_summary}\n"
    )

    # Vérifier que str(article) correspond au résultat attendu
    assert str(article) == expected_output

