from time import struct_time
from tests.test_helpers import Entry
from Article import Article

"""
Le fichier conftest.py est un emplacement spécial dans pytest 
où vous pouvez définir des fixtures accessibles à tous les fichiers de test 
dans le répertoire tests/ et ses sous-répertoires.
"""

def valid_feed():
    """
    fonction qui revoie une feed avec un seul article
    """
    e= Entry('http://arxiv.org/abs/2501.13107v1',
                True,
                'http://arxiv.org/abs/2501.13107v1',
                '2025-01-22T18:59:58Z',
                struct_time((2025, 1, 22, 18, 59, 58, 2, 22, 0)),
                '2025-01-22T18:59:58Z',
                struct_time((2025, 1, 22, 18, 59, 58, 2, 22, 0)),
                'Accelerate High-Quality Diffusion Models with Inner Loop Feedback',
                {'type': 'text/plain', 'language': None, 'base': '',
                            'value': 'Accelerate High-Quality Diffusion Models with Inner Loop Feedback'},
                "We propose Inner Loop Feedback (ILF), a novel approach to accelerate\ndiffusion models' inference. ILF trains a lightweight module to predict future\nfeatures in the denoising process by leveraging the outputs from a chosen\ndiffusion backbone block at a given time step. This approach exploits two key\nintuitions; (1) the outputs of a given block at adjacent time steps are\nsimilar, and (2) performing partial computations for a step imposes a lower\nburden on the model than skipping the step entirely. Our method is highly\nflexible, since we find that the feedback module itself can simply be a block\nfrom the diffusion backbone, with all settings copied. Its influence on the\ndiffusion forward can be tempered with a learnable scaling factor from zero\ninitialization. We train this module using distillation losses; however, unlike\nsome prior work where a full diffusion backbone serves as the student, our\nmodel freezes the backbone, training only the feedback module. While many\nefforts to optimize diffusion models focus on achieving acceptable image\nquality in extremely few steps (1-4 steps), our emphasis is on matching best\ncase results (typically achieved in 20 steps) while significantly reducing\nruntime. ILF achieves this balance effectively, demonstrating strong\nperformance for both class-to-image generation with diffusion transformer (DiT)\nand text-to-image generation with DiT-based PixArt-alpha and PixArt-sigma. The\nquality of ILF's 1.7x-1.8x speedups are confirmed by FID, CLIP score, CLIP\nImage Quality Assessment, ImageReward, and qualitative comparisons.",
                {'type': 'text/plain', 'language': None, 'base': '', 'value': "We propose Inner Loop Feedback (ILF), a novel approach to accelerate\ndiffusion models' inference. ILF trains a lightweight module to predict future\nfeatures in the denoising process by leveraging the outputs from a chosen\ndiffusion backbone block at a given time step. This approach exploits two key\nintuitions; (1) the outputs of a given block at adjacent time steps are\nsimilar, and (2) performing partial computations for a step imposes a lower\nburden on the model than skipping the step entirely. Our method is highly\nflexible, since we find that the feedback module itself can simply be a block\nfrom the diffusion backbone, with all settings copied. Its influence on the\ndiffusion forward can be tempered with a learnable scaling factor from zero\ninitialization. We train this module using distillation losses; however, unlike\nsome prior work where a full diffusion backbone serves as the student, our\nmodel freezes the backbone, training only the feedback module. While many\nefforts to optimize diffusion models focus on achieving acceptable image\nquality in extremely few steps (1-4 steps), our emphasis is on matching best\ncase results (typically achieved in 20 steps) while significantly reducing\nruntime. ILF achieves this balance effectively, demonstrating strong\nperformance for both class-to-image generation with diffusion transformer (DiT)\nand text-to-image generation with DiT-based PixArt-alpha and PixArt-sigma. The\nquality of ILF's 1.7x-1.8x speedups are confirmed by FID, CLIP score, CLIP\nImage Quality Assessment, ImageReward, and qualitative comparisons."},
                [{'name': 'Matthew Gwilliam'},
                       {'name': 'Han Cai'}, {'name': 'Di Wu'},
                       {'name': 'Abhinav Shrivastava'},
                       {'name': 'Zhiyu Cheng'}],
                {'name': 'Zhiyu Cheng'},
                'Zhiyu Cheng',
                'submission currently under review; 20 pages, 17 figures, 6 tables',
                [{'href': 'http://arxiv.org/abs/2501.13107v1', 'rel': 'alternate', 'type': 'text/html'},
                     {'title': 'pdf', 'href': 'http://arxiv.org/pdf/2501.13107v1', 'rel': 'related', 'type': 'application/pdf'}],
                {'term': 'cs.CV', 'scheme': 'http://arxiv.org/schemas/atom'},
                [{'term': 'cs.CV', 'scheme': 'http://arxiv.org/schemas/atom', 'label': None}])
    return [e]

def valid_article():
    article = Article(
        Id="http://arxiv.org/abs/2501.10360v1",
        title="FaceXBench: Evaluating Multimodal LLMs on Face Understanding",
        pub_date="2025-01-17 18:59:55",
        update_date="2025-01-17 18:59:55",
        authors="['Kartik Narayan', 'Vibashan VS', 'Vishal M. Patel']",
        categories="['cs.CV']",
        summary= "TMultimodal Large Language Models (MLLMs) demonstrate impressive problem-solving abilities across a wide range of tasks and domains. However, their capacity for face understanding has not been systematically studied. To address this gap, we introduce FaceXBench, a comprehensive benchmark designed to evaluate MLLMs on complex face understanding tasks. FaceXBench includes 5,000 multimodal multiple-choice questions derived from 25 public datasets and a newly created dataset, FaceXAPI. These question...."

    )
    return article

#print(valid_article())

