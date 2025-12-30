single_filing = [(8350, 0.10), (33950, 0.15), (82250, 0.25), (171550, 0.28), (372950, 0.33), (float("inf"), 0.35)]
married_filing_jointly = [(16700, 0.10),(67900, 0.15), (137050, 0.25), (208850, 0.28), (372950, 0.33), (float("inf"), 0.35)]
married_filing_separately = [(8350, 0.10), (33950, 0.15), (68525, 0.25), (104425, 0.28), (186475, 0.33), (float("inf"), 0.35)]
head_of_household = [(11950, 0.10), (45500, 0.15), (117450, 0.25), (190200, 0.28), (372950, 0.33), (float("inf"), 0.35)]


tax_tables = {
    0: single_filing,
    1: married_filing_jointly,
    2: married_filing_separately,
    3: head_of_household
}


def main():
    while True:
            try:
                filing_status = int(input("Enter filing status (0 = single filers, 1 = married filing jointly or qualified widow(er), 2 = married filing separately, 3 = head of household) : "))
                if filing_status in (0, 1, 2, 3):
                    break
                else:
                     print("Please enter only 0, 1, 2 and 3")
            except ValueError:
                print("Invalid input. Numbers only")
            
    while True:
        try:
            taxable_income = float(input("Enter your taxable income: "))
            if taxable_income > 0:
                    break
            else:
                print("Income cannot be negative or 0")
        except ValueError:
                print("Invalid input. Numbers only.")

    calculate_income_tax(filing_status=filing_status, taxable_income=taxable_income)


def calculate_income_tax(filing_status, taxable_income):
    try:
        income_bracket = tax_tables[filing_status]

        total_tax = 0
        previous_limit = 0
        

        for limit, rate in income_bracket:
            if taxable_income > limit:
                taxable_amount = limit - previous_limit
            else:
                taxable_amount = taxable_income - previous_limit

            tax = taxable_amount * rate

            total_tax += tax

            if taxable_income <= limit:
                break

            previous_limit = limit
        
        print(f"Your Personal Tax Income Is ${total_tax}")
        
    except Exception as e:
        print(f"An error occured while calculating income tax: {e}")

if __name__ == "__main__":
    main()