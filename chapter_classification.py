import pymupdf
import re
from collections import Counter

class ChapterClassifier:
    def __init__(self, doc: pymupdf.Document):
        self.doc = doc
    def get_chapters(self):
        """first check if the pdf has embedded chapters"""
        toc = self.doc.get_toc()
        if toc:
            return [
                {"level": level, "title": title, "page": page}
                for level, title, page in toc
                if page > 0
            ]
        else: return


