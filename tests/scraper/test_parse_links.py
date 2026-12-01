from pathlib import Path
from src.scraper.parse_links import extract_pdf_links

FIXTURE = Path("tests/fixtures/agenda_page.html")

def test_extract_pdf_links():
    html = FIXTURE.read_text(encoding="utf-8")
    links = extract_pdf_links(html)

    assert len(links) == 2

    assert links[0]["civico_id"] == "gamonal_norte"
    assert links[0]["filename"].endswith(".pdf")
    assert links[0]["url"].startswith("https://www.aytoburgos.es")

    assert links[1]["civico_id"] == "capiscol"


def test_extract_pdf_links_from_single_documents_section():
        html = """
        <section class="documents">
            <ul class="documents">
                <li><a href="/documents/38509/0/RIO+VENA+AGENDA+OCTUBRE+26.pdf/id?t=1">
                    RIO VENA AGENDA OCTUBRE 2026 (PDF 277 kB)
                </a></li>
                <li><a href="/documents/38509/0/HUELGAS-EL+PILAR+AGENDA+OCTUBRE+26.pdf/id?t=2">
                    HUELGAS-EL PILAR AGENDA OCTUBRE 2026 (PDF 124 kB)
                </a></li>
                <li><a href="/documents/38509/0/otro-documento.pdf/id?t=3">
                    Documento municipal
                </a></li>
            </ul>
        </section>
        """

        links = extract_pdf_links(html)

        assert [link["civico_id"] for link in links] == ["rio_vena", "huelgas"]
