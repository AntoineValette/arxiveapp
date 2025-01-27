class Entry:
    """
    classe créée pour simuler une entry d'une feed
    réutilisable  dans plusieurs fichiers de test sans créer de dépendances directes entre les fichiers de test
    """

    def __init__(
        self,
        id,
        guidislink,
        link,
        updated,
        updated_parsed,
        published,
        published_parsed,
        title,
        title_detail,
        summary,
        summary_detail,
        authors,
        author_detail,
        author,
        arxiv_comment,
        links,
        arxiv_primary_category,
        tags,
    ):
        self.id = id
        self.guidislink = guidislink
        self.link = link
        self.updated = updated
        self.updated_parsed = updated_parsed
        self.published = published
        self.published_parsed = published_parsed
        self.title = title
        self.title_detail = title_detail
        self.summary = summary
        self.summary_detail = summary_detail
        self.authors = authors
        self.author_detail = author_detail
        self.author = author
        self.arxiv_comment = arxiv_comment
        self.links = links
        self.arxiv_primary_category = arxiv_primary_category
        self.tags = tags


"""
class Author:
"""
# classe créée pour le dernier test
"""
    def __init__(self, name):
        self.name = name
"""
