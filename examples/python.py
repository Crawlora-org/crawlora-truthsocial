import os

from crawlora_truthsocial import TruthSocialClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TruthSocialClient(api_key=api_key) as client:
    account_lookup = client.account_lookup(acct='realDonaldTrump')
    print('account_lookup', account_lookup)
    instance = client.instance()
    print('instance', instance)
