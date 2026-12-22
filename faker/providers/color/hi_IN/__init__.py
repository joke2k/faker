from collections import OrderedDict

from .. import Provider as ColorProvider

localized = True


class Provider(ColorProvider):
    """Implement color provider for ``hi_IN`` locale."""

    """Source: hex codes are the CSS named colors (https://www.w3.org/TR/css-color-4/#named-colors)."""

    all_colors = OrderedDict(
        (
            ("आसमानी", "#87CEEB"),
            ("कत्थई", "#8B4513"),
            ("काला", "#000000"),
            # Saffron is not a CSS named color; its hex code is the saffron of the Indian flag.
            ("केसरिया", "#FF9933"),
            ("खाकी", "#F0E68C"),
            ("गहरा गुलाबी", "#FF1493"),
            ("गहरा नीला", "#00008B"),
            ("गहरा लाल", "#8B0000"),
            ("गहरा हरा", "#006400"),
            ("गुलाबी", "#FFC0CB"),
            ("चाँदी", "#C0C0C0"),
            ("चॉकलेटी", "#D2691E"),
            ("जैतूनी", "#808000"),
            ("नारंगी", "#FFA500"),
            ("नील", "#4B0082"),
            ("नीला", "#0000FF"),
            ("पीला", "#FFFF00"),
            ("फ़िरोज़ी", "#40E0D0"),
            ("बादामी", "#FFEBCD"),
            ("बैंगनी", "#800080"),
            ("भूरा", "#A52A2A"),
            ("मूँगिया", "#FF7F50"),
            ("मैरून", "#800000"),
            ("रानी गुलाबी", "#FF00FF"),
            ("लाल", "#FF0000"),
            ("सफ़ेद", "#FFFFFF"),
            ("सुनहरा", "#FFD700"),
            ("स्लेटी", "#808080"),
            ("हरा", "#008000"),
            ("हल्का गुलाबी", "#FFB6C1"),
            ("हल्का नीला", "#ADD8E6"),
            ("हल्का पीला", "#FFFFE0"),
            ("हल्का हरा", "#90EE90"),
        )
    )

    safe_colors = (
        "काला",
        "चाँदी",
        "जैतूनी",
        "नीला",
        "पीला",
        "फ़िरोज़ी",
        "बैंगनी",
        "मैरून",
        "लाल",
        "सफ़ेद",
        "स्लेटी",
        "हरा",
    )
