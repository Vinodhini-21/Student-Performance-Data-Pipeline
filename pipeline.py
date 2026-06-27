import pandas as pd

def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    return "F"

def main():
    input_file = "data/StudentsPerformance.csv"
    output_file = "data/cleaned_students.csv"
    try:
        print("Loading dataset...")
        df = pd.read_csv(input_file)
        print(f"Loaded {len(df)} rows and {len(df.columns)} columns.")
        df = df.drop_duplicates().dropna()
        df["Average Score"] = (
            df["math score"] + df["reading score"] + df["writing score"]
        ) / 3
        df["Grade"] = df["Average Score"].apply(calculate_grade)
        df.to_csv(output_file, index=False)
        print("Pipeline completed successfully!")
        print(df.head())
    except FileNotFoundError:
        print(f"Input file not found: {input_file}")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
