"""Core caption-cleaning helpers.

The goal is small and practical: captions typed quickly in Manglish
(Malayalam written in Latin letters), Malayalam script, or a mix of the
two often end up with doubled spaces, stray blank lines, punctuation
stuck to the next word, and hashtags scattered through the text.
``clean_caption`` normalises those without changing the words.
"""

from __future__ import annotations

import re
import unicodedata

_HASHTAG_RE = re.compile(r"#[\w\u0d00-\u0d7f]+", re.UNICODE)
_MULTI_SPACE_RE = re.compile(r"[ \t]+")
_MULTI_BLANK_RE = re.compile(r"\n{3,}")
_SPACE_BEFORE_PUNCT_RE = re.compile(r"\s+([,.!?;:])")
_MISSING_SPACE_AFTER_PUNCT_RE = re.compile(r"([,.!?;:])([^\s\d.,!?;:])")
_REPEATED_PUNCT_RE = re.compile(r"([!?])\1{2,}")


def extract_hashtags(text: str) -> list[str]:
    """Return hashtags in order of first appearance, duplicates removed.

    Comparison is case-insensitive, so ``#Kerala`` and ``#kerala``
    count as the same tag; the first spelling is kept.
    """
    seen: set[str] = set()
    tags: list[str] = []
    for match in _HASHTAG_RE.findall(text):
        key = match.lower()
        if key not in seen:
            seen.add(key)
            tags.append(match)
    return tags


def _clean_line(line: str) -> str:
    line = _MULTI_SPACE_RE.sub(" ", line).strip()
    line = _SPACE_BEFORE_PUNCT_RE.sub(r"\1", line)
    line = _MISSING_SPACE_AFTER_PUNCT_RE.sub(r"\1 \2", line)
    line = _REPEATED_PUNCT_RE.sub(r"\1\1", line)
    return line


def clean_caption(
    text: str,
    *,
    move_hashtags_to_end: bool = True,
    max_hashtags: int | None = None,
) -> str:
    """Return a cleaned version of ``text``.

    - Unicode-normalises (NFC) so Malayalam text renders consistently.
    - Collapses repeated spaces and blank lines, trims each line.
    - Fixes spacing around punctuation (``"super !!"`` -> ``"super!!"``,
      ``"hello.world"`` -> ``"hello. world"``).
    - Optionally moves hashtags to a final line, de-duplicated, and
      optionally caps how many are kept.
    """
    if not text or not text.strip():
        return ""

    text = unicodedata.normalize("NFC", text).replace("\r\n", "\n")

    hashtags: list[str] = []
    if move_hashtags_to_end:
        hashtags = extract_hashtags(text)
        if max_hashtags is not None:
            hashtags = hashtags[:max_hashtags]
        text = _HASHTAG_RE.sub("", text)

    lines = [_clean_line(line) for line in text.split("\n")]
    body = _MULTI_BLANK_RE.sub("\n\n", "\n".join(lines)).strip()

    if hashtags:
        tag_line = " ".join(hashtags)
        return f"{body}\n\n{tag_line}" if body else tag_line
    return body
