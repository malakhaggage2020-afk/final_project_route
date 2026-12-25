import re

byline = re.compile(r"^By \. .{0,120}? \.")
pub_block = re.compile(
    r"PUBLISHED: \. .{0,60}?\d{4} \. "
    r"(?:\| \. )?(?:UPDATED: \. .{0,60}?\d{4} \. )?"
)
header_full = re.compile(
    r"By \. .{0,200}?PUBLISHED: \. .{0,60}?\d{4} \. "
    r"(?:\| \. )?(?:UPDATED: \. .{0,60}?\d{4} \. )?"
)
cnn_tag = re.compile(r"^(?:[A-Z][A-Za-z ,'\.-]{0,60})?\(CNN\)\s*(?:--\s*)?")
read_more = re.compile(r"\s*Read more:?.{0,200}$", flags=re.IGNORECASE | re.DOTALL)
update_block = re.compile(r"UPDATED: \. .{0,60}?\d{4} \. ")
space = re.compile(r"\s+")


def clean_article(text: str) -> str:
    text = text.strip()
    for pattern in (header_full, pub_block, update_block, byline, cnn_tag, read_more):
        text = pattern.sub("", text)
    return space.sub(" ", text).strip()