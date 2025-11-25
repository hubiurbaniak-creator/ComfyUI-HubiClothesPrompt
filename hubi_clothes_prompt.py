import re

# List of words that indicate clothing.
CLOTHING_KEYWORDS = [
    "dress", "shirt", "t-shirt", "hoodie", "jacket", "coat", "blazer",
    "suit", "jeans", "pants", "trousers", "skirt", "shorts", "tights",
    "leggings", "boots", "shoes", "sneakers", "heels",
    "bikini", "swimsuit", "swimwear",
    "sweater", "jumper", "pullover", "cardigan", "top", "blouse", "vest",
    "scarf", "hat", "cap", "gloves", "socks", "stockings",
    "leather jacket", "leather pants", "leather skirt",
    "denim jacket", "denim jeans", "denim shorts",
    "kimono", "robe", "gown", "uniform", "coat dress",
]

# Words we do NOT want in the clothing text.
BLOCKLIST = [
    "woman", "man", "girl", "boy", "person", "people",
    "face", "hair", "redhead", "brunette", "blonde",
    "eyes", "smile", "body", "figure",
    "street", "church", "background", "city", "subway", "station",
    "forest", "room", "inside", "outside",
    "by ", "trending on", "style of", "cg society",
    "anime", "manga", "akira", "toriyama", "bulma", "dragon ball",
]


class ClothesPromptFilter:
    """
    Takes a full descriptive prompt and keeps only clothing-related phrases.
    """

    DESCRIPTION = (
        "Extracts outfit-only text from a full prompt. "
        "Removes person, face, hair, background and style details, "
        "and keeps only clothing-related phrases for outfit-transfer workflows."
    )

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "full_prompt": (
                    "STRING",
                    {
                        "multiline": True,
                        "description": "Full prompt text (for example from an Image To Prompt node). This node keeps only outfit-related phrases.",
                    },
                ),
            }
        }

    RETURN_TYPES = ("STRING",)
    FUNCTION = "filter_prompt"
    CATEGORY = "Hubi"

    def filter_prompt(self, full_prompt: str):
        # Split text by comma into separate parts
        parts = [p.strip() for p in full_prompt.split(",") if p.strip()]

        keep_phrases = []

        for part in parts:
            lower = part.lower()

            has_clothes = any(kw in lower for kw in CLOTHING_KEYWORDS)
            has_block = any(bad in lower for bad in BLOCKLIST)

            if has_clothes and not has_block:
                keep_phrases.append(part)

        cleaned = ", ".join(keep_phrases)

        return (cleaned,)


NODE_CLASS_MAPPINGS = {
    "ClothesPromptFilter": ClothesPromptFilter,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ClothesPromptFilter": "Clothes Prompt Filter",
}
