import csv
import io

from eth_account import Account
from app.models.wallet_model import GenerateRequest


def generate_wallet(params: GenerateRequest) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["address", "private_key"])

    for _ in range(params.count):
        account = Account.create()
        key = account.key.hex()

        if params.add_prefix:
            key = f"0x{key}"

        writer.writerow([account.address, key])

    return output.getvalue()