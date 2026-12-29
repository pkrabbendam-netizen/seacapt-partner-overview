"""Public dashboard runtime checks; run with pytest and Streamlit installed."""
from pathlib import Path
import sys
from streamlit.testing.v1 import AppTest
ROOT = Path(__file__).parent


def test_public_dashboard_renders_both_phases_and_preserves_equilibrium_control():
    public=ROOT
    # AppTest runs scripts in the same process, as if launched independently.
    sys.path.insert(0,str(public))
    at=AppTest.from_file(str(public/'dashboard_simple.py'),default_timeout=90).run()
    assert not at.exception, [e.message for e in at.exception]
    text='\n'.join(x.value for x in at.markdown)
    assert 'Phase I · NaOH reference' in text and 'Phase II · Biological alternative' in text
    assert 'Sustained biological base supply' in text
    assert 'Appendix F' not in text
    slider=at.slider(key='carbonate_equilibrium_ph')
    assert slider.value==8.1
    at=slider.set_value(9.0).run()
    assert not at.exception
    assert at.slider(key='carbonate_equilibrium_ph').value==9.0
    assert any('Two-phase research programme'==x.value for x in at.subheader)


