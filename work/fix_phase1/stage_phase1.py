"""Phase 1 (bibliographic corrections). Writes ONLY to work/fix_phase1/staged/. Evidence: work/fix_phase1/evidence.json + audit raw records."""
import re, sys
D = "/Users/saifraza/Downloads/explainable-machine-unlearning/work/fix_phase1/staged"
NEW = {
"shokri2016membership": """@inproceedings{shokri2016membership,
  author = {Reza Shokri and Marco Stronati and Congzheng Song and Vitaly Shmatikov},
  title = {{Membership Inference Attacks against Machine Learning Models}},
  booktitle = {2017 IEEE Symposium on Security and Privacy (SP)},
  pages = {3--18},
  year = {2017},
  doi = {10.1109/SP.2017.41},
}""",
"li2025sauce": """@inproceedings{li2025sauce,
  author = {Jiahui Geng and Qing Li},
  title = {{SAUCE: Selective Concept Unlearning in Vision-Language Models with Sparse Autoencoders}},
  booktitle = {Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)},
  pages = {3023--3033},
  year = {2025},
  doi = {10.1109/ICCV51701.2025.00290},
}""",
"weng2025m": """@inproceedings{weng2025m,
  author = {Ju-Hsuan Weng and Jia-Wei Liao and Cheng-Fu Chou and others},
  title = {{M-ErasureBench: A Comprehensive Multimodal Evaluation Benchmark for Concept Erasure in Diffusion Models}},
  booktitle = {2026 IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)},
  pages = {527--536},
  year = {2026},
  doi = {10.1109/WACV61042.2026.00059},
}""",
"ahsan2026forget": """@inproceedings{ahsan2026forget,
  author = {Imran Ahsan and Hyunwook Yu and Jinsung Kim and Mucheol Kim},
  title = {{Forget and Explain: Transparent Verification of GNN Unlearning}},
  booktitle = {Proceedings of the Nineteenth ACM International Conference on Web Search and Data Mining (WSDM)},
  pages = {1063--1067},
  year = {2026},
  doi = {10.1145/3773966.3779386},
}""",
"to2025harry": """@inproceedings{to2025harry,
  author = {Bang Trinh Tran To and Thai Le},
  title = {{Harry Potter is Still Here! Probing Knowledge Leakage in Targeted Unlearned Large Language Models}},
  booktitle = {Findings of the Association for Computational Linguistics: EMNLP 2025},
  pages = {14427--14439},
  year = {2025},
  doi = {10.18653/v1/2025.findings-emnlp.778},
}""",
"huo2025mmunlearner": """@inproceedings{huo2025mmunlearner,
  author = {Jiahao Huo and Yibo Yan and Xu Zheng and others},
  title = {{MMUnlearner: Reformulating Multimodal Machine Unlearning in the Era of Multimodal Large Language Models}},
  booktitle = {Findings of the Association for Computational Linguistics: ACL 2025},
  pages = {7190--7206},
  year = {2025},
  doi = {10.18653/v1/2025.findings-acl.375},
}""",
"patil2025unlearning": """@article{patil2025unlearning,
  author = {Vaidehi Patil and Yi-Lin Sung and Peter Hase and Jie Peng and Tianlong Chen and Mohit Bansal},
  title = {{Unlearning Sensitive Information in Multimodal LLMs: Benchmark and Attack-Defense Evaluation}},
  journal = {Transactions on Machine Learning Research},
  year = {2024},
  url = {https://openreview.net/forum?id=YcnjgKbZQS},
}""",
}
EDITS = [  # (file, old, new)
 ("references_collected.bib", "author = {Mingyue Cui and Linghui Shen and Xiaomin Yang}", "author = {Mingyue Cui and Linghui Shen and Xingyi Yang}"),
 ("references_collected.bib", "author = {Matteo Boglioni and Thibault Rousset and Somasekhar Reddy and others}", "author = {Matteo Boglioni and Thibault Rousset and Siva Reddy and others}"),
 ("references.bib", "  pages     = {21857--21869},", "  pages     = {21868--21880},"),
 ("references.bib", """  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume    = {36},
  year      = {2023}
}""", """  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume    = {36},
  pages     = {1957--1987},
  year      = {2023},
  doi       = {10.52202/075280-0095}
}"""),
 ("references_collected.bib", """  booktitle = {International Symposium on Networks, Computers and Communications (ISNCC)},
  year = {2025},""", """  booktitle = {International Symposium on Networks, Computers and Communications (ISNCC)},
  pages = {1--6},
  year = {2025},"""),
 ("references_collected.bib", """  journal = {IEEE Access},
  year = {2026},
  doi = {10.1109/access.2026.3688958},""", """  journal = {IEEE Access},
  volume = {14},
  pages = {66955--66970},
  year = {2026},
  doi = {10.1109/access.2026.3688958},"""),
 ("references.bib", """  booktitle = {Advances in Neural Information Processing Systems},
  volume    = {30},
  year      = {2017}
}""", """  booktitle = {Advances in Neural Information Processing Systems},
  volume    = {30},
  year      = {2017},
  url       = {https://proceedings.neurips.cc/paper_files/paper/2017/file/8a20a8621978632d76c43dfd28b67767-Paper.pdf}
}"""),
 ("paper.tex", "UnLOK-VQA (outside-knowledge VQA) & 2025 &", "UnLOK-VQA (outside-knowledge VQA) & 2024 &"),
]
for fn in ("references.bib", "references_collected.bib"):
    s = open(f"{D}/{fn}").read()
    for k, new in NEW.items():
        m = re.search(r"@\w+\{" + re.escape(k) + r",.*?\n\}", s, re.S)
        if m: s = s[:m.start()] + new + s[m.end():]
    open(f"{D}/{fn}", "w").write(s)
for fn, old, new in EDITS:
    s = open(f"{D}/{fn}").read()
    if s.count(old) != 1: sys.exit(f"NOT UNIQUE in {fn}: {old[:60]!r}")
    open(f"{D}/{fn}", "w").write(s.replace(old, new))
print("staged")
