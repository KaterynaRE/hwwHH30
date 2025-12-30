from web3 import Web3
from dotenv import load_dotenv
import os
import json

load_dotenv()

RPC_URL = os.getenv("RPC_URL")
PRIVATE_KEY = os.getenv("PRIVATE_KEY")
ACCOUNT_ADR = os.getenv("ACCOUNT_ADR")
CONTRACT_ADDRESS = os.getenv("CONTRACT_ADDRESS")

w3 = Web3(Web3.HTTPProvider(RPC_URL))

with open("../artifacts/contracts/MyContract.sol/MyContract.json") as f:
    abi = json.load(f)["abi"]

contract = w3.eth.contract(
    address=Web3.to_checksum_address(CONTRACT_ADDRESS),
    abi=abi
)

def send_ether():
    to_address = input("Введіть адресу отримувача: ")
    amount = float(input("Введіть кількість ETH: "))

    nonce = w3.eth.get_transaction_count(ACCOUNT_ADR)

    tx = contract.functions.sendEther(
        Web3.to_checksum_address(to_address)
    ).build_transaction({
        "from": ACCOUNT_ADR,
        "value": w3.to_wei(amount, "ether"),
        "nonce": nonce,
        "gas": 200000,
        "gasPrice": w3.to_wei("1", "gwei")
    })

    signed_tx = w3.eth.account.sign_transaction(tx, PRIVATE_KEY)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)

    print("TX hash:", w3.to_hex(tx_hash))


def get_current_user():
    user = contract.functions.getCurrentUser().call({"from": ACCOUNT_ADR})
    print("Current user:", user)


if __name__ == "__main__":
    print("1 - Get current user")
    print("2 - Send Ether")

    choice = input("Choose action: ")

    if choice == "1":
        get_current_user()
    elif choice == "2":
        send_ether()
