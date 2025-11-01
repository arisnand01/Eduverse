from brownie import accounts, EduVerseBadge, network
import json
def main():
    acct = accounts[0]
    deployed = EduVerseBadge.deploy({"from": acct})
    abi = deployed.abi
    addr = deployed.address
    with open('deployed_contract.json','w') as f:
        json.dump({'address': addr, 'abi': abi}, f, indent=2)
    print('Deployed:', addr)
