from model.predict import summarize_text

article = """
Artificial intelligence is transforming the healthcare industry.
Modern AI systems can help doctors analyze medical images,
detect diseases, and improve patient care.

Machine learning models are increasingly being used to support
medical diagnosis. These systems can process large amounts of
medical data and identify patterns that may be difficult for
humans to notice.

However, AI should support doctors rather than replace them.
Human expertise and medical judgment remain essential.
"""

summary = summarize_text(article)

print(summary)
