from streamlit.testing.v1 import AppTest


def test_dashboard_renders_without_streamlit_exceptions():
    app = AppTest.from_file("streamlit_app.py", default_timeout=60).run()
    assert not app.exception, "\n".join(str(error.message) for error in app.exception)
