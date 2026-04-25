import pandas as pd
import io

def assess_dataset(filepath):
    df = pd.read_csv(filepath)
    
    # Capture df.info() output
    buffer = io.StringIO()
    df.info(buf=buffer)
    info_str = buffer.getvalue()
    
    summary = {
        "head": df.head().to_string(),
        "info": info_str,
        "describe": df.describe().to_string(),
        "missing_values": df.isnull().sum().to_string(),
        "class_counts": df['Class'].value_counts().to_string() if 'Class' in df.columns else "No 'Class' column found"
    }
    
    with open('assessment_report.txt', 'w') as f:
        f.write("--- INFO ---\n")
        f.write(summary['info'])
        f.write("\n--- HEAD ---\n")
        f.write(summary['head'])
        f.write("\n--- DESCRIBE ---\n")
        f.write(summary['describe'])
        f.write("\n--- MISSING VALUES ---\n")
        f.write(summary['missing_values'])
        f.write("\n--- CLASS COUNTS ---\n")
        f.write(summary['class_counts'])

if __name__ == "__main__":
    assess_dataset('creditcard.csv')
