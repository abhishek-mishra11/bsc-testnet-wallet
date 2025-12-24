from web3 import Web3
from dotenv import load_dotenv
import os

load_dotenv()

PRIVATE_KEY = os.getenv("PRIVATE_KEY")
SENDER_ADDRESS = os.getenv("SENDER_ADDRESS")
RECEIVER_ADDRESS = os.getenv("RECEIVER_ADDRESS")
TOKEN_CONTRACT = os.getenv("TOKEN_CONTRACT")
TOKEN_AMOUNT = float(os.getenv("TOKEN_AMOUNT"))

# BSC Testnet RPC
BSC_TESTNET_RPC = "https://data-seed-prebsc-1-s1.binance.org:8545/"
CHAIN_ID = 97

web3 = Web3(Web3.HTTPProvider(BSC_TESTNET_RPC))


ERC20_ABI = [
    {
        "constant": True,
        "inputs": [{"name": "_owner", "type": "address"}],
        "name": "balanceOf",
        "outputs": [{"name": "balance", "type": "uint256"}],
        "type": "function"
    },
    {
        "constant": False,
        "inputs": [
            {"name": "_to", "type": "address"},
            {"name": "_value", "type": "uint256"}
        ],
        "name": "transfer",
        "outputs": [{"name": "success", "type": "bool"}],
        "type": "function"
    },
    {
        "constant": True,
        "inputs": [],
        "name": "decimals",
        "outputs": [{"name": "", "type": "uint8"}],
        "type": "function"
    }
]

def send_bep20_token(
    private_key,
    sender_address,
    receiver_address,
    token_contract_address,
    token_amount
):
    if not web3.is_connected():
        raise Exception("Unable to connect to BSC Testnet")

    token_contract = web3.eth.contract(
        address=web3.to_checksum_address(token_contract_address),
        abi=ERC20_ABI
    )

    decimals = token_contract.functions.decimals().call()
    amount_in_wei = int(token_amount * (10 ** decimals))

    # Token balance before
    balance_before = token_contract.functions.balanceOf(
        sender_address
    ).call()

    print(f"Token Balance (Before): {balance_before / (10 ** decimals)}")

    nonce = web3.eth.get_transaction_count(sender_address)

    txn = token_contract.functions.transfer(
        web3.to_checksum_address(receiver_address),
        amount_in_wei
    ).build_transaction({
        "chainId": CHAIN_ID,
        "gas": 100000,
        "gasPrice": web3.to_wei("10", "gwei"),
        "nonce": nonce
    })

    signed_txn = web3.eth.account.sign_transaction(txn, private_key)
    tx_hash = web3.eth.send_raw_transaction(signed_txn.raw_transaction) 

    print(f"Token transfer tx sent: {tx_hash.hex()}")
    print("Waiting for confirmation...")

    receipt = web3.eth.wait_for_transaction_receipt(tx_hash)

    # Token balance after
    balance_after = token_contract.functions.balanceOf(sender_address).call()

    print("\n====== Token Transfer Receipt ======")
    print("Status:", "Success" if receipt.status == 1 else "Failed")
    print("Gas Used:", receipt.gasUsed)
    print(f"Token Balance (After): {balance_after / (10 ** decimals)}")
    print("===================================\n")

    return receipt


if __name__ == "__main__":
    send_bep20_token(
        PRIVATE_KEY,
        SENDER_ADDRESS,
        RECEIVER_ADDRESS,
        TOKEN_CONTRACT,
        TOKEN_AMOUNT
    )
