
class Article:
    """
    classe Article, utile pour manipuler les articles issues de ArXiv
    """
    def __init__(self, Id,
                 title="",
                 pub_date='2000-01-01 00:00:00',
                 update_date='2000-01-01 00:00:00',
                 authors="",
                 categories="",
                 summary=""):
        self.Id = Id
        self.title = title
        self.pub_date = pub_date
        self.update_date = update_date
        self.authors = authors
        self.categories = categories
        self.summary = summary

    def __str__(self):
        """
        Affiche les différentes infos d'un article
        """
        s = f"Id : {self.Id}\n"
        s += f"Title : {self.title}\n"
        s += f"Publication Date : {self.pub_date}\n"
        s += f"Update Date : {self.update_date}\n"
        #if type (self.):
        #    s += f"Authors : {', '.join(author['name'] for author in self.authors)}\n"
        #except exception:
        s += f"Authors : {self.authors}\n"
        #try:
           # s += f"Categories : {', '.join(cat['term'] for cat in self.categories)}\n"
       # except exception:
        s += f"Categories : {self.categories}\n"
        s += f"Summary : {self.summary[:500]}...\n"  # extrait du résumé
        return s

