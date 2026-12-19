"""Deterministic, offline narration-to-shot planning helpers."""
import hashlib
import re

_FRAMINGS = ("wide shot", "medium shot", "close-up", "over-the-shoulder")


def _sentences(text):
    # Keep punctuation with its sentence; also accept scripts without punctuation.
    parts = re.split(r"(?<=[.!?।॥])\s+|\n+", text.strip())
    return [part.strip() for part in parts if part.strip()]


def _segments(text, max_words=30):
    segments = []
    for sentence in _sentences(text):
        words = sentence.split()
        while len(words) > max_words:
            # Prefer a natural clause break close to the target size.
            cut = max_words
            for i in range(max_words, max(0, max_words - 8), -1):
                if words[i - 1].endswith((",", ";", "—", ":")):
                    cut = i
                    break
            segments.append(" ".join(words[:cut]))
            words = words[cut:]
        if words:
            segments.append(" ".join(words))
    # Merge short fragments so their planned shots remain at least two seconds.
    merged = []
    for segment in segments:
        if merged and len(segment.split()) < 5 and len(merged[-1].split()) + len(segment.split()) <= max_words:
            merged[-1] += " " + segment
        else:
            merged.append(segment)
    return merged


def plan_shots(narration):
    """Return stable shot records; narration is divided at clauses/sentences."""
    words = narration.split()
    if not words:
        return []
    chunks = _segments(narration)
    shots = []
    offset = 0
    for index, span in enumerate(chunks, 1):
        start = narration.find(span, offset)
        if start < 0:  # repeated fragments: retain monotonic offsets
            start = offset
        end = start + len(span)
        offset = end
        span_words = len(span.split())
        duration = round(span_words / 2.5, 2)
        # Very short final fragments are folded into the preceding span above.
        duration = max(2.0, min(12.0, duration))
        subject = span[:120]
        digest = hashlib.sha256(f"{index}:{span}".encode("utf-8")).hexdigest()
        framing = _FRAMINGS[(index - 1) % len(_FRAMINGS)]
        shots.append({
            "index": index,
            "narration_span": {"start": start, "end": end, "text": span},
            "duration_s": duration,
            "framing": framing,
            "subject": subject,
            "action": "Show the narrated moment clearly and naturally.",
            "keyframe_prompt": f"{framing}, {subject}",
            "negative_prompt": "text, watermark, distorted faces, extra limbs",
            "seed": int(digest[:8], 16),
        })
    return shots
