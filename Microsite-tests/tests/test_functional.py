from utils.test_data import load_config

def test_load_config():
    config = load_config()
    assert config['base_url'] == "https://template.dev.mhp.ukri.org/" 
    assert "chromium" in config['browsers']
    assert config['test_data']['valid_form']['name'] == "Test User"


