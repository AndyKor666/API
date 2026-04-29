class CurrencyController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.view.convert_btn.config(command=self.handle_convert)

    def handle_convert(self):
        amount_raw = self.view.amount_entry.get()
        target_ccy = self.view.currency_var.get()

        if not amount_raw.replace('.', '', 1).isdigit():
            self.view.update_result("Error: Enter a valid number", "red")
            return

        rates = self.model.get_rates()
        if not rates:
            self.view.update_result("Error: Connection failed", "red")
            return

        rate_data = next((item for item in rates if item['ccy'] == target_ccy), None)

        if rate_data:
            sale_price = float(rate_data['sale'])
            result = float(amount_raw) / sale_price

            self.view.update_result(f"You get: {result:.2f} {target_ccy}", "green")

            self.model.log_transaction(target_ccy, amount_raw, result)
        else:
            self.view.update_result("Error: Rate not found", "red")