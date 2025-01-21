class Article:
    def __init__(self, id,
                 title="",
                 pub_date='2000-01-01 00:00:00',
                 update_date='2000-01-01 00:00:00',
                 authors="",
                 primary_cat="",
                 secondary_cat="",
                 summary=""):
        self.id = id
        self.title = title
        self.pub_date = pub_date
        self.update_date = update_date
        self.authors = authors
        self.primary_cat = primary_cat
        self.secondary_cat = secondary_cat
        self.summary = summary

    def __str__(self):
        '''Affiche les différentes infos d'un article'''
        s = f"Id : {self.id}\n"
        s += f"Title : {self.title}\n"
        s += f"Publication Date : {self.pub_date}\n"
        s += f"Update Date : {self.update_date}\n"
        try:
            s += f"Authors : {', '.join(author.name for author in self.authors)}\n"
        except:
            s += f"Authors : {self.authors}\n"
        try:
            s+= f"Primary Category : {''.join(char for char in self.primary_cat if char.isalpha() or char == '.')}\n"
        except:
            s += f"Primary Category : {self.primary_cat}\n"
        try:
            s += f"Secondary Categories : {', '.join(cat['term'] for cat in self.secondary_cat)}\n"
        except:
            s += f"Secondary Categories : {self.secondary_cat}\n"
        s += f"Summary : {self.summary[:500]}...\n"  # extrait du résumé
        return s
