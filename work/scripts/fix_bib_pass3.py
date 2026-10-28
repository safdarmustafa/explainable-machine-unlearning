"""15 Oct 2026 (session 4): bibliography corrections found in the 3rd citation pass.
Every value below was checked against Crossref, PMLR, arXiv (authors, journal-ref, comments) or OpenAlex."""
import re
P = "/Users/saifraza/Downloads/explainable-machine-unlearning/overleaf_outline"
NIPS = "Advances in Neural Information Processing Systems"
ICML = "International Conference on Machine Learning (ICML)"
ICLR = "International Conference on Learning Representations (ICLR)"
CVPR = "Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)"
AAAI = "Proceedings of the AAAI Conference on Artificial Intelligence"
# key: (entry type, {field: value}); fields set here replace journal/booktitle/year/volume/number/pages
FIX = {
 # NeurIPS proceedings (Crossref 10.52202 records / OpenAlex)
 "zarei2025localizing": ("inproceedings", dict(booktitle=NIPS, volume="38", pages="16354--16382", year="2025")),
 "hsu2025unseen": ("inproceedings", dict(booktitle=NIPS, volume="38", pages="30277--30319", year="2025")),
 "ko2025probing": ("inproceedings", dict(booktitle=NIPS, volume="38", pages="26074--26102", year="2025")),
 "wang2024data": ("inproceedings", dict(booktitle=NIPS, volume="37", pages="4235--4266", year="2024")),
 "jin2024rwku": ("inproceedings", dict(booktitle=NIPS, volume="37", pages="98213--98263", year="2024")),
 "zhang2024unlearncanvas": ("inproceedings", dict(booktitle=NIPS, volume="37", pages="96387--96423", year="2024")),
 "yao2024large": ("inproceedings", dict(booktitle=NIPS, volume="37", pages="105425--105475", year="2024")),
 "jia2023model": ("inproceedings", dict(booktitle=NIPS, volume="36", pages="51584--51605", year="2023")),
 "belrose2023leace": ("inproceedings", dict(booktitle=NIPS, volume="36", pages="66044--66063", year="2023")),
 "hase2023localization": ("inproceedings", dict(booktitle=NIPS, volume="36", pages="17643--17668", year="2023", doi="10.52202/075280-0774")),
 "meng2022locating": ("inproceedings", dict(booktitle=NIPS, volume="35", pages="17359--17372", year="2022", doi="10.52202/068431-1262")),
 "adebayo2018sanity": ("inproceedings", dict(booktitle=NIPS, volume="31", pages="9505--9515", year="2018")),
 "pruthi2020estimating": ("inproceedings", dict(booktitle=NIPS, volume="33", year="2020")),
 # AAAI (Crossref journal-article)
 "graves2021amnesiac": ("article", dict(journal=AAAI, volume="35", number="13", pages="11516--11524", year="2021")),
 "li2025cross": ("article", dict(journal=AAAI, volume="40", number="42", pages="35589--35597", year="2026", doi="10.1609/aaai.v40i42.40870")),
 # LNCS chapter (Crossref book title)
 "wang2026exact": ("inproceedings", dict(booktitle="Advanced Intelligent Computing Technology and Applications", series="Lecture Notes in Computer Science", pages="170--181", year="2026")),
 # PMLR page
 "koh2020concept": ("inproceedings", dict(booktitle="Proceedings of the 37th International Conference on Machine Learning", series="Proceedings of Machine Learning Research", volume="119", pages="5338--5348", year="2020")),
 # Repository names wrongly used as venue: no peer-reviewed version found
 "habbati2026gradient": ("article", dict(journal="arXiv preprint", year="2026")),
 # Venue stated by the authors in the arXiv comment field (pages not yet verifiable)
 "xiang2026tina": ("inproceedings", dict(booktitle=CVPR, year="2026")),
 "wei2025emma": ("inproceedings", dict(booktitle=CVPR, year="2026")),
 "xu2025unlearning": ("inproceedings", dict(booktitle=ICML, year="2026")),
 "cassano2025saemnesia": ("inproceedings", dict(booktitle=ICML, year="2026")),
 "murata2026guda": ("inproceedings", dict(booktitle=ICML, year="2026")),
 "yang2025erase": ("inproceedings", dict(booktitle=ICLR, year="2026")),
 "choi2024unlearning": ("inproceedings", dict(booktitle=ICLR, year="2025")),
 "fan2023salun": ("inproceedings", dict(booktitle=ICLR, year="2024")),
 "gao2026illusion": ("inproceedings", dict(booktitle="International Conference on Artificial Intelligence and Statistics (AISTATS)", year="2026")),
 "muhamed2025saes": ("inproceedings", dict(booktitle="Conference on Language Modeling (COLM)", year="2025")),
 "jang2025prompt": ("inproceedings", dict(booktitle="SoLaR Workshop at the Conference on Language Modeling (COLM)", year="2025")),
 "ko2026where": ("inproceedings", dict(booktitle="Findings of the Association for Computational Linguistics: EMNLP 2026", year="2026")),
 "lee2026measuring": ("inproceedings", dict(booktitle="Conference on Empirical Methods in Natural Language Processing (EMNLP)", year="2026")),
 "thudi2021necessity": ("inproceedings", dict(booktitle="31st USENIX Security Symposium", year="2022")),
 "li2024delta": ("inproceedings", dict(booktitle="NeurIPS Workshop on Attributing Model Behavior at Scale (ATTRIB)", year="2024")),
 "huang2024explaining": ("inproceedings", dict(booktitle="ICML Workshop on the Next Generation of AI Safety", year="2024")),
 "choi2025large": ("inproceedings", dict(booktitle="NeurIPS Creative AI Track", year="2025")),
 "rezaei2024restor": ("article", dict(journal="Transactions on Machine Learning Research", year="2025")),
}
# Author lists that had "Last and First" splits (checked against arXiv / Crossref author lists)
AUTH = {
 "fan2023salun": "Chongyu Fan and Jiancheng Liu and Yihua Zhang and others",
 "niu2025guard": "Peizhi Niu and Evelyn Ma and Boya Hou and others",
 "fan2025imu": "Xindi Fan and Jing Wu and Mingyi Zhou and others",
 "li2024delta": "Wenjie Li and Jiawei Li and Pengcheng Zeng and others",
 "farrell2024applying": "Eoin Farrell and Yeu-Tong Lau and Arthur Conmy",
 "khoriaty2025don": "Matthew Khoriaty and Andrii Shportko and Gustavo Mercier and Zach Wood-Doughty",
 "cassano2025saemnesia": "Enrico Cassano and Riccardo Renzulli and Marco Nurisso and others",
 "guo2024mechanistic": "Phillip Guo and Aaquib Syed and Abhay Sheshadri and others",
 "wang2025zkunlearner": "Nan Wang and Nan Wu and Xiangyu Hui and others",
 "balan2025towards": "Vijayabharathy Balan and G. Kumaravelan",
 "sharma2024unlearning": "Aakash Sen Sharma and Niladri Sarkar and Vikram Chundawat and others",
 "graves2021amnesiac": "Laura Graves and Vineel Nagisetty and Vijay Ganesh",
 "meng2022locating": "Kevin Meng and David Bau and Alex Andonian and Yonatan Belinkov",
 "zhang2024negative": "Ruiqi Zhang and Licong Lin and Yu Bai and Song Mei",
 "ren2025sok": "Jie Ren and Yue Xing and Yingqian Cui and others",
}
VENUE = ("journal", "booktitle", "year", "volume", "number", "pages", "series")
done = set()
for fn in ("references.bib", "references_collected.bib"):
    s = open(f"{P}/{fn}").read()
    def edit(m):
        key, body = m.group(2), m.group(3)
        if key not in FIX and key not in AUTH: return m.group(0)
        typ = m.group(1)
        lines = [l for l in body.split("\n") if l.strip()]
        if key in AUTH:
            lines = [re.sub(r"(author\s*=\s*)\{.*\}", lambda x: x.group(1) + "{" + AUTH[key] + "}", l) if re.match(r"\s*author\s*=", l) else l for l in lines]
        if key in FIX:
            typ, f = FIX[key]
            drop = set(VENUE) | set(f)
            lines = [l for l in lines if not re.match(r"\s*(" + "|".join(drop) + r")\s*=", l)]
            ti = next(i for i, l in enumerate(lines) if re.match(r"\s*title\s*=", l))
            new = [f"  {k} = {{{v}}}," for k, v in f.items()]
            lines = lines[:ti + 1] + new + lines[ti + 1:]
        lines = [l if l.rstrip().endswith(",") else l.rstrip() + "," for l in lines]
        done.add(key)
        return f"@{typ}{{{key},\n" + "\n".join(lines) + "\n}"
    s = re.sub(r"@(\w+)\{([^,\s]+),\n(.*?)\n\}", edit, s, flags=re.S)
    open(f"{P}/{fn}", "w").write(s)
missing = (set(FIX) | set(AUTH)) - done
print("edited", len(done), "missing", missing)
