"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
"""
import re


def generate_invoice(receipt_string: str) -> str:

    invoice_message = (f"VAT RECEIPT\n\n")
    reciept_line_by_line = receipt_string.split("\n")
    total_price = 0
    total_price_no_vat = 0

    for line in reciept_line_by_line:

        if line[:6] == "Total:":
            break

        item = line[:line.find(" ")]
        item_dups = int((re.search(r"\d+", line)).group())
        price = float((re.search(r"\d+\.\d+", line)).group())
        current_price_no_vat = (price * 0.8)

        total_price += float(price)
        total_price_no_vat += current_price_no_vat

        invoice_message += (f"{item} x {item_dups} - £{current_price_no_vat:.2f}\n")

    invoice_message += (
        f"\nTotal: £{total_price_no_vat:.2f}\nVAT: £{(total_price - total_price_no_vat):.2f}\nTotal inc VAT: £{total_price:.2f}")

    return invoice_message


if __name__ == "__main__":
    receipt_string = """Bread x 2 - £3.60
Milk x 1 - £0.80
Butter x 1 - £1.20
Total: £5.60"""
    print(generate_invoice(receipt_string))
