import click
from flask.cli import with_appcontext
from app.db import phases, topics

CURRICULUM = [
    {
        "title": "Math sharpening — not relearning, just reconnecting",
        "subtitle": "You know this. You just need it active in your brain again.",
        "badge_label": "Phase 1 — 2 weeks",
        "badge_color": "#1a1a1a",
        "badge_text_color": "#a3e635",
        "tip": "Don't do exercises. Don't take notes. Just watch to reactivate. Speed is fine. The goal is for none of this to surprise you when it shows up in a DL context.",
        "topics": [
            {
                "title": "3Blue1Brown — Essence of Linear Algebra",
                "description": "15 videos, ~4 hrs. Vectors, matrices, dot products, eigenvectors — visually. Watch at 1.5x speed, it'll feel familiar.",
                "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab",
                "url_label": "Watch on YouTube"
            },
            {
                "title": "3Blue1Brown — Essence of Calculus",
                "description": "12 videos, ~3 hrs. Derivatives, chain rule, partial derivatives. The chain rule video is the most important one for DL.",
                "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr",
                "url_label": "Watch on YouTube"
            },
            {
                "title": "StatQuest — Statistics & Probability fundamentals",
                "description": "Pick: probability basics, Bayes theorem, distributions, MLE. Just the ones marked \"Fundamentals\". ~3 hrs total.",
                "url": "https://www.youtube.com/@statquest/playlists",
                "url_label": "Watch on YouTube"
            }
        ]
    },
    {
        "title": "ML intuition — understand the learning algorithm",
        "subtitle": "Before neural networks, understand what \"learning\" actually means.",
        "badge_label": "Phase 2 — 2 weeks",
        "badge_color": "#1a1a1a",
        "badge_text_color": "#60a5fa",
        "tip": "By end of phase 2 you should be able to explain gradient descent in plain words and know what a loss function is and why it exists. If you can't, rewatch before moving on.",
        "topics": [
            {
                "title": "3Blue1Brown — Neural Networks series",
                "description": "4 videos, ~3 hrs. What a neuron is, gradient descent, backprop visually. Watch this before any code.",
                "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi",
                "url_label": "Watch on YouTube"
            },
            {
                "title": "StatQuest — Machine Learning playlist",
                "description": "Linear regression, logistic regression, gradient descent. Watch these 5–6 videos. Josh makes it embarrassingly clear.",
                "url": "https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF",
                "url_label": "Watch on YouTube"
            }
        ]
    },
    {
        "title": "Deep learning from scratch — this is the real work",
        "subtitle": "Code along every single video. No watching without a notebook open.",
        "badge_label": "Phase 3 — 4 weeks",
        "badge_color": "#1a1a1a",
        "badge_text_color": "#c084fc",
        "tip": "After phase 3 you should be able to implement a working neural network — including backprop — without looking anything up. If you can't, you moved too fast. Redo the Karpathy videos you were hazy on.",
        "topics": [
            {
                "title": "Karpathy — Neural Networks: Zero to Hero",
                "description": "8 videos, ~15 hrs. Builds from one neuron → MLP → RNN → GPT in raw Python. The single best DL resource ever made. Give this 2.5 weeks, coding every line yourself.",
                "url": "https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ",
                "url_label": "Watch on YouTube"
            },
            {
                "title": "Karpathy — CS231n Stanford (2016)",
                "description": "Full university course. CNNs, training tricks, regularisation, optimisers. Watch lectures 1–9. Fills the gaps Zero to Hero leaves. Give this 1.5 weeks.",
                "url": "https://www.youtube.com/playlist?list=PL3FW7Lu3i5JvHM8ljYj-zLfQRF3EO8sYv",
                "url_label": "Watch on YouTube"
            }
        ]
    },
    {
        "title": "Real training + modern architectures",
        "subtitle": "Switch from understanding to building. PyTorch, real data, things that break.",
        "badge_label": "Phase 4 — 3 weeks",
        "badge_color": "#1a1a1a",
        "badge_text_color": "#fb923c",
        "tip": "Build one real project here. Doesn't need to be impressive — train a classifier on a real dataset, debug it when it fails, get it working. The project matters more than any video.",
        "topics": [
            {
                "title": "fast.ai — Practical Deep Learning for Coders (Part 1)",
                "description": "Jeremy Howard. Real datasets, PyTorch, fine-tuning, deployment basics. Top-down — you train first, understand later. Complements Karpathy's bottom-up perfectly.",
                "url": "https://www.youtube.com/playlist?list=PLfYUBJiXbdtSvpQjSnJJ_PmDQB_VyT5iU",
                "url_label": "Watch on YouTube"
            },
            {
                "title": "Umar Jamil — paper → code walkthroughs",
                "description": "Implements attention, transformers, BERT, LLaMA from scratch in PyTorch. Pick 2–3 videos that interest you most. This is where paper-reading fluency starts.",
                "url": "https://www.youtube.com/@umarjamilai/videos",
                "url_label": "Watch on YouTube"
            }
        ]
    },
    {
        "title": "Pick a domain and go deep",
        "subtitle": "You are now ready. Choose one and commit for 2–3 months.",
        "badge_label": "Phase 5 — ongoing",
        "badge_color": "#1a1a1a",
        "badge_text_color": "#f472b6",
        "tip": "At this point stop following playlists. Read papers directly. Reproduce one result from a paper per week. That's the actual path to mastery from here.",
        "topics": [
            {
                "title": "LLMs / language — Yannic Kilcher + Sebastian Raschka",
                "description": "Paper walkthroughs on GPT, LLaMA, RLHF, alignment. Read \"Build a Large Language Model from Scratch\" alongside.",
                "url": "https://www.youtube.com/@YannicKilcher/videos",
                "url_label": "Watch on YouTube"
            },
            {
                "title": "Computer vision — CS231n full + papers",
                "description": "Finish all CS231n lectures, then read ViT, CLIP, SAM papers with Yannic's walkthroughs.",
                "url": "https://www.youtube.com/playlist?list=PL3FW7Lu3i5JvHM8ljYj-zLfQRF3EO8sYv",
                "url_label": "Watch on YouTube"
            },
            {
                "title": "Generative models — Umar Jamil diffusion + GANs",
                "description": "Stable diffusion, DDPM, VAEs from scratch in code. Then read the original papers yourself.",
                "url": "https://www.youtube.com/@umarjamilai/videos",
                "url_label": "Watch on YouTube"
            }
        ]
    }
]

@click.command('seed')
@with_appcontext
def seed_command():
    if phases().count_documents({}) > 0:
        print("Already seeded, skipping.")
        return

    for phase_idx, phase_data in enumerate(CURRICULUM):
        phase_doc = {
            "title": phase_data["title"],
            "subtitle": phase_data["subtitle"],
            "badge_label": phase_data["badge_label"],
            "badge_color": phase_data["badge_color"],
            "badge_text_color": phase_data["badge_text_color"],
            "tip": phase_data["tip"],
            "order_index": phase_idx
        }
        phase_result = phases().insert_one(phase_doc)
        phase_id = phase_result.inserted_id

        for topic_idx, topic_data in enumerate(phase_data["topics"]):
            topics().insert_one({
                "phase_id": phase_id,
                "title": topic_data["title"],
                "description": topic_data["description"],
                "url": topic_data["url"],
                "url_label": topic_data["url_label"],
                "order_index": topic_idx
            })

    print(f"Seeded {len(CURRICULUM)} phases successfully.")
