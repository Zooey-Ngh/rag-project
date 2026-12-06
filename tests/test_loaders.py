from src.rag.ingestion.loaders import load_documents


def test_load_documents_reads_txt_and_md(tmp_path):
    (tmp_path / "note.txt").write_text("hello", encoding="utf-8")
    (tmp_path / "guide.md").write_text("# Guide", encoding="utf-8")
    (tmp_path / 'ignore.csv').write_text("name,score\nSara,10", encoding = "utf-8")
    docs = load_documents(tmp_path)

    assert len(docs) == 2
    assert {doc.id for doc in docs} == {"note", "guide"}

    texts = {doc.id: doc.text for doc in docs}
    assert texts == {"note": "hello", "guide": "# Guide"}