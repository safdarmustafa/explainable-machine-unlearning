# id -> (paper section, lifecycle role / sub-topic)
SEL = {}
def put(sec, role, ids):
    for i in ids: SEL[i] = (sec, role)

S4 = "4. XAI for MU (core)"
put(S4, "Localize", [193, 9, 68, 167, 179, 182, 153, 173, 63, 979, 3, 1853, 1572, 155, 196, 26])
put(S4, "Guide: attribution/saliency", [7, 31, 49, 22, 8, 0, 6, 32, 28, 21, 37, 45])
put(S4, "Guide: influence/data attribution", [11, 101, 99, 92, 90, 149])
put(S4, "Guide: SAE/concept", [228, 226, 231, 229, 230, 233, 264, 234, 235, 183, 60, 42, 222, 227, 225, 224, 297, 1570])
put(S4, "Mechanistic / integrated", [152, 1556, 25, 262, 285, 361, 1555, 1548, 1612, 1818])
put(S4, "Monitor", [65, 1707, 1752])
put(S4, "Diagnose: representation", [314, 239, 1719, 1715, 1803, 289, 1552, 154, 317, 492, 214, 374, 308])
put(S4, "Verify / audit", [2, 5, 55, 382, 403, 347, 165, 1720, 265, 444, 1516, 50, 375, 376, 389])
put(S4, "Stress-test: residual/recovery", [327, 322, 1713, 313, 362, 159, 1738, 309, 332, 628, 373, 329, 325, 1828, 336, 1716, 1563, 357, 1619, 505])
put(S4, "MU -> XAI (unlearning as explanation)", [40, 27, 1603, 35, 30])

S5 = "5. Benchmarks & datasets"
put(S5, "LLM benchmarks", [969, 880, 878, 319, 355, 543])
put(S5, "Generative/diffusion benchmarks", [1095, 189, 871, 208, 1680])
put(S5, "Multimodal benchmarks", [323, 1566, 16])

S3 = "3. Fundamentals"
put(S3, "MU foundations", [609, 1440, 673, 613, 410, 678, 685, 644, 693, 89, 1360])
put(S3, "XAI foundations", [1852, 1495, 1496, 1497, 1498, 1499, 1500, 1501, 1502, 1503, 1504, 1505, 1506, 1507, 1508, 1509, 1510, 1511, 1512, 1513, 1514, 1854, 937])

SM = "6. Models & settings (challenges)"
put(SM, "LLM", [1468, 935, 936, 942, 996, 1018, 91])
put(SM, "Diffusion/generative", [1491, 1492, 1493, 1084, 1052, 1053])
put(SM, "Graph", [676, 1494])
put(SM, "Federated", [1163, 672, 1165])
put(SM, "Recommender", [680])
put(SM, "Multimodal", [979, 1791])

SP = "6. Privacy, security, governance"
put(SP, "Privacy / MIA", [1856, 1857, 674, 697])
put(SP, "Privacy of explanations", [1420, 1846, 1849])
put(SP, "Attacks on unlearning", [689, 699])
put(SP, "Governance / law", [702, 694, 112])

SS = "Intro: related surveys"
put(SS, "MU surveys", [501, 675, 681, 692, 747, 967, 776, 677, 384, 483])
