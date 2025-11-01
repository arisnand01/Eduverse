import os
from solcx import compile_standard, install_solc
from web3 import Web3
from dotenv import load_dotenv
import json

load_dotenv()
RPC_URL = os.getenv('RPC_URL', 'http://ganache:8545')
PRIVATE_KEY = os.getenv('PRIVATE_KEY', '')
ACCOUNT = os.getenv('ACCOUNT', '')

# ensure solc installed
install_solc('0.8.17')

# read contract
with open('contracts/SimpleBadge.sol', 'r') as f:
    source = f.read()

compiled = compile_standard({
    "language": "Solidity",
    "sources": {"SimpleBadge.sol": {"content": source}},
    "settings": {"outputSelection": {"*": {"*": ["abi", "evm.bytecode.object"]}}}
}, solc_version='0.8.17')

contract_id, contract_interface = list(compiled['contracts']['SimpleBadge.sol'].items())[0]
bytecode = contract_interface['evm']['bytecode']['object']
abi = contract_interface['abi']

w3 = Web3(Web3.HTTPProvider(RPC_URL))
chain_id = w3.eth.chain_id if w3.isConnected() else None
print("Connected:", w3.isConnected(), "Chain ID:", chain_id)

acct = w3.eth.account.from_key(PRIVATE_KEY) if PRIVATE_KEY else None
if acct:
    print("Using account:", acct.address)
else:
    print("No private key provided. Deployment script will only compile.")

# Build contract
SimpleBadge = w3.eth.contract(abi=abi, bytecode=bytecode)

if acct:
    # Create transaction
    construct_txn = SimpleBadge.constructor().build_transaction({
        'from': acct.address,
        'nonce': w3.eth.get_transaction_count(acct.address),
        'gas': 3000000,
        'gasPrice': w3.eth.gas_price
    })
    signed = acct.sign_transaction(construct_txn)
    tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
    print("Deploy tx sent:", tx_hash.hex())
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    print("Contract deployed at:", tx_receipt.contractAddress)
    # save abi and address
    with open('deployed_contract.json','w') as f:
        json.dump({'address': tx_receipt.contractAddress, 'abi': abi}, f, indent=2)
else:
    # save compiled ABI for later use
    with open('compiled_contract.json','w') as f:
        json.dump({'abi': abi, 'bytecode': bytecode}, f, indent=2)
    print("Compiled artifacts saved to compiled_contract.json")
