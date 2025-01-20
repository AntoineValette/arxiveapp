def formatArticles(query):
    """Retourne une liste d'articles sous une forme structurée (JSON) et propre."""
    articles_list = []
    for article in query:

        articles_list.append({"Id": article.Id,
            "Title": article.Title,
            "Publication_Date": article.Publication_Date,
            "Update_Date": article.Update_Date,
            "Authors": article.Authors,
            "Categories": article.Categories,
            "Summary": article.Summary
        })
    return articles_list