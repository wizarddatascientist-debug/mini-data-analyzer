from analyzer.reader import read_csv
from analyzer.stats import descriptive_stats
from analyzer.filters import filter_by_condition
from analyzer.charts import plot_column
from analyzer.report import generate_report

def main():
    data = read_csv("data/students.csv")

    if not data:
        return

    while True:
        print("\n--- Mini Data Analyzer ---")
        print("1) نمایش تحلیل آماری")
        print("2) فیلتر بر اساس شرط")
        print("3) رسم نمودار یک ستون")
        print("4) تولید گزارش PDF")
        print("5) خروج")

        choice = input("انتخاب کن: ")

        if choice == "1":
            stats = descriptive_stats(data)
            for col, s in stats.items():
                print(f"\n[{col}]")
                for k, v in s.items():
                    print(f"{k}: {v}")

        elif choice == "2":
            column = input("نام ستون: ")
            threshold = float(input("حداقل مقدار: "))
            filtered = filter_by_condition(data, column, threshold)
            for row in filtered:
                print(row)

        elif choice == "3":
            column = input("نام ستون: ")
            plot_column(data, column)
            print(f"نمودار ذخیره شد: {column}_chart.png")

        elif choice == "4":
            stats = descriptive_stats(data)
            generate_report(stats)
            print("PDF گزارش تولید شد: report.pdf")

        elif choice == "5":
            print("خروج...")
            break

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
