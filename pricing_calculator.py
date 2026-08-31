class PriceCalculator:
    """Calculates product pricing tiers based on company discount rules."""
    
    COMPANIES = {
        "A": {"Keyboard": 500, "Mouse": 300, "Hard Disk": 5000, "RAM": 4000},
        "B": {"Mother Board": 12000, "IC": 200, "Hard Disk": 5000}
    }

    def __init__(self, company, supplier=None, is_special_day=False):
        self.company = company.upper()
        self.supplier = supplier.upper() if supplier else None
        self.is_special_day = is_special_day
        self.products = self._resolve_products()

    def _resolve_products(self):
        """Determines product dictionary based on selected company/supplier."""
        if self.company in ["A", "B"]:
            return self.COMPANIES[self.company]
        elif self.company == "C" and self.supplier in ["A", "B"]:
            return self.COMPANIES[self.supplier]
        else:
            raise ValueError("Invalid company or supplier selection.")

    def calculate_prices(self):
        """Calculates mp, sp, dp, and special_sp for all products."""
        results = []
        # Companies A and B give 20% off (0.80), Company C gives 15% off (0.85)
        discount_rate = 0.80 if self.company in ["A", "B"] else 0.85

        print(f"\n--- Pricing Report for Company {self.company} ---")
        for product, mp in self.products.items():
            sp = mp * 2.5
            dp = sp * discount_rate
            
            if self.is_special_day:
                special_sp = sp * 0.5
                print(f"Product: {product} | MP: {mp} | DP: {dp:.2f} | SP: {sp:.2f} | Special SP: {special_sp:.2f}")
                results.append([product, mp, dp, sp, special_sp])
            else:
                print(f"Product: {product} | MP: {mp} | DP: {dp:.2f} | SP: {sp:.2f}")
                results.append([product, mp, dp, sp])

        return results


# --- Interactive Program Runner ---
if __name__ == "__main__":
    company_input = input("Enter company (A/B/C): ").strip().upper()
    
    supplier_input = None
    if company_input == "C":
        supplier_input = input("Enter supplier for C (A/B): ").strip().upper()

    special_day_input = input("Special day or not (yes/no): ").strip().lower() == "yes"

    try:
        calculator = PriceCalculator(
            company=company_input, 
            supplier=supplier_input, 
            is_special_day=special_day_input
        )
        pricing_data = calculator.calculate_prices()
    except ValueError as e:
        print(f"⚠️ Error: {e}")
