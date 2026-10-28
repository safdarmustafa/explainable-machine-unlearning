"""Phase 3, R-16: venues confirmed on official records (PMLR, OpenReview, CVF, ACL Anthology/Crossref). See work/fix_phase3_venues.txt."""
import re, sys
P = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline/references_collected.bib"
s = open(P).read()
NEW = {
"sundararajan2017axiomatic": """@inproceedings{sundararajan2017axiomatic,
  author = {Mukund Sundararajan and Ankur Taly and Qiqi Yan},
  title = {{Axiomatic Attribution for Deep Networks}},
  booktitle = {Proceedings of the 34th International Conference on Machine Learning},
  series = {Proceedings of Machine Learning Research},
  volume = {70},
  pages = {3319--3328},
  year = {2017},
}""",
"park2023trak": """@inproceedings{park2023trak,
  author = {Sung Min Park and Kristian Georgiev and Andrew Ilyas and others},
  title = {{TRAK: Attributing Model Behavior at Scale}},
  booktitle = {Proceedings of the 40th International Conference on Machine Learning},
  series = {Proceedings of Machine Learning Research},
  volume = {202},
  pages = {27074--27113},
  year = {2023},
}""",
"guo2024mechanistic": """@inproceedings{guo2024mechanistic,
  author = {Phillip Huang Guo and Aaquib Syed and Abhay Sheshadri and others},
  title = {{Mechanistic Unlearning: Robust Knowledge Unlearning and Editing via Mechanistic Localization}},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning},
  series = {Proceedings of Machine Learning Research},
  volume = {267},
  pages = {20964--20992},
  year = {2025},
}""",
"cunningham2023sparse": """@inproceedings{cunningham2023sparse,
  author = {Robert Huben and Hoagy Cunningham and Logan Riggs Smith and Aidan Ewart and Lee Sharkey},
  title = {{Sparse Autoencoders Find Highly Interpretable Features in Language Models}},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year = {2024},
  url = {https://openreview.net/forum?id=F76bwRSLeK},
}""",
"torkzadehmahani2024improved": """@article{torkzadehmahani2024improved,
  author = {Reihaneh Torkzadehmahani and Reza Nasirigerdeh and Georgios Kaissis and others},
  title = {{Improved Localized Machine Unlearning Through the Lens of Memorization}},
  journal = {Transactions on Machine Learning Research},
  year = {2025},
  url = {https://openreview.net/forum?id=zXAVdHYPIB},
}""",
"rezaei2024restor": """@article{rezaei2024restor,
  author = {Keivan Rezaei and Khyathi Raghavi Chandu and Soheil Feizi and others},
  title = {{RESTOR: Knowledge Recovery in Machine Unlearning}},
  journal = {Transactions on Machine Learning Research},
  year = {2025},
  url = {https://openreview.net/forum?id=BbwlJpNXgW},
}""",
"kassem2025reviving": """@inproceedings{kassem2025reviving,
  author = {Aly M. Kassem and Zhuan Shi and Negar Rostamzadeh and others},
  title = {{Reviving Your MNEME: Predicting The Side Effects of LLM Unlearning and Fine-Tuning via Sparse Model Diffing}},
  booktitle = {Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing},
  pages = {32238--32251},
  year = {2025},
  doi = {10.18653/v1/2025.emnlp-main.1641},
}""",
"yoon2025rtofu": """@inproceedings{yoon2025rtofu,
  author = {Yoon, Sangyeon and Jeung, Wonje and No, Albert},
  title = {{R-TOFU: Unlearning in Large Reasoning Models}},
  booktitle = {Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing},
  pages = {5239--5258},
  year = {2025},
  doi = {10.18653/v1/2025.emnlp-main.265},
}""",
"xiang2026tina": """@inproceedings{xiang2026tina,
  author = {Qianlong Xiang and Miao Zhang and Haoyu Zhang and others},
  title = {{TINA: Text-Free Inversion Attack for Unlearned Text-to-Image Diffusion Models}},
  booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
  pages = {30076--30086},
  year = {2026},
}""",
"wei2025emma": """@inproceedings{wei2025emma,
  author = {Lu Wei and Yuta Nakashima and Noa Garc{\\'i}a},
  title = {{EMMA: Concept Erasure Benchmark with Comprehensive Semantic Metrics and Diverse Categories}},
  booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
  pages = {37247--37257},
  year = {2026},
}""",
}
URL = {  # replace the arXiv identifier by the official OpenReview record
 "xu2025unlearning": "https://openreview.net/forum?id=E5SVowO13b",
 "cassano2025saemnesia": "https://openreview.net/forum?id=Pa6EoOViOq",
 "murata2026guda": "https://openreview.net/forum?id=5f0gw9YpZC",
 "gao2026illusion": "https://openreview.net/forum?id=2kwnpGKxUo",
 "yang2025erase": "https://openreview.net/forum?id=z2zFk9jYpw",
 "muhamed2025saes": "https://openreview.net/forum?id=kaPAalWAp3",
 "fan2023salun": "https://openreview.net/forum?id=gn0mIhQGNM",
 "choi2024unlearning": "https://openreview.net/forum?id=PBjCTeDL6o",
}
TOAPPEAR = ["ko2026where", "lee2026measuring"]
def entry(k):
    m = re.search(r"@\w+\{" + re.escape(k) + r",.*?\n\}", s, re.S)
    if not m: sys.exit("missing " + k)
    return m
for k, new in NEW.items():
    m = entry(k); s = s[:m.start()] + new + s[m.end():]
for k, u in URL.items():
    m = entry(k); e = m.group(0)
    e2 = re.sub(r"\n  (doi|url) = \{[^}]*\},", f"\n  url = {{{u}}},", e, count=1)
    if e2 == e: sys.exit("no id line in " + k)
    s = s[:m.start()] + e2 + s[m.end():]
for k in TOAPPEAR:
    m = entry(k); e = m.group(0)
    e2 = e.replace("\n}", "\n  note = {To appear},\n}") if "note =" not in e else e
    s = s[:m.start()] + e2 + s[m.end():]
open(P, "w").write(s); print("ok")
