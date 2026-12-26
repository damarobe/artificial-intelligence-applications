# Artificial Intelligence Applications — Interactive Course Wiki

A complete GitHub Pages starter repository built from **11 uploaded lecture PDFs**, with slide-by-slide visual preservation, extracted searchable text, cross-lecture references, a concept registry, browser-only interactive labs, and short educational WebGL movies.

## Pages and capabilities

- 11 lecture chapters (every uploaded slide rendered as an optimized WebP image)
- The complete text selectable within the PDF is included in expandable panels; some pages are images only.
- 40+ concept links with source slide references where identifiable.
- A Mermaid cross-lecture graph.
- Interactive labs: decision-tree thresholds, recommender cosine similarity, feature selection, K-means, time-series seasonality, regression MSE, gradient descent, gridworld exploration, convolution kernel scanning.
- Responsive navigation, full-text search, light/dark mode.

## New: 12 full-length interactive tutorials

The supplied HTML tutorials are included **byte-for-byte** at `docs/tutorials/apps/<topic>/index.html`. Each is linked from the relevant lecture, the [tutorials hub](docs/tutorials/index.md), a searchable Markdown overview, and relevant concept pages.

- L1: Decision Trees; L2: Recommender Systems; L4: Clustering; L5: Time Series; L6: Regression.
- L7: Artificial Neural Networks, Recurrent Neural Networks (beginner), Recurrent Neural Networks (advanced primer).
- L8: Reinforcement Learning; L9: Convolutional Neural Networks; L10: Image Segmentation; L11: AI Explainability.
- **Lecture 3 Feature Engineering:** the original interactive feature-selection lab remains available; no matching full-length uploaded HTML tutorial was provided.

The full HTML tutorials include browser-side JavaScript and CSS; they work on static hosting and do not require a separate API. The index and overview pages are searchable by MkDocs, whereas the contents of the standalone HTML tutorial pages are not indexed by the built-in MkDocs search. If you regenerate the lecture pages from PDFs, reinsert the `<!-- BEGIN INTERACTIVE TUTORIALS -->` sections or merge carefully to avoid overwriting manual edits.

## New: 20 original short WebGL animations

The 20 newly provided self-contained animations are copied **without modification** to `docs/animations/apps/<slug>/index.html`. Their SHA-256 digests and lecture/concept/tutorial mappings are recorded in `metadata/animations.json`.

- A searchable **Animated explanations** section in MkDocs navigation includes 20 descriptive pages and one-click full-screen launch links.
- Every lecture chapter has relevant links and one optional embedded *featured animation* (collapsed until requested). Nineteen context-specific callouts beside original slide images link directly to their associated animation descriptions.
- Relevant concept pages and existing tutorial overview pages cross-reference these short films.
- A dedicated course-wide animation library (`docs/animations/index.md`) supports discovery.
- Animations are short audiovisual explanations and should not be described as slider-based simulations. Original interactive tutorials and labs are unchanged.
- Films require **WebGL2**, hardware/driver browser support, and a user gesture to start synthesized audio. Open in a new tab for the best viewing. The HTML code is self-contained and adds no third-party JS dependencies.
- LLM and symbolic AI movies are flagged as **supplementary enrichment**; they are not represented as a dedicated lecture chapter.

Run `python scripts/validate_animations.py` to check the original film hashes, document links, and site navigation. Run `python scripts/validate_tutorials.py` to validate the previously supplied tutorials. The `mkdocs build --strict` GitHub Actions workflow deploys all static HTML files to Pages.

## Run locally

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
mkdocs serve
```

Open http://127.0.0.1:8000/ .

## Publish to GitHub Pages

1. Create a GitHub repository named **artificial-intelligence-applications** (or change `site_url` and `repo_url` in `mkdocs.yml`).
2. In your local folder:

```powershell
git init
git add .
git commit -m "Initial interactive Artificial Intelligence Applications wiki"
git branch -M main
git remote add origin https://github.com/damarobe/artificial-intelligence-applications.git
git push -u origin main
```

3. GitHub repository **Settings → Pages → Build and deployment → Source: GitHub Actions**. The workflow at `.github/workflows/pages.yml` builds and publishes the wiki on each push.
4. Visit https://damarobe.github.io/artificial-intelligence-applications/ after the workflow succeeds.

## Important caveats

- **This is a slide-preserving, navigable first edition**, not a fully edited textbook: PDF-rendered visual slides are preserved, extracted text is searchable where the PDFs contain text, and concept pages are navigation notes. Review and expand chapter narratives.
- The slide image archive can contain third-party copyrighted graphics. Review permissions before publishing publicly or make the repository private while reviewing.
- Original PDFs are intentionally **not included** to avoid large-file repository limits. Archive them privately or add authorized download links.
- Some slide images contain text which PDF extraction cannot detect. Consider OCR and editorial cleanup in a later revision.
- Numerical demonstrations use synthetic samples rather than original lecture datasets.

## Regeneration / source tracking

The generation script is included under `scripts/build_from_pdfs.py`. Supply source PDFs with the expected lecture number in the filename and adjust the input directory. Review generated content before replacing manually edited chapters.

## License

No license is applied to third-party slide images. Do not assume open redistribution rights. Add a license to original Markdown/code after deciding on appropriate terms.
