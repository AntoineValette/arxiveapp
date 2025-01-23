import requests
import feedparser
from datetime import datetime
from time import mktime, struct_time
from Article import Article
from fastapi import HTTPException
from time  import struct_time


def getFeed(nb: int):
    if 0<nb<200:
        '''renvoie une liste de nb dictionnaires des papiers de recherche sur
        l'IA, le computer vision et le machine learning issue de arXiv.org'''

        #Base de l'url pour la requete
        base_url = 'http://export.arxiv.org/api/query?'

        #Paramètres de recherche
            ## catégories : AI, computer vision or machine learning
        query_cat='search_query=cat:cs.AI+OR+cat:cs.CV+OR+cat:cs.LG'
            ##start et max
        query_param=f'&start=0&max_results={nb}'
            ## sort by submittedDate descending
        query_sort='&sortBy=submittedDate&sortOrder=descending'

        #construction de l'url de la requête
        url=base_url+query_cat+query_param+query_sort

        try :
            # effectuer la requete avec le package requests
            r = requests.get(url)

            #parsing avec le package feedparser
            feed = feedparser.parse(r.content)

            return feed.entries
        except Exception as e:
            print(f"Erreur lors du traitement des articles: {str(e)}")
            return None
    else :
        return getFeed(1) #valeur par défaut


def feedToArticles(feed):
    '''renvoie une liste d'articles contenue dans la feed'''
    articles =[]
    try:
        for entry in feed :
            #transformation des dates
            #publishedDate = datetime.fromtimestamp(mktime(entry.published_parsed))
            #updateDate = datetime.fromtimestamp(mktime(entry.updated_parsed))

            a = Article((entry.id),
                        (entry.title),
                        "",#(publishedDate),
                        "",#(updateDate),
                        (entry.authors),
                        (entry.arxiv_primary_category['term']),
                        (entry.tags),
                        (entry.summary))

            articles.append(a)

        return articles
    except Exception as e:
        print(e)
        raise HTTPException(status_code=404, detail=f"la feed n'est pas convertible en liste d'articles. Erreur : {e}")


def printFeed(feed):
    '''print les différentes infos de chaque document de la feed en argument'''
    try:
        articles=feedToArticles(feed)
        [print(article) for article in articles]
    except Exception as e:
        print(e)
        raise HTTPException(status_code=404, detail=f"la feed n'est pas au bon format. Erreur : {e}")


feed=[{'id': 'http://arxiv.org/abs/2501.13107v1',
       'guidislink': True,
       'link': 'http://arxiv.org/abs/2501.13107v1',
       'updated': '2025-01-22T18:59:58Z',
       'updated_parsed': struct_time((2025, 1, 22, 18, 59, 58, 2, 22, 0)),
       'published': '2025-01-22T18:59:58Z',
       'published_parsed': struct_time((2025, 1, 22, 18, 59, 58, 2, 22, 0)),
       'title': 'Accelerate High-Quality Diffusion Models with Inner Loop Feedback',
       'title_detail': {'type': 'text/plain', 'language': None, 'base': '',
                        'value': 'Accelerate High-Quality Diffusion Models with Inner Loop Feedback'},
       'summary': "We propose Inner Loop Feedback (ILF), a novel approach to accelerate\ndiffusion models' inference. ILF trains a lightweight module to predict future\nfeatures in the denoising process by leveraging the outputs from a chosen\ndiffusion backbone block at a given time step. This approach exploits two key\nintuitions; (1) the outputs of a given block at adjacent time steps are\nsimilar, and (2) performing partial computations for a step imposes a lower\nburden on the model than skipping the step entirely. Our method is highly\nflexible, since we find that the feedback module itself can simply be a block\nfrom the diffusion backbone, with all settings copied. Its influence on the\ndiffusion forward can be tempered with a learnable scaling factor from zero\ninitialization. We train this module using distillation losses; however, unlike\nsome prior work where a full diffusion backbone serves as the student, our\nmodel freezes the backbone, training only the feedback module. While many\nefforts to optimize diffusion models focus on achieving acceptable image\nquality in extremely few steps (1-4 steps), our emphasis is on matching best\ncase results (typically achieved in 20 steps) while significantly reducing\nruntime. ILF achieves this balance effectively, demonstrating strong\nperformance for both class-to-image generation with diffusion transformer (DiT)\nand text-to-image generation with DiT-based PixArt-alpha and PixArt-sigma. The\nquality of ILF's 1.7x-1.8x speedups are confirmed by FID, CLIP score, CLIP\nImage Quality Assessment, ImageReward, and qualitative comparisons.",
       'summary_detail': {'type': 'text/plain', 'language': None, 'base': '', 'value': "We propose Inner Loop Feedback (ILF), a novel approach to accelerate\ndiffusion models' inference. ILF trains a lightweight module to predict future\nfeatures in the denoising process by leveraging the outputs from a chosen\ndiffusion backbone block at a given time step. This approach exploits two key\nintuitions; (1) the outputs of a given block at adjacent time steps are\nsimilar, and (2) performing partial computations for a step imposes a lower\nburden on the model than skipping the step entirely. Our method is highly\nflexible, since we find that the feedback module itself can simply be a block\nfrom the diffusion backbone, with all settings copied. Its influence on the\ndiffusion forward can be tempered with a learnable scaling factor from zero\ninitialization. We train this module using distillation losses; however, unlike\nsome prior work where a full diffusion backbone serves as the student, our\nmodel freezes the backbone, training only the feedback module. While many\nefforts to optimize diffusion models focus on achieving acceptable image\nquality in extremely few steps (1-4 steps), our emphasis is on matching best\ncase results (typically achieved in 20 steps) while significantly reducing\nruntime. ILF achieves this balance effectively, demonstrating strong\nperformance for both class-to-image generation with diffusion transformer (DiT)\nand text-to-image generation with DiT-based PixArt-alpha and PixArt-sigma. The\nquality of ILF's 1.7x-1.8x speedups are confirmed by FID, CLIP score, CLIP\nImage Quality Assessment, ImageReward, and qualitative comparisons."},
       'authors': [{'name': 'Matthew Gwilliam'},
                   {'name': 'Han Cai'}, {'name': 'Di Wu'},
                   {'name': 'Abhinav Shrivastava'},
                   {'name': 'Zhiyu Cheng'}],
       'author_detail': {'name': 'Zhiyu Cheng'},
       'author': 'Zhiyu Cheng',
       'arxiv_comment': 'submission currently under review; 20 pages, 17 figures, 6 tables',
       'links': [{'href': 'http://arxiv.org/abs/2501.13107v1', 'rel': 'alternate', 'type': 'text/html'},
                 {'title': 'pdf', 'href': 'http://arxiv.org/pdf/2501.13107v1', 'rel': 'related', 'type': 'application/pdf'}],
       'arxiv_primary_category': {'term': 'cs.CV', 'scheme': 'http://arxiv.org/schemas/atom'},
       'tags': [{'term': 'cs.CV', 'scheme': 'http://arxiv.org/schemas/atom', 'label': None}]}]

print(feed[0].keys())
#feedToArticles(feed)
