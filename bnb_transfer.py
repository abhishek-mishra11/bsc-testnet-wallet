from web3 import Web3
from dotenv import load_dotenv
import os

load_dotenv()

PRIVATE_KEY = os.getenv("PRIVATE_KEY")
SENDER_ADDRESS = os.getenv("SENDER_ADDRESS")
RECEIVER_ADDRESS = os.getenv("RECEIVER_ADDRESS")
TOKEN_CONTRACT = os.getenv("TOKEN_CONTRACT")
AMOUNT_BNB = float(os.getenv("AMOUNT_BNB"))

BSC_TESTNET_RPC = "https://data-seed-prebsc-1-s1.binance.org:8545/"
CHAIN_ID = 97



def connect_web3():
    web3 = Web3(Web3.HTTPProvider(BSC_TESTNET_RPC))
    if not web3.is_connected():
        raise Exception("Unable to connect to BSC Testnet")
    return web3

def send_bnb(private_key, sender_address, receiver_address, amount_bnb):
    web3 = connect_web3()
    value = web3.to_wei(amount_bnb, 'ether')

    balance = web3.eth.get_balance(sender_address)
    print(f"Sender Balance: {web3.from_wei(balance, 'ether')} BNB")

    gas_limit = 21000
    gas_price = web3.to_wei("10", "gwei")
    if balance < value + gas_limit * gas_price:
        max_sendable = balance - gas_limit * gas_price
        if max_sendable <= 0:
            raise Exception("Insufficient BNB balance")
        print(f"Adjusted amount to send: {web3.from_wei(max_sendable, 'ether')} BNB")
        value = max_sendable

    nonce = web3.eth.get_transaction_count(sender_address)
    tx = {
        "nonce": nonce,
        "to": receiver_address,
        "value": value,
        "gas": gas_limit,
        "gasPrice": gas_price,
        "chainId": CHAIN_ID
    }

    signed_tx = web3.eth.account.sign_transaction(tx, private_key)
    tx_hash = web3.eth.send_raw_transaction(signed_tx.rawTransaction)
    print("Transaction sent! Hash:", tx_hash.hex())

    receipt = web3.eth.wait_for_transaction_receipt(tx_hash)
    print("Transaction status:", "Success" if receipt.status == 1 else "Failed")
    return receipt

if __name__ == "__main__":
    send_bnb(PRIVATE_KEY, SENDER_ADDRESS, RECEIVER_ADDRESS, AMOUNT_BNB)
