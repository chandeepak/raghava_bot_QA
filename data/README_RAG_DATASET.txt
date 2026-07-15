RAGHAVA REAL ESTATE RAG DATASET
Version: 1.0
Verified: 2026-07-15

PURPOSE
This ZIP contains a multi-format, public-information knowledge base for building an end-to-end Retrieval-Augmented Generation (RAG) pipeline about Raghava Projects, referred to in the project as Raghava Real Estate Company.

CONTENTS
- documents/: polished DOCX and PDF knowledge base
- json/: company, projects, FAQ, sources, evaluation questions and metadata schema
- text/: plain-text corpus split by topic plus one canonical full text file
- rag_ready/: semantic chunks in JSONL, ready for embedding/indexing
- manifest.json: file list, checksums and descriptions

GROUNDING RULES
1. Prefer official Raghava project sources and official government sources.
2. Cite the source ID and URL in answers.
3. Do not invent prices, availability, possession dates, legal promoter names, rental yields or return forecasts.
4. Treat marketing descriptions and travel times as developer-stated, not independently guaranteed.
5. If official pages conflict, show the conflict. NOVA's 2,605/2,606 sq ft maximum is intentionally preserved as a data-quality test.
6. For current commercial or legal facts, verify live through the developer and TG-RERA.

SUGGESTED RAG TEST
Use rag_test_questions.txt or json/rag_evaluation_questions.json. The set includes factual, comparison, conflicting-data and unanswerable questions.

COPYRIGHT AND USAGE
The corpus contains paraphrased factual summaries and source references. It does not reproduce complete brochures, website pages or copyrighted marketing copy.
