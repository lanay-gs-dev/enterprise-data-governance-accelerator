"""Actual Streamlit runtime smoke coverage for every navigation page."""
from pathlib import Path
from streamlit.testing.v1 import AppTest

def test_all_pages_render(tmp_path,monkeypatch):
    monkeypatch.setenv('ACCELERATOR_DB',str(tmp_path/'ui.sqlite'))
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=30).run()
    assert not app.exception
    nav=app.sidebar.radio[0]
    for page in nav.options:
        app.sidebar.radio[0].set_value(page).run()
        assert not app.exception, (page,[e.message for e in app.exception])

def test_metadata_propose_and_review(tmp_path,monkeypatch):
    monkeypatch.setenv('ACCELERATOR_DB',str(tmp_path/'ui.sqlite'))
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=30).run()
    app.sidebar.radio[0].set_value('Data Catalog and Metadata').run()
    next(b for b in app.button if b.label=='Generate metadata draft').click().run()
    assert not app.exception
    next(b for b in app.button if b.label=='Submit metadata for approval').click().run()
    assert not app.exception
    app.sidebar.selectbox[0].set_value('Data Steward').run()
    next(t for t in app.text_input if t.label=='Review rationale').set_value('Reviewed synthetic source definitions and responsibility model').run()
    next(b for b in app.button if b.label=='Approve change').click().run()
    assert not app.exception
    from accelerator.store import Store
    s=Store(tmp_path/'ui.sqlite')
    assert s.proposals()[0]['status']=='approved'
