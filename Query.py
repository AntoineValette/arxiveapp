"""
Query Module
============
Ce module contient une fonction pour faciliter
la mise en forme des endpoints GET.
"""


def formatArticles(query):
    """
    Retourne une liste d'articles sous une forme structurée (JSON) et propre
    """
    articles_list = []
    for article in query:

        articles_list.append(
            {
                "Id": article.Id,
                "Title": article.title,
                "Publication_Date": article.pub_date,
                "Update_Date": article.update_date,
                "Authors": article.authors,
                "Categories": article.categories,
                "Summary": article.summary,
            }
        )
    return articles_list
