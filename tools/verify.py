#!/usr/bin/env python3
"""Đối chiếu gói Bài 1–40, xem thử ở máy cá nhân và kiểm tra sau khi xuất bản. Python 3.8+."""
import argparse
import hashlib
import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
LESSONS = [
    {
        'ma': 'bai-01',
        'html': 'bai-01/bai-01.html',
        'json': 'bai-01/bai-01-data.json',
        'hinh': 'assets/bai-01.svg',
        'video': 'bai-01/video/bai_01_cinema_pro_web.mp4',
        'duration': '03:23',
        'cues': [0, 27, 57, 85, 97, 111, 126, 144, 159, 185],
        'solutions': {'a': 97, 'b': 126, 'c': 159},
        'hashes': {
            '5377baa918290a166fd8f583f3ebf8c3a8feb35f24f478bf84c4c40f38b973f7': 'bản tối ưu cho web',
            '6aa8cb1691f153a14f6b344f72241e33079ecb824fab1c1fcaeac29a7b82d52b': 'bản gốc của giáo viên',
        },
    },
    {
        'ma': 'bai-02',
        'html': 'bai-02/bai-02.html',
        'json': 'bai-02/bai-02-data.json',
        'hinh': 'assets/bai-02.svg',
        'video': 'bai-02/video/bai_2_hinh_hoc_9_dark_mct.mp4',
        'duration': '06:23',
        'cues': [0, 53, 85, 127, 146, 197, 216, 268, 287, 354],
        'solutions': {'a': 146, 'b': 216, 'c': 287},
        'hashes': {
            'fb5218e9937ab0c8d5a38503745a3a4a5e07dec5280e95071dc3f611e21ea3b0': 'bản MP4 Bài 2 (720p dark MCT)',
        },
    },
    {
        'ma': 'bai-03',
        'html': 'bai-03/bai-03.html',
        'json': 'bai-03/bai-03-data.json',
        'hinh': 'assets/bai-03.svg',
        'video': 'bai-03/video/bai_3_ts10_hcm_2025_cinematic_16x9.mp4',
        'duration': '09:06',
        'cues': [0, 56, 102, 156, 194, 239, 283, 341, 378, 404, 459, 500],
        'solutions': {'a': 194, 'b': 283, 'c': 404},
        'hashes': {
            '6648db0c60030b10a267a32334fdac4cd7f6488b4043785c7eec3e7a64f55ab7': 'bản MP4 Bài 3 (720p cinematic 16:9)',
        },
    },
    {
        'ma': 'bai-04',
        'html': 'bai-04/bai-04.html',
        'json': 'bai-04/bai-04-data.json',
        'hinh': 'assets/bai-04.svg',
        'video': 'bai-04/video/bai_4_ts10_hcm_2026_cinematic_16x9.mp4',
        'duration': '06:31',
        'cues': [0, 54, 101, 142, 159, 188, 208, 248, 266, 287, 357],
        'solutions': {'a': 159, 'b': 208, 'c': 266},
        'hashes': {
            '9fcf351139dcbd8069db1bf34fbec70f7e756fe51ed2e5fe45250cff034b566f': 'bản MP4 Bài 4 (720p cinematic 16:9)',
        },
    },
    {
        'ma': 'bai-05',
        'html': 'bai-05/bai-05.html',
        'json': 'bai-05/bai-05-data.json',
        'hinh': 'assets/bai-05.svg',
        'video': 'bai-05/video/bai_5_hinh_hoc_cinematic_16x9.mp4',
        'duration': '08:46',
        'cues': [0, 74, 137, 209, 229, 280, 312, 369, 410, 478],
        'solutions': {'a': 229, 'b': 312, 'c': 410},
        'hashes': {
            '75fd5fc14ee4e4903e5c165d8e968bd0c1e3c254d2177d4c9f55d511f10edb9e': 'bản MP4 Bài 5 tối ưu web (faststart, 720p cinematic 16:9)',
        },
    },
    {
        'ma': 'bai-06',
        'html': 'bai-06/bai-06.html',
        'json': 'bai-06/bai-06-data.json',
        'hinh': 'assets/bai-06.svg',
        'video': 'bai-06/video/bai_6_hinh_hoc_cinematic_16x9_web.mp4',
        'duration': '09:22',
        'cues': [0, 77, 148, 218, 240, 292, 321, 381, 413, 504],
        'solutions': {'a': 240, 'b': 321, 'c': 413},
        'hashes': {
            'ee1d5fe71dc3d542da665ec42ffba328144db5c716fdde6aff9b6a95d19d449d': 'bản MP4 Bài 6 tối ưu web (faststart, 720p cinematic 16:9)',
        },
    },
    {
        'ma': 'bai-07',
        'html': 'bai-07/bai-07.html',
        'json': 'bai-07/bai-07-data.json',
        'hinh': 'assets/bai-07.svg',
        'video': 'bai-07/video/bai_7_hinh_hoc_cinematic_16x9_web.mp4',
        'duration': '05:55',
        'cues': [0, 45, 80, 122, 163, 200, 232, 257, 314],
        'solutions': {'a': 122, 'b': 200, 'c': 232},
        'hashes': {
            'a989bb5477ed0277a6ef2815dee16400c07cef510323f6bfff00d1677b9f6c92': 'bản MP4 Bài 7 tối ưu web (faststart, 720p cinematic 16:9)',
        },
    },
    {
        'ma': 'bai-08',
        'html': 'bai-08/bai-08.html',
        'json': 'bai-08/bai-08-data.json',
        'hinh': 'assets/bai-08.svg',
        'video': 'bai-08/video/bai_8_hinh_hoc_cinematic_16x9.mp4',
        'duration': '07:11',
        'cues': [0, 51, 72, 125, 166, 201, 222, 248, 267, 292, 329, 352, 385],
        'solutions': {'a': 166, 'b': 248, 'c': 329},
        'hashes': {
            '9af2cbe7ab027c0dce0e662efef4810b1b1fafb6a7962f013a97464fdc189d3f': 'bản MP4 Bài 8 (faststart, 720p cinematic 16:9)',
        },
    },
    {
        'ma': 'bai-09',
        'html': 'bai-09/bai-09.html',
        'json': 'bai-09/bai-09-data.json',
        'hinh': 'assets/bai-09.svg',
        'video': 'bai-09/video/bai_9_hinh_hoc_cinematic_16x9_web.mp4',
        'duration': '06:13',
        'cues': [0, 52, 86, 127, 143, 167, 193, 216, 249, 269, 327],
        'solutions': {'a': 143, 'b': 193, 'c': 269},
        'hashes': {
            '5a0142a615fa9a1908839e8b3d2a923789c784d22c1f284eff90de90d8ea1c8a': 'bản MP4 Bài 9 tối ưu web (faststart, 720p cinematic 16:9)',
        },
    },
    {
        'ma': 'bai-10',
        'html': 'bai-10/bai-10.html',
        'json': 'bai-10/bai-10-data.json',
        'hinh': 'assets/bai-10.svg',
        'video': 'bai-10/video/bai_10_hinh_hoc_cinematic_16x9.mp4',
        'duration': '08:14',
        'cues': [0, 57, 80, 165, 209, 249, 299, 325, 350, 392, 439],
        'solutions': {'a': 209, 'b': 299, 'c': 392},
        'hashes': {
            '098f99a70bef1655a1e711ba05bf413f4a9f6db770a4c9a74c909d530b033461': 'bản MP4 Bài 10 (faststart, 720p cinematic 16:9)',
        },
    },
    {
        'ma': 'bai-11',
        'html': 'bai-11/bai-11.html',
        'json': 'bai-11/bai-11-data.json',
        'hinh': 'assets/bai-11.svg',
        'video': 'bai-11/video/bai_11_hinh_hoc_cinematic_16x9_web.mp4',
        'duration': '06:44',
        'cues': [0, 55, 95, 143, 162, 189, 207, 265, 274, 309, 362],
        'solutions': {'a': 162, 'b': 207, 'c': 274},
        'hashes': {
            '8af477ca933eab7bf0fd95fd8e5c5743ce0e6b5682dc275e6c8ed5a2f4aedce8': 'bản MP4 Bài 11 tối ưu web (faststart, 720p cinematic 16:9)',
        },
    },
    {
        'ma': 'bai-12',
        'html': 'bai-12/bai-12.html',
        'json': 'bai-12/bai-12-data.json',
        'hinh': 'assets/bai-12.svg',
        'video': 'bai-12/video/bai_12_hinh_hoc_manim_dark.mp4',
        'duration': '04:18',
        'cues': [0, 22, 37, 72, 88, 107, 125, 145, 164, 182, 207, 236],
        'solutions': {'a': 88, 'b': 125, 'c': 182},
        'hashes': {
            '2d06719281e5d8c7c1b00f0bcb1e3b03e85e4665c219371f815075648ce64900': 'bản MP4 Bài 12 (faststart, 720p manim dark)',
        },
    },
    {
        'ma': 'bai-13',
        'html': 'bai-13/bai-13.html',
        'json': 'bai-13/bai-13-data.json',
        'hinh': 'assets/bai-13.svg',
        'video': 'bai-13/video/bai_13_hinh_hoc_manim.mp4',
        'duration': '07:15',
        'cues': [0, 51, 83, 126, 152, 171, 204, 232, 257, 307, 335, 357, 382, 402],
        'solutions': {'a': 152, 'b': 232, 'c': 335},
        'hashes': {
            '465b88e61e6a54bb35ae14cd28fa8102e83a943c36d4f900d80225acc6e54be8': 'bản MP4 Bài 13 (faststart, 720p manim)',
        },
    },
    {
        'ma': 'bai-14',
        'html': 'bai-14/bai-14.html',
        'json': 'bai-14/bai-14-data.json',
        'hinh': 'assets/bai-14.svg',
        'video': 'bai-14/video/bai_14_hinh_hoc.mp4',
        'duration': '10:14',
        'cues': [0, 53, 86, 140, 186, 229, 283, 342, 361, 415, 467, 510, 562],
        'solutions': {'a': 186, 'b': 342, 'c': 467},
        'hashes': {
            'd5461d4c104ca2c3b6544db99c5c66101e20844f0442d700ecbf09ebacbec100': 'bản MP4 Bài 14 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-15',
        'html': 'bai-15/bai-15.html',
        'json': 'bai-15/bai-15-data.json',
        'hinh': 'assets/bai-15.svg',
        'video': 'bai-15/video/bai15_hinh_hoc_manim.mp4',
        'duration': '06:17',
        'cues': [0, 45, 63, 103, 147, 189, 229, 262, 302, 330],
        'solutions': {'a': 147, 'b': 229, 'c': 302},
        'hashes': {
            'd0c154f5cd23c0ef39c3355837156a4874385822fd44c434bc3fd6b4cf978be6': 'bản MP4 Bài 15 (faststart, 720p manim)',
        },
    },
    {
        'ma': 'bai-16',
        'html': 'bai-16/bai-16.html',
        'json': 'bai-16/bai-16-data.json',
        'hinh': 'assets/bai-16.svg',
        'video': 'bai-16/video/bai_16_huong_dan_chi_tiet.mp4',
        'duration': '06:59',
        'cues': [0, 46, 83, 124, 147, 193, 218, 264, 307, 379],
        'solutions': {'a': 147, 'b': 218, 'c': 307},
        'hashes': {
            'ebc736421f58e6f5fb2698489b009e5f28e36454dc5429be8bf1e8b2284651a2': 'bản MP4 Bài 16 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-17',
        'html': 'bai-17/bai-17.html',
        'json': 'bai-17/bai-17-data.json',
        'hinh': 'assets/bai-17.svg',
        'video': 'bai-17/video/bai_17_hinh_hoc_10.mp4',
        'duration': '08:00',
        'cues': [0, 45, 87, 134, 165, 211, 256, 309, 361, 444],
        'solutions': {'a': 165, 'b': 256, 'c': 361},
        'hashes': {
            '0f5d72eceac94f0cad5d875b516a68a58da5bfb8300eedb8aef3da89cf2d89d3': 'bản MP4 Bài 17 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-18',
        'html': 'bai-18/bai-18.html',
        'json': 'bai-18/bai-18-data.json',
        'hinh': 'assets/bai-18.svg',
        'video': 'bai-18/video/bai_18_hinh_hoc_manim.mp4',
        'duration': '09:04',
        'cues': [0, 53, 95, 138, 184, 241, 297, 368, 424, 496],
        'solutions': {'a': 184, 'b': 297, 'c': 424},
        'hashes': {
            '65ebe34124b955f4daf626c0893c6d52bf838a50b5f3b49d8da6a5cddb799a73': 'bản MP4 Bài 18 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-19',
        'html': 'bai-19/bai-19.html',
        'json': 'bai-19/bai-19-data.json',
        'hinh': 'assets/bai-19.svg',
        'video': 'bai-19/video/bai_19_hinh_hoc_manim.mp4',
        'duration': '09:13',
        'cues': [0, 56, 104, 151, 194, 244, 284, 340, 404, 506],
        'solutions': {'a': 194, 'b': 284, 'c': 404},
        'hashes': {
            'b9b6f8bbe1384f206ab0fed4d514acbb578ff603996097fd3a29e47b54f7bca1': 'bản MP4 Bài 19 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-20',
        'html': 'bai-20/bai-20.html',
        'json': 'bai-20/bai-20-data.json',
        'hinh': 'assets/bai-20.svg',
        'video': 'bai-20/video/bai_20_huong_dan_giai.mp4',
        'duration': '08:48',
        'cues': [0, 52, 97, 137, 186, 238, 288, 351, 409, 487],
        'solutions': {'a': 186, 'b': 288, 'c': 409},
        'hashes': {
            'a62af0585998ee4923dba726658dbe93619143caef78a5c0be375f1bee52628e': 'bản MP4 Bài 20 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-21',
        'html': 'bai-21/bai-21.html',
        'json': 'bai-21/bai-21-data.json',
        'hinh': 'assets/bai-21.svg',
        'video': 'bai-21/video/bai_21_hinh_hoc_manim.mp4',
        'duration': '12:37',
        'cues': [0, 71, 137, 194, 262, 332, 404, 476, 561, 703],
        'solutions': {'a': 262, 'b': 404, 'c': 561},
        'hashes': {
            '3a207c0b4fe320addb77dc853c30450390bbf591db1e03607776dab473bff45f': 'bản MP4 Bài 21 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-22',
        'html': 'bai-22/bai-22.html',
        'json': 'bai-22/bai-22-data.json',
        'hinh': 'assets/bai-22.svg',
        'video': 'bai-22/video/bai_22_hinh_hoc_manim.mp4',
        'duration': '08:08',
        'cues': [0, 53, 101, 144, 187, 242, 282, 337, 385, 448],
        'solutions': {'a': 187, 'b': 282, 'c': 385},
        'hashes': {
            '165727914216bbea660500bf791aa2c8ed5eb9bfd5b0aed6ec917adb9a0ea7dc': 'bản MP4 Bài 22 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-23',
        'html': 'bai-23/bai-23.html',
        'json': 'bai-23/bai-23-data.json',
        'hinh': 'assets/bai-23.svg',
        'video': 'bai-23/video/bai_23_huong_dan_giai.mp4',
        'duration': '08:06',
        'cues': [0, 45, 86, 128, 169, 207, 261, 329, 377, 446],
        'solutions': {'a': 169, 'b': 261, 'c': 377},
        'hashes': {
            'efdd657ffb758198047f11a528fc776d145f04b4eda942f5aa202c9dc39dfaa9': 'bản MP4 Bài 23 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-24',
        'html': 'bai-24/bai-24.html',
        'json': 'bai-24/bai-24-data.json',
        'hinh': 'assets/bai-24.svg',
        'video': 'bai-24/video/bai_24_manim_full.mp4',
        'duration': '08:45',
        'cues': [0, 45, 85, 132, 171, 219, 272, 337, 394, 475],
        'solutions': {'a': 171, 'b': 272, 'c': 394},
        'hashes': {
            '1c047225b26f07fc7740d1991b1612234aa418d41f484b3e29c8c69c5d0c904f': 'bản MP4 Bài 24 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-25',
        'html': 'bai-25/bai-25.html',
        'json': 'bai-25/bai-25-data.json',
        'hinh': 'assets/bai-25.svg',
        'video': 'bai-25/video/bai_25_hinh_hoc_manim.mp4',
        'duration': '08:58',
        'cues': [0, 56, 101, 148, 196, 257, 306, 361, 415, 493],
        'solutions': {'a': 196, 'b': 306, 'c': 415},
        'hashes': {
            'f4993e056c1e40029670bda1192fd7b8bb197badd4ee761716034be658ca6e80': 'bản MP4 Bài 25 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-26',
        'html': 'bai-26/bai-26.html',
        'json': 'bai-26/bai-26-data.json',
        'hinh': 'assets/bai-26.svg',
        'video': 'bai-26/video/bai_26_manim.mp4',
        'duration': '09:15',
        'cues': [0, 59, 111, 161, 207, 262, 308, 366, 420, 508],
        'solutions': {'a': 207, 'b': 308, 'c': 420},
        'hashes': {
            '289e73c607ad670a0c64e6ae596e715699e1b94e012199bff91dc99465e9341a': 'bản MP4 Bài 26 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-27',
        'html': 'bai-27/bai-27.html',
        'json': 'bai-27/bai-27-data.json',
        'hinh': 'assets/bai-27.svg',
        'video': 'bai-27/video/bai_27_hinh_hoc.mp4',
        'duration': '07:53',
        'cues': [0, 46, 89, 132, 173, 222, 272, 337, 381, 430],
        'solutions': {'a': 173, 'b': 272, 'c': 381},
        'hashes': {
            'fd3027f1022fe46ea264e85b63801d33be3dccd89eafda5f0ae9ba118c90b4ce': 'bản MP4 Bài 27 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-28',
        'html': 'bai-28/bai-28.html',
        'json': 'bai-28/bai-28-data.json',
        'hinh': 'assets/bai-28.svg',
        'video': 'bai-28/video/bai_28_hinh_hoc_manim.mp4',
        'duration': '10:17',
        'cues': [0, 56, 106, 151, 216, 277, 336, 405, 478, 564],
        'solutions': {'a': 216, 'b': 336, 'c': 478},
        'hashes': {
            '358062e66277a918f2648b56d72a7b5dffd837f820a89dbf4344b5abbcd602c1': 'bản MP4 Bài 28 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-29',
        'html': 'bai-29/bai-29.html',
        'json': 'bai-29/bai-29-data.json',
        'hinh': 'assets/bai-29.svg',
        'video': 'bai-29/video/bai_29_huong_dan_giai.mp4',
        'duration': '09:41',
        'cues': [0, 51, 93, 137, 187, 248, 309, 380, 440, 536],
        'solutions': {'a': 187, 'b': 309, 'c': 440},
        'hashes': {
            '220035badef5e2ce68f36844c3159d4992f9ace655b324258150a805ecee5d26': 'bản MP4 Bài 29 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-30',
        'html': 'bai-30/bai-30.html',
        'json': 'bai-30/bai-30-data.json',
        'hinh': 'assets/bai-30.svg',
        'video': 'bai-30/video/bai_30_manim.mp4',
        'duration': '10:04',
        'cues': [0, 46, 89, 140, 183, 236, 286, 360, 418, 561],
        'solutions': {'a': 183, 'b': 286, 'c': 418},
        'hashes': {
            '16bbbe536eee586f714681cbd9fe2b19ed3e9652b86818199c4818b36f427f7a': 'bản MP4 Bài 30 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-31',
        'html': 'bai-31/bai-31.html',
        'json': 'bai-31/bai-31-data.json',
        'hinh': 'assets/bai-31.svg',
        'video': 'bai-31/video/bai_31_hinh_hoc_manim.mp4',
        'duration': '07:51',
        'cues': [0, 46, 93, 139, 161, 186, 215, 244, 271, 318, 358, 426],
        'solutions': {'a': 161, 'b': 215, 'c': 271},
        'hashes': {
            '70dc4f7028a1c57bca322b41b8bf89d39dacd5ecff2abb2b1721e594c9df194f': 'bản MP4 Bài 31 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-32',
        'html': 'bai-32/bai-32.html',
        'json': 'bai-32/bai-32-data.json',
        'hinh': 'assets/bai-32.svg',
        'video': 'bai-32/video/bai_32_huong_dan_giai.mp4',
        'duration': '12:59',
        'cues': [0, 72, 141, 206, 259, 324, 390, 469, 553, 713],
        'solutions': {'a': 259, 'b': 390, 'c': 553},
        'hashes': {
            '38878b8a655047f2a95e3bd635efef5ffe4149c217703e3130638a60c2eb96cb': 'bản MP4 Bài 32 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-33',
        'html': 'bai-33/bai-33.html',
        'json': 'bai-33/bai-33-data.json',
        'hinh': 'assets/bai-33.svg',
        'video': 'bai-33/video/bai_33_hinh_hoc_mct.mp4',
        'duration': '08:46',
        'cues': [0, 49, 92, 135, 173, 221, 274, 348, 399, 480],
        'solutions': {'a': 173, 'b': 274, 'c': 399},
        'hashes': {
            '733c9b80bca2926ff89f10f863b014fd5ae3fde94f7043484fef733d1915d8f7': 'bản MP4 Bài 33 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-34',
        'html': 'bai-34/bai-34.html',
        'json': 'bai-34/bai-34-data.json',
        'hinh': 'assets/bai-34.svg',
        'video': 'bai-34/video/bai_34_manim_voiceover.mp4',
        'duration': '10:11',
        'cues': [0, 50, 98, 140, 192, 260, 325, 417, 480, 570],
        'solutions': {'a': 192, 'b': 325, 'c': 480},
        'hashes': {
            '09f49b33063d1e2bb29fa564d4ae71e56e6f1717b2fb6466ea2bf6370db21879': 'bản MP4 Bài 34 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-35',
        'html': 'bai-35/bai-35.html',
        'json': 'bai-35/bai-35-data.json',
        'hinh': 'assets/bai-35.svg',
        'video': 'bai-35/video/bai_35_hinh_hoc_manim.mp4',
        'duration': '10:04',
        'cues': [0, 58, 114, 163, 203, 260, 313, 400, 451, 556],
        'solutions': {'a': 203, 'b': 313, 'c': 451},
        'hashes': {
            'd35d91f097f657e40709796b03c145baeb55fdbdc1c692f8d5b0c48b75a08082': 'bản MP4 Bài 35 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-36',
        'html': 'bai-36/bai-36.html',
        'json': 'bai-36/bai-36-data.json',
        'hinh': 'assets/bai-36.svg',
        'video': 'bai-36/video/bai_36_manim.mp4',
        'duration': '11:07',
        'cues': [0, 53, 99, 141, 185, 237, 293, 363, 424, 619],
        'solutions': {'a': 185, 'b': 293, 'c': 424},
        'hashes': {
            '04b9060100f53c7e3b010f7e5ff6cdea05efd2873fd68b7402b7006beca1a942': 'bản MP4 Bài 36 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-37',
        'html': 'bai-37/bai-37.html',
        'json': 'bai-37/bai-37-data.json',
        'hinh': 'assets/bai-37.svg',
        'video': 'bai-37/video/bai_37_manim.mp4',
        'duration': '11:11',
        'cues': [0, 50, 94, 142, 208, 281, 343, 435, 507, 608],
        'solutions': {'a': 208, 'b': 343, 'c': 507},
        'hashes': {
            '691ced49ac58ed3f0fecd8bd2f00349d1de28af8a6d891be05e03b21e63c8aee': 'bản MP4 Bài 37 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-38',
        'html': 'bai-38/bai-38.html',
        'json': 'bai-38/bai-38-data.json',
        'hinh': 'assets/bai-38.svg',
        'video': 'bai-38/video/bai_38_manim.mp4',
        'duration': '09:58',
        'cues': [0, 60, 117, 173, 230, 294, 344, 402, 455, 549],
        'solutions': {'a': 230, 'b': 344, 'c': 455},
        'hashes': {
            'da4c0babea173acd0fd47adfaf274dff6fb8d6e03240ccc292746eead4902cc1': 'bản MP4 Bài 38 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-39',
        'html': 'bai-39/bai-39.html',
        'json': 'bai-39/bai-39-data.json',
        'hinh': 'assets/bai-39.svg',
        'video': 'bai-39/video/bai_39_cinema_pro_web.mp4',
        'duration': '10:10',
        'cues': [0, 55, 105, 152, 195, 241, 304, 376, 442, 558],
        'solutions': {'a': 195, 'b': 304, 'c': 442},
        'hashes': {
            '5a5eb07274517c19053e290cd76c2d5bac532c8c079d08c30d047c3f32405c35': 'bản MP4 Bài 39 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-40',
        'html': 'bai-40/bai-40.html',
        'json': 'bai-40/bai-40-data.json',
        'hinh': 'assets/bai-40.svg',
        'video': 'bai-40/video/bai_40_manim.mp4',
        'duration': '07:51',
        'cues': [0, 44, 78, 111, 147, 189, 233, 295, 344, 429],
        'solutions': {'a': 147, 'b': 233, 'c': 344},
        'hashes': {
            'd88357e52a1ae42011540d3415d83bc852b3e4fed85ec7c7f97213bdabe0ffa4': 'bản MP4 Bài 40 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-41',
        'html': 'bai-41/bai-41.html',
        'json': 'bai-41/bai-41-data.json',
        'hinh': 'assets/bai-41.svg',
        'video': 'bai-41/video/bai_41_manim_full.mp4',
        'duration': '10:53',
        'cues': [0, 61, 119, 181, 232, 285, 350, 424, 493, 590],
        'solutions': {'a': 232, 'b': 350, 'c': 493},
        'hashes': {
            '9444f63a0a3672a9b09ffaf7d4f0c142599376ea3b2407cc3606c8f92cb4c5f0': 'bản MP4 Bài 41 (faststart, 720p manim full)',
        },
    },
    {
        'ma': 'bai-42',
        'html': 'bai-42/bai-42.html',
        'json': 'bai-42/bai-42-data.json',
        'hinh': 'assets/bai-42.svg',
        'video': 'bai-42/video/bai_42_hinh_hoc_manim.mp4',
        'duration': '07:35',
        'cues': [0, 44, 86, 131, 174, 213, 252, 298, 341, 414],
        'solutions': {'a': 174, 'b': 252, 'c': 341},
        'hashes': {
            'e99bd726333e4a213d23a664acdc9432da3d2a94cbae86f9e1bb16c98c658c56': 'bản MP4 Bài 42 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-43',
        'html': 'bai-43/bai-43.html',
        'json': 'bai-43/bai-43-data.json',
        'hinh': 'assets/bai-43.svg',
        'video': 'bai-43/video/bai_43_huong_dan_giai.mp4',
        'duration': '09:46',
        'cues': [0, 55, 99, 149, 186, 247, 305, 391, 457, 538],
        'solutions': {'a': 186, 'b': 305, 'c': 457},
        'hashes': {
            'd61bf033e4b9dad013660775cd4d5f1f751e89dbcc6b81aeb4e1f3df5e744def': 'bản MP4 Bài 43 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-44',
        'html': 'bai-44/bai-44.html',
        'json': 'bai-44/bai-44-data.json',
        'hinh': 'assets/bai-44.svg',
        'video': 'bai-44/video/bai_44_huong_dan_giai.mp4',
        'duration': '07:37',
        'cues': [0, 45, 83, 120, 155, 200, 241, 297, 343, 415],
        'solutions': {'a': 155, 'b': 241, 'c': 343},
        'hashes': {
            '0913f2439d8819284bf87577edc2954f98713ce97ed6d286004edb9c61bc4474': 'bản MP4 Bài 44 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-45',
        'html': 'bai-45/bai-45.html',
        'json': 'bai-45/bai-45-data.json',
        'hinh': 'assets/bai-45.svg',
        'video': 'bai-45/video/bai_45_manim.mp4',
        'duration': '08:38',
        'cues': [0, 49, 93, 140, 164, 194, 229, 272, 346, 471],
        'solutions': {'a': 164, 'b': 229, 'c': 346},
        'hashes': {
            '8efc056898ad29730c15898dd69505610ae3b553f7dfe6a231450988687b8e3a': 'bản MP4 Bài 45 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-46',
        'html': 'bai-46/bai-46.html',
        'json': 'bai-46/bai-46-data.json',
        'hinh': 'assets/bai-46.svg',
        'video': 'bai-46/video/bai_46_huong_dan_giai.mp4',
        'duration': '09:49',
        'cues': [0, 57, 110, 162, 207, 270, 311, 393, 445, 548],
        'solutions': {'a': 207, 'b': 311, 'c': 445},
        'hashes': {
            'c92bc4ba4bf10b2508be7fac3502127c858bfc092f83aa9c925100a9c71baa69': 'bản MP4 Bài 46 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-47',
        'html': 'bai-47/bai-47.html',
        'json': 'bai-47/bai-47-data.json',
        'hinh': 'assets/bai-47.svg',
        'video': 'bai-47/video/bai_47_manim_hd.mp4',
        'duration': '07:41',
        'cues': [0, 46, 76, 112, 154, 208, 244, 301, 354, 424],
        'solutions': {'a': 154, 'b': 244, 'c': 354},
        'hashes': {
            '356d592840ffd43daea93172aa043ec151c8d34138de74c284a7dd2eea8eca30': 'bản MP4 Bài 47 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-48',
        'html': 'bai-48/bai-48.html',
        'json': 'bai-48/bai-48-data.json',
        'hinh': 'assets/bai-48.svg',
        'video': 'bai-48/video/bai_48_manim_web.mp4',
        'duration': '10:07',
        'cues': [0, 49, 100, 145, 183, 237, 305, 393, 457, 554],
        'solutions': {'a': 183, 'b': 305, 'c': 457},
        'hashes': {
            'f4d8ce68f3026d37e6ef2f358e78e2076dbbbc45cd950a5d724f7cea047a3f50': 'bản MP4 Bài 48 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-49',
        'html': 'bai-49/bai-49.html',
        'json': 'bai-49/bai-49-data.json',
        'hinh': 'assets/bai-49.svg',
        'video': 'bai-49/video/bai_49_huong_dan_giai.mp4',
        'duration': '10:33',
        'cues': [0, 67, 113, 167, 222, 286, 357, 438, 488, 585],
        'solutions': {'a': 222, 'b': 357, 'c': 488},
        'hashes': {
            '66d887b2d5bfbb5522f10f28bbe0bd5f64a479666296889f3bc566126f552624': 'bản MP4 Bài 49 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-50',
        'html': 'bai-50/bai-50.html',
        'json': 'bai-50/bai-50-data.json',
        'hinh': 'assets/bai-50.svg',
        'video': 'bai-50/video/bai_50_manim_huong_dan.mp4',
        'duration': '07:42',
        'cues': [0, 43, 85, 129, 161, 202, 250, 312, 353, 427],
        'solutions': {'a': 161, 'b': 250, 'c': 353},
        'hashes': {
            'efc35aa7a81dedb0a3627e8c602fe960e5a9331393a6732c3f70ed0c16ea0750': 'bản MP4 Bài 50 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-51',
        'html': 'bai-51/bai-51.html',
        'json': 'bai-51/bai-51-data.json',
        'hinh': 'assets/bai-51.svg',
        'video': 'bai-51/video/bai_51_hinh_hoc.mp4',
        'duration': '09:38',
        'cues': [0, 54, 103, 150, 196, 242, 294, 365, 428, 518],
        'solutions': {'a': 196, 'b': 294, 'c': 428},
        'hashes': {
            '048a71eb652cf4735e23a87e3291d0f27b49e082409a4525dc4403e5355732e6': 'bản MP4 Bài 51 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-52',
        'html': 'bai-52/bai-52.html',
        'json': 'bai-52/bai-52-data.json',
        'hinh': 'assets/bai-52.svg',
        'video': 'bai-52/video/bai_52_hinh_hoc_manim.mp4',
        'duration': '09:06',
        'cues': [0, 55, 99, 148, 194, 241, 286, 342, 402, 505],
        'solutions': {'a': 194, 'b': 286, 'c': 402},
        'hashes': {
            'd9a96811a660d9077e7cacafe0addf0d1946da7cd25625e8e5318ae1d1c2c68f': 'bản MP4 Bài 52 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-53',
        'html': 'bai-53/bai-53.html',
        'json': 'bai-53/bai-53-data.json',
        'hinh': 'assets/bai-53.svg',
        'video': 'bai-53/video/bai_53_huong_dan_giai.mp4',
        'duration': '11:02',
        'cues': [0, 66, 120, 167, 220, 286, 356, 458, 526, 616],
        'solutions': {'a': 220, 'b': 356, 'c': 526},
        'hashes': {
            '96a4e8d2dbb4273037987d1ea5a22e7c782ea5880df8b9e3dd3ad59e27c8baff': 'bản MP4 Bài 53 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-54',
        'html': 'bai-54/bai-54.html',
        'json': 'bai-54/bai-54-data.json',
        'hinh': 'assets/bai-54.svg',
        'video': 'bai-54/video/bai_54_manim.mp4',
        'duration': '06:39',
        'cues': [0, 45, 83, 120, 149, 179, 208, 251, 280, 358],
        'solutions': {'a': 149, 'b': 208, 'c': 280},
        'hashes': {
            'aea1a343be4d539546790e029bba9e6300d2a67eb72441e9f2ef884ebc9d90c6': 'bản MP4 Bài 54 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-55',
        'html': 'bai-55/bai-55.html',
        'json': 'bai-55/bai-55-data.json',
        'hinh': 'assets/bai-55.svg',
        'video': 'bai-55/video/bai_55_huong_dan_giai.mp4',
        'duration': '08:31',
        'cues': [0, 50, 80, 119, 161, 212, 260, 351, 394, 459],
        'solutions': {'a': 161, 'b': 260, 'c': 394},
        'hashes': {
            'fa8cd41fd6006d1633c8dee0076151901354b0d8cbadf9eaf81adbfcc48e49e9': 'bản MP4 Bài 55 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-56',
        'html': 'bai-56/bai-56.html',
        'json': 'bai-56/bai-56-data.json',
        'hinh': 'assets/bai-56.svg',
        'video': 'bai-56/video/bai_56_hinh_hoc_mct.mp4',
        'duration': '11:13',
        'cues': [0, 62, 112, 156, 203, 255, 325, 416, 495, 616],
        'solutions': {'a': 203, 'b': 325, 'c': 495},
        'hashes': {
            '7d5a28cddcb309e5a6b8dab206a07813cb6e02a4791c70ed5451ab0fc23eca77': 'bản MP4 Bài 56 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-57',
        'html': 'bai-57/bai-57.html',
        'json': 'bai-57/bai-57-data.json',
        'hinh': 'assets/bai-57.svg',
        'video': 'bai-57/video/bai_57_manim.mp4',
        'duration': '09:00',
        'cues': [0, 47, 85, 130, 172, 219, 262, 337, 388, 500],
        'solutions': {'a': 172, 'b': 262, 'c': 388},
        'hashes': {
            '58b40fbbc17ebe8d8badad8122ced78662d8f3d21097463003f7f4596f362001': 'bản MP4 Bài 57 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-58',
        'html': 'bai-58/bai-58.html',
        'json': 'bai-58/bai-58-data.json',
        'hinh': 'assets/bai-58.svg',
        'video': 'bai-58/video/bai_58_hinh_hoc_manim.mp4',
        'duration': '09:10',
        'cues': [0, 53, 97, 148, 193, 252, 299, 390, 436, 507],
        'solutions': {'a': 193, 'b': 299, 'c': 436},
        'hashes': {
            '32e24ab9bddfe40eaa7e2e7d57c5043baf3c5e9edfeb00ccc178dd58ba5a9d88': 'bản MP4 Bài 58 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-59',
        'html': 'bai-59/bai-59.html',
        'json': 'bai-59/bai-59-data.json',
        'hinh': 'assets/bai-59.svg',
        'video': 'bai-59/video/bai_59_manim.mp4',
        'duration': '10:29',
        'cues': [0, 55, 105, 149, 203, 268, 336, 429, 507, 587],
        'solutions': {'a': 203, 'b': 336, 'c': 507},
        'hashes': {
            'e7b4cfc87a34d0b8332f14e1faa9f8f85d463eb122fe1a4d019589011443f5ce': 'bản MP4 Bài 59 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-60',
        'html': 'bai-60/bai-60.html',
        'json': 'bai-60/bai-60-data.json',
        'hinh': 'assets/bai-60.svg',
        'video': 'bai-60/video/bai_60_manim.mp4',
        'duration': '12:46',
        'cues': [0, 72, 126, 177, 218, 257, 343, 425, 536, 675],
        'solutions': {'a': 218, 'b': 343, 'c': 425},
        'hashes': {
            '1bbf770f09490d1450b0baf98aa4a784e232393ee729d46e1bb5e12093ac4b7f': 'bản MP4 Bài 60 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-61',
        'html': 'bai-61/bai-61.html',
        'json': 'bai-61/bai-61-data.json',
        'hinh': 'assets/bai-61.svg',
        'video': 'bai-61/video/bai_61_manim_full.mp4',
        'duration': '11:02',
        'cues': [0, 65, 115, 170, 223, 274, 338, 417, 489, 600],
        'solutions': {'a': 223, 'b': 338, 'c': 489},
        'hashes': {
            '05a7443cb1adb937c554cb71ec2fa7d9c55f2690a293fce48d3085fd42fb335e': 'bản MP4 Bài 61 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-62',
        'html': 'bai-62/bai-62.html',
        'json': 'bai-62/bai-62-data.json',
        'hinh': 'assets/bai-62.svg',
        'video': 'bai-62/video/bai_62_manim_full.mp4',
        'duration': '08:36',
        'cues': [0, 43, 90, 138, 173, 213, 258, 326, 373, 475],
        'solutions': {'a': 173, 'b': 258, 'c': 373},
        'hashes': {
            '57064051c3e992cf93a25171962f8ce4e841b4e3115917433bbccc65d97dcbf3': 'bản MP4 Bài 62 (faststart, 720p)',
        },
    },
    {
        'ma': 'bai-63',
        'html': 'bai-63/bai-63.html',
        'json': 'bai-63/bai-63-data.json',
        'hinh': 'assets/bai-63.svg',
        'video': 'https://www.youtube.com/watch?v=kNvPMiBwwZc&vq=hd1080',
        'videoType': 'youtube',
        'youtubeId': 'kNvPMiBwwZc',
        'soDoCount': 3,
        'duration': '07:58',
        'cues': [0, 53, 104, 154, 177, 219, 255, 322, 361, 434],
        'solutions': {'a': 177, 'b': 255, 'c': 361},
    },
]
VIDEOS = {item['video'] for item in LESSONS if item.get('videoType', 'mp4') == 'mp4'}
RESOURCES = {
    'index.html': 'text/html',
    'data.js': 'application/javascript',
    'assets/logo-mct-math.png': 'image/png',
}
for _item in LESSONS:
    RESOURCES[_item['hinh']] = 'image/svg+xml'
    RESOURCES[_item['html']] = 'text/html'
    RESOURCES[_item['json']] = 'application/json'
    if _item.get('videoType', 'mp4') == 'mp4':
        RESOURCES[_item['video']] = 'video/mp4'

def ensure(test, message):
    if not test:
        raise ValueError(message)

def check_local():
    for name in [*RESOURCES, '.nojekyll']:
        ensure((ROOT / name).is_file(), 'Thiếu tệp ' + name)
    home = (ROOT / 'index.html').read_text(encoding='utf-8')
    source = (ROOT / 'data.js').read_text(encoding='utf-8')
    entry = 'window.WEB_HINH_HOC = '
    ensure(entry in source and 'src="data.js"' in home, 'Không tìm thấy dữ liệu trang chủ.')
    items = json.loads(source.split(entry, 1)[1].strip().rstrip(';'))['baiHoc']
    ensure(len(items) == len({b['ma'] for b in items}) == 63, 'Kiểm tra lại 63 mã bài.')
    published_ids = {item['ma'] for item in items if item['trangThai'] == 'da-dang'}
    expected_ids = {spec['ma'] for spec in LESSONS}
    ensure(published_ids == expected_ids, f'Trạng thái da-dang khác dự kiến: {published_ids} != {expected_ids}')

    for spec in LESSONS:
        lesson = (ROOT / spec['html']).read_text(encoding='utf-8')
        info = json.loads((ROOT / spec['json']).read_text(encoding='utf-8'))
        item = next(x for x in items if x['ma'] == spec['ma'])
        ensure(item['trangThai'] == 'da-dang', spec['ma'] + ' chưa được đánh dấu đã đăng.')
        ensure(item['hinh'] == spec['hinh'], 'Sai đường dẫn hình của ' + spec['ma'])
        for key, anchor in [('de', 'de'), ('goiY', 'goi-y'), ('soDo', 'so-do'),
                            ('loiGiai', 'loi-giai'), ('trangVideo', 'video')]:
            ensure(item[key] == spec['html'] + '#' + anchor, f"Sai đường dẫn {key} của {spec['ma']}")
            element = anchor if anchor == 'goi-y' else 'sec-' + anchor
            ensure('id="' + element + '"' in lesson, f"Thiếu mục {anchor} trong {spec['ma']}")
        embedded = re.search(r'const LESSON_DATA = (.*);', lesson)
        ensure(embedded and json.loads(embedded[1]) == info, f"Dữ liệu HTML khác tệp JSON ở {spec['ma']}.")
        expected_sodo = spec.get('soDoCount', 6)
        ensure(len(info['soDoPhanTich']) == expected_sodo and len(info['loiGiai']) == 3, f"Thiếu sơ đồ hoặc lời giải ở {spec['ma']}.")
        ensure(all({'cau','nhanhId','tieuDe','moTa','nodes','edges','backward','forward'} <= set(d) for d in info['soDoPhanTich']),
               f"Cấu trúc sơ đồ chưa đồng bộ ở {spec['ma']}.")
        ensure(all({'cau','tieuDe','tongDiem','cacY'} <= set(lg) for lg in info['loiGiai']),
               f"Cấu trúc lời giải chưa đồng bộ ở {spec['ma']}.")
        ensure('const eqs=' in lesson and 'function mathText(' in lesson and 'id="diagrams-container"' in lesson and 'id="solutions-container"' in lesson,
               f"HTML chưa đồng bộ cấu trúc kỹ thuật Bài 1 ở {spec['ma']}.")
        ensure('data-mjx-error' not in lesson and 'merror' not in lesson, f"Có lỗi công thức MathJax trong {spec['ma']}.")
        locked_ids = {'bai-01', 'bai-02', 'bai-05', 'bai-06', 'bai-07', 'bai-08', 'bai-09', 'bai-10', 'bai-11', 'bai-12', 'bai-13', 'bai-14', 'bai-15', 'bai-16', 'bai-17', 'bai-18', 'bai-19', 'bai-20', 'bai-21', 'bai-22', 'bai-23', 'bai-24', 'bai-25', 'bai-26', 'bai-27', 'bai-28', 'bai-29', 'bai-30', 'bai-31', 'bai-32', 'bai-33', 'bai-34', 'bai-35', 'bai-36', 'bai-37', 'bai-38', 'bai-39', 'bai-40', 'bai-41', 'bai-42', 'bai-43', 'bai-44', 'bai-45', 'bai-46', 'bai-47', 'bai-48', 'bai-49', 'bai-50', 'bai-51', 'bai-52', 'bai-53', 'bai-54', 'bai-55', 'bai-56', 'bai-57', 'bai-58', 'bai-59', 'bai-60', 'bai-61', 'bai-62', 'bai-63'}
        if spec['ma'] in locked_ids:
            ensure(item.get('khoa') is True, f"{spec['ma']} thiếu cờ khoa=true trong data.js.")
            ensure('id="sec-khoa"' in lesson and 'const LOCK_HASH = "f9b6c6fba125a92de66bb418d0c939d664e4299e344d280269ea56710b0d8216";' in lesson,
                   f"Thiếu hộp khóa mật khẩu chuẩn ở {spec['ma']}.")
            for sec_id in ('sec-de', 'sec-so-do', 'sec-loi-giai', 'sec-video'):
                ensure(bool(re.search(rf'id="{sec_id}"[^>]*data-locked="true"', lesson)),
                       f"Mục {sec_id} chưa đặt data-locked ở {spec['ma']}.")
        else:
            ensure('khoa' not in item and 'id="sec-khoa"' not in lesson and 'data-locked="true"' not in lesson,
                   f"{spec['ma']} không thuộc nhóm khóa mật khẩu nhưng lại có khóa.")
        video = info['video']
        ensure(video['thoiLuong'] == item['thoiLuong'] == spec['duration'], f"Sai thời lượng video ở {spec['ma']}.")
        ensure([c['giay'] for c in video['moc']] == spec['cues'], f"Sai mốc video ở {spec['ma']}.")
        ensure({c['loiGiaiCau']: c['giay'] for c in video['moc'] if 'loiGiaiCau' in c} == spec['solutions'],
               f"Sai liên kết theo câu ở {spec['ma']}.")
        if spec.get('videoType') == 'youtube':
            yt_id = spec['youtubeId']
            ensure(spec['video'] == item['video'] == video['src'], f"Sai liên kết YouTube ở {spec['ma']}.")
            ensure(video.get('loai') == 'youtube' and video.get('youtubeId') == yt_id, f"Thiếu metadata YouTube ở {spec['ma']}.")
            for token in (f'https://www.youtube-nocookie.com/embed/{yt_id}', 'https://www.youtube.com/iframe_api',
                          'setPlaybackQualityRange', 'setPlaybackQuality', 'vq=hd1080', 'strict-origin-when-cross-origin',
                          'id="lesson-video"', video['src'].replace('&', '&amp;')):
                ensure(token in lesson, f"Thiếu cấu hình YouTube HD ({token}) ở {spec['ma']}.")
            print(f"OK · {spec['ma'].upper()} có đủ 4 phần, {expected_sodo} sơ đồ và {len(spec['cues'])} mốc video ({spec['duration']}). Video YouTube HD · {yt_id}.")
        else:
            prefix = spec['ma'] + '/'
            ensure(spec['video'] == item['video'] == prefix + video['src'], f"Sai đường dẫn MP4 ở {spec['ma']}.")
            ensure('href="' + video['src'] + '"' in lesson and 'id="lesson-video"' in lesson,
                   f"Thiếu trình phát hoặc liên kết MP4 ở {spec['ma']}.")
            variant = spec['hashes'].get(hashlib.sha256((ROOT / spec['video']).read_bytes()).hexdigest())
            ensure(variant, f"MP4 của {spec['ma']} khác bản đã đối chiếu hoặc là tệp con trỏ LFS.")
            print(f"OK · {spec['ma'].upper()} có đủ 4 phần, {expected_sodo} sơ đồ và {len(spec['cues'])} mốc video ({spec['duration']}). Video đúng tệp · {variant}.")

def check_online(address):
    u = urlsplit(address)
    ensure(u.scheme in ('http', 'https') and u.netloc and not u.query and not u.fragment,
           'Hãy nhập URL của thư mục xuất bản, gồm cả tên kho nếu có.')
    base = address.rstrip('/') + '/'
    for file in RESOURCES:
        path = urljoin(base, file if file != 'index.html' else './')
        headers = {'Accept-Encoding': 'identity', 'User-Agent': 'MCT-Math-Verifier/1'}
        is_video = file in VIDEOS
        if is_video:
            headers['Range'] = 'bytes=0-4095'
        with urlopen(Request(path, headers=headers), timeout=30) as response:
            if is_video:
                ensure(response.status in (200, 206), 'Không mở được video ' + file)
                ensure(response.headers.get_content_type() == 'video/mp4', 'Sai loại nội dung MP4 ' + file)
                piece = response.read(4096)
                with (ROOT / file).open('rb') as raw:
                    ensure(piece == raw.read(4096), 'Dữ liệu đầu tệp MP4 khác bản trên máy: ' + file)
                size = str((ROOT / file).stat().st_size)
                if response.status == 206:
                    ensure(response.headers.get('Content-Range') == 'bytes 0-4095/' + size,
                           'Sai kích thước hoặc dải byte MP4: ' + file)
                else:
                    length = response.headers.get('Content-Length')
                    ensure(length is None or length == size, 'Sai dung lượng MP4: ' + file)
                    print('Lưu ý · Máy chủ trả toàn bộ tệp ' + file + '. Hãy kiểm tra thao tác tua trên trình duyệt.')
            else:
                local = (ROOT / file).read_bytes()
                remote = response.read(len(local) + 2048)
                if file.endswith(('.html', '.js', '.json', '.svg')):
                    local, remote = [v.replace(b'\r\n', b'\n') for v in (local, remote)]
                ensure(remote == local, 'Khác bản đã kiểm tra tại ' + path)
            print('OK', response.status, path)
    for spec in LESSONS:
        if spec.get('videoType') == 'youtube':
            oembed = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={spec['youtubeId']}&format=json"
            with urlopen(Request(oembed, headers={'User-Agent': 'MCT-Math-Verifier/1'}), timeout=20) as response:
                ensure(response.status == 200, 'YouTube không phản hồi cho ' + spec['ma'])
                print('OK', response.status, oembed)

class Preview(BaseHTTPRequestHandler):
    def do_HEAD(self):
        self.respond(False)

    def do_GET(self):
        self.respond(True)

    def respond(self, include_body):
        key = unquote(urlsplit(self.path).path).lstrip('/') or 'index.html'
        if key not in RESOURCES:
            self.send_error(404)
            return
        file = ROOT / key
        size = file.stat().st_size
        first, last = 0, size - 1
        partial = self.headers.get('Range') if key in VIDEOS else None
        if partial:
            match = re.fullmatch(r'bytes=(\d*)-(\d*)', partial.strip())
            if match and any(match.groups()):
                begin, end = match.groups()
                first = int(begin) if begin else max(0, size - int(end))
                if begin and end:
                    last = min(int(end), last)
            else:
                first = size
            if first > last:
                self.send_response(416)
                self.send_header('Content-Range', 'bytes */' + str(size))
                self.end_headers()
                return
        self.send_response(206 if partial else 200)
        self.send_header('Content-Type', RESOURCES[key])
        self.send_header('Content-Length', str(last - first + 1))
        self.send_header('Cache-Control', 'no-cache')
        if key in VIDEOS:
            self.send_header('Accept-Ranges', 'bytes')
        if partial:
            self.send_header('Content-Range', f'bytes {first}-{last}/{size}')
        self.end_headers()
        if include_body:
            try:
                with file.open('rb') as stream:
                    stream.seek(first)
                    length = last - first + 1
                    while length:
                        block = stream.read(min(65536, length))
                        if not block:
                            break
                        self.wfile.write(block)
                        length -= len(block)
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                pass

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    cmd = ap.add_mutually_exclusive_group()
    cmd.add_argument('--serve', action='store_true', help='Xem thử tại 127.0.0.1')
    cmd.add_argument('--url', help='Kiểm tra địa chỉ thư mục trang chủ sau khi đăng')
    ap.add_argument('--port', type=int, default=8000, help='Cổng xem thử')
    args = ap.parse_args()
    check_local()
    if args.url:
        check_online(args.url)
    if args.serve:
        with ThreadingHTTPServer(('127.0.0.1', args.port), Preview) as server:
            print(f'http://127.0.0.1:{server.server_port}/   ·   Ctrl+C để dừng.', flush=True)
            server.serve_forever()

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass
    except (ValueError, OSError, KeyError, StopIteration) as err:
        raise SystemExit('Kiểm tra thất bại · ' + str(err))
