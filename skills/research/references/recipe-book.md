# Book or long PDF

Local file (Claude, 2026-11-17): keep it when this skill is updated. Method from makerskills read-book (Corey Haines, MIT): chunk by structure, read one chunk at a time, keep quotes with page numbers.

Read a book only when the owner supplied the file or it is free to read (public domain, an author's own free copy, an open-access paper). For any other book, use the author's talks, interviews and public summaries through `recipe-video.md` and `ladder.md`, and say in the brief that the book itself was not read.

## Modes

- **`notes` (default)**: full chunk-by-chunk extraction (summary, key ideas, named frameworks, verbatim quotes with page/chapter, and relevance to the question).
- **`summary`**: whole-book TL;DR + 3 to 7 takeaways + who it is for (sampled chapters on books over 300 pages).
- **`quotes`**: pull-quote highlights only, verbatim with chapter and page reference.

## Steps

1. **Get the text** into a work folder in the session scratchpad.
   - PDF: `pdfinfo "<pdf>"` for the page count, then `pdftotext -layout "<pdf>" "<workdir>/book.txt"`. Under 1,000 characters from a long PDF means it is scanned: stop and tell the owner it needs OCR (`ocrmypdf` is not installed).
   - EPUB: `pandoc "<book.epub>" -o "<workdir>/book.md" --wrap=none`.
   - A PDF or text at a URL: the Exa fetch tool (`web_fetch_exa`, with `maxCharacters` high enough for the whole file) returned the full text with its headings in the 2026-11-17 bake-off (a 144-page paper, a whole book), where `pdftotext` lost the numbered headings. Use it first when the chapter structure matters; `curl -sS -L -o` plus `pdftotext` is the free local route. Firecrawl's PDF parser costs a credit a page: last, and only with a yes.
   - Public domain: Project Gutenberg plain text (`https://www.gutenberg.org/files/<id>/<id>-0.txt`) or archive.org full text.
   - Kindle formats (MOBI, AZW3) need `ebook-convert`, which is not installed: ask for a PDF or EPUB.
2. **Plan the chunks**, first rule that applies: by chapter when there is a table of contents or chapter headings; by 50 pages for a PDF without one; by 30,000 characters for plain text. Write the plan (label and range per chunk) before reading.
3. **Read one chunk at a time.** Per chunk in `notes` mode write: a two-sentence summary, three to seven key ideas, any **named frameworks** called out by the author's exact name, quotes worth keeping word for word with their page or chapter, and what it means for the question being researched. Anti-flattening bar: a 30-page chapter should produce 8 to 15 lines of notes, not 3; preserve specific names, numbers, dates, and verbatim quotes. A book over 200 pages: tell the owner the chunk count before starting.
4. **Aggregate**: the book's answer to the research question, key takeaways (three to seven), named frameworks index, who it is for, and where it disagrees with the other sources.

In a deep run the book is one source of type `book`: its note holds the aggregate and the quotes, and each quote used in the brief carries its page or chapter. On its own, the reply is the aggregate in the light brief shape from `output-shape.md`, with the book as source 1.

Done when every planned chunk has its notes and the aggregate cites chapter or page for each takeaway.
