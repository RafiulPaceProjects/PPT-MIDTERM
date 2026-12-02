"""Question packs, copied verbatim from finals/code/space_app.py (audited 20/20 match with runs/packs.json)."""
BASE_MODEL = "thaitea/laya-vision"
BASE_REVISION = "f2fe3c12cb6d04c59d8a190250bf3fb40fc828dc"

_FAKE_Q = {
    "type": "noul",
    "instructions": "Would the dataset assign the item a falsified, distorted, miscaptioned, or out-of-context label rather than its original, pristine, or true label? This is a benchmark-label estimate, not an independent fact-check.",
    "criteria": {
        "false": "The native benchmark label is original, pristine, or true.",
        "true": "The native benchmark label denotes a distortion or incorrect pairing.",
    },
}

PACKS = {
    "mmfakebench": {
        "name": "MMFakeBench",
        "metric": "4-class macro-F1",
        "labels": ["original", "textual_veracity_distortion", "visual_veracity_distortion", "mismatch"],
        "display": {
            "original": "Original",
            "textual_veracity_distortion": "Textual",
            "visual_veracity_distortion": "Visual",
            "mismatch": "Mismatch",
        },
        "fake_labels": ["textual_veracity_distortion", "visual_veracity_distortion", "mismatch"],
        "after_repo": "RafiulHaiderbro/laya-vision-fullft-mmfakebench",
        "noul_threshold": 0.5,
        "questions": {
            "native": {
                "type": "choice",
                "instructions": "Using only the supplied content, which dataset label best describes this item? Predict the benchmark label; do not claim independent factual verification.",
                "criteria": {
                    "original": "Original, undistorted benchmark item.",
                    "textual_veracity_distortion": "The text factual content is fabricated or altered.",
                    "visual_veracity_distortion": "The image is visually distorted or manipulated.",
                    "mismatch": "The image and text do not match.",
                },
            },
            "fake": _FAKE_Q,
        },
    },
    "newsclippings": {
        "name": "NewsCLIPpings",
        "metric": "pairing accuracy",
        "labels": ["pristine", "falsified"],
        "display": {
            "pristine": "Pristine",
            "falsified": "Falsified (out-of-context)",
        },
        "fake_labels": ["falsified"],
        "after_repo": "RafiulHaiderbro/laya-vision-fullft-newsclippings",
        "noul_threshold": 0.5,
        "questions": {
            "native": {
                "type": "choice",
                "instructions": "Using only the supplied content, which dataset label best describes this item? Predict the benchmark label; do not claim independent factual verification.",
                "criteria": {
                    "pristine": "The image and caption are an unaltered, correctly paired news item.",
                    "falsified": "The image and caption were repurposed into an incorrect pairing.",
                },
            },
            "fake": _FAKE_Q,
        },
    },
}
PACK_BY_NAME = {p["name"]: k for k, p in PACKS.items()}
