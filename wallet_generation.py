from bip_utils import Bip39MnemonicGenerator,Bip39SeedGenerator,Bip44,Bip44Coins,Bip44Changes


def generate_wallet():
    # Generate 12-word mnemonic (BIP39)
    mnemonic = Bip39MnemonicGenerator().FromWordsNumber(12)

    # Generate seed from mnemonic
    seed_bytes = Bip39SeedGenerator(mnemonic).Generate()

    # Create BIP44 wallet for Ethereum (BSC compatible)
    bip44_wallet = Bip44.FromSeed(seed_bytes, Bip44Coins.ETHEREUM)

    # Derive account: m/44'/60'/0'/0/0
    account = (
        bip44_wallet
        .Purpose()
        .Coin()
        .Account(0)
        .Change(Bip44Changes.CHAIN_EXT)
        .AddressIndex(0)
    )

    # Extract keys & address
    private_key = account.PrivateKey().Raw().ToHex()
    public_key = account.PublicKey().RawCompressed().ToHex()
    address = account.PublicKey().ToAddress()

    # Output
    print("\n====== BSC Wallet Generated ======\n")
    print("Mnemonic Phrase:\n", mnemonic)
    print("\nPrivate Key:\n", private_key)
    print("\nPublic Key:\n", public_key)
    print("\nBSC Testnet Address:\n", address)
    print("\n=================================\n")

    return {
        "mnemonic": str(mnemonic),
        "private_key": private_key,
        "public_key": public_key,
        "address": address
    }


if __name__ == "__main__":
    generate_wallet()
