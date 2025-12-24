# BSC Testnet Wallet & Token Transfer

## Setup

1. Clone repository
2. Create `.env` file with keys/addresses
3. Install dependencies:
```bash
pip install -r requirements.txt

Files & Usage
1. wallet_generation.py

Purpose: Generate a new BSC Testnet wallet.
Usage:

python wallet_generation.py

..............

2. bnb_transfer.py

Purpose: Send BNB from sender wallet to receiver wallet.
Usage:

python bnb_transfer.py

...............

3. token_transfer.py

Purpose: Send BEP20 tokens (e.g., BUSD) on BSC Testnet.
Usage:

python token_transfer.py

Dependencies include:

web3

python-dotenv

bip-utils
