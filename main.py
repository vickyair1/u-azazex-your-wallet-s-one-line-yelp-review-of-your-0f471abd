"""Wallet's-eye Yelp review entry, published as a single line."""

from pathlib import Path

WALLET_REVIEW = "★★☆☆☆ He replaced me with a $64 'minimalist' wallet with two slots, then stuffed me, nine cards and all, inside it. I am luggage in my own home now. Two stars, still carrying him."
DESTINATION = Path("/output/entry.txt")
CHARACTER_BUDGET = 199


def check_review_shape(review):
    """The brief in miniature: star glyphs, spoken rating, one breath."""
    assert 1 <= len(review) <= CHARACTER_BUDGET, "review busts the budget"
    assert review.startswith("★★☆☆☆"), "glyphs lead, as Yelp demands"
    assert "Two stars" in review, "the spoken rating lands the verdict"
    assert "minimalist" in review and "luggage" in review, "keep both beats"


def publish():
    check_review_shape(WALLET_REVIEW)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    scratch = DESTINATION.with_suffix(".scratch")
    scratch.write_text(WALLET_REVIEW + "\n", encoding="utf-8")
    scratch.replace(DESTINATION)


if __name__ == "__main__":
    publish()
