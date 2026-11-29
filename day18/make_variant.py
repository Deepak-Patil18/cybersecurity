#!/usr/bin/env python3
"""Creates sample_v2.bin from sample.bin by changing the training C2 IP.
Usage: python3 make_variant.py"""

data = open("sample.bin", "rb").read().replace(b"198.51.100.77", b"198.51.100.88")
open("sample_v2.bin", "wb").write(data)
print("Created sample_v2.bin (same training sample, different C2 IP)")
