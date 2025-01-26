from Query import formatArticles
from tests.conftest import valid_article
from Article import Article


def test_formatArticles():
    """
    teste le fonctionnement normal de formatArticles()
    """
    query = [valid_article(),Article("mon_ID_de_test")]

    expected_output =[
        {
            "Id": "http://arxiv.org/abs/2501.10360v1",
            "Title": "FaceXBench: Evaluating Multimodal LLMs on Face Understanding",
            "Publication_Date": "2025-01-17 18:59:55",
            "Update_Date": "2025-01-17 18:59:55",
            "Authors": "['Kartik Narayan', 'Vibashan VS', 'Vishal M. Patel']",
            "Categories": "['cs.CV']",
            "Summary": "TMultimodal Large Language Models (MLLMs) demonstrate impressive problem-solving abilities across a wide range of tasks and domains. However, their capacity for face understanding has not been systematically studied. To address this gap, we introduce FaceXBench, a comprehensive benchmark designed to evaluate MLLMs on complex face understanding tasks. FaceXBench includes 5,000 multimodal multiple-choice questions derived from 25 public datasets and a newly created dataset, FaceXAPI. These question...."

        },
        {
            "Id": "mon_ID_de_test",
            "Title": "",
            "Publication_Date": "2000-01-01 00:00:00",
            "Update_Date": "2000-01-01 00:00:00",
            "Authors": "",
            "Categories": "",
            "Summary": ""
        }]

    output = formatArticles(query)
    assert output == expected_output

def test_formatArticles_empty():
    """
    teste le fonctionnement de formatArticles() si la query en paramètre est vide
    """
    query = []
    expected_output = []
    output = formatArticles(query)
    assert output == expected_output

