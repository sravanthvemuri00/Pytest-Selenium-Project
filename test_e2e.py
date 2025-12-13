import json
import pytest
from pageobject.login import LoginPage

test_data = 'data/test_e2e_data.json'
with open(test_data) as f:
    test = json.load(f)
    test_list = test['data']


@pytest.mark.smoke
@pytest.mark.parametrize("test_item", test_list)
def test_e2e(browserIns, test_item):
    driver = browserIns
    loginpg = LoginPage(driver)
    addct = loginpg.loginn(test_item["usrml"], test_item["pswd"])
    addct.add_to_cart(test_item["prd"])
    ckcm = addct.go_to_cart()
    ckcm.check(test_item["couty"])
    ckcm.confirm()
