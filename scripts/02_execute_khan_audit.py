import pandas as pd
from datetime import datetime

def run_nexus_audit(file_path):
    print(f"--- Nexus Clinical & RWD Auditor: Processing {file_path} ---\n")
    df = pd.read_csv(file_path)
    
    # Convert date columns to datetime objects
    df['ICF_Date'] = pd.to_datetime(df['ICF_Date'])
    df['AE_Onset_Date'] = pd.to_datetime(df['AE_Onset_Date'])
    current_date = datetime.now()

    audit_findings = []

    # 1. KHAN FRAMEWORK: Plausibility (Temporal & Atemporal)
    for index, row in df.iterrows():
        # Temporal Inconsistency: AE before Informed Consent
        if pd.notna(row['ICF_Date']) and pd.notna(row['AE_Onset_Date']):
            if row['AE_Onset_Date'] < row['ICF_Date']:
                audit_findings.append({
                    'Subject ID': row['Subject_ID'],
                    'Domain/Field': 'Adverse Events (AE)',
                    'Identified Discrepancy': 'AE Onset Date is prior to ICF Date.',
                    'Suggested Clinical Query': 'Confirm timeline. AE cannot precede consent unless pre-existing.'
                })
        
        # Temporal Inconsistency: Future Dates
        if row['AE_Onset_Date'] > current_date:
            audit_findings.append({
                'Subject ID': row['Subject_ID'],
                'Domain/Field': 'Adverse Events (AE)',
                'Identified Discrepancy': f"Future AE Onset Date: {row['AE_Onset_Date'].date()}.",
                'Suggested Clinical Query': 'Date projects into the future. Correct chronological anomaly.'
            })

        # Atemporal Inconsistency: Impossible Vitals
        if row['Heart_Rate'] < 30 or row['Heart_Rate'] > 250:
             audit_findings.append({
                'Subject ID': row['Subject_ID'],
                'Domain/Field': 'Vitals (VS)',
                'Identified Discrepancy': f"Implausible Heart Rate: {row['Heart_Rate']} bpm.",
                'Suggested Clinical Query': 'Value out of biological range. Review source documents.'
            })

    # 2. KHAN FRAMEWORK: Completeness
    print("--- RWD Quality Assessment: Completeness ---")
    missing_data = df.isnull().sum()
    print(missing_data[missing_data > 0].to_string() if not missing_data[missing_data > 0].empty else "100% Completeness achieved across all core domains.\n")

    # Output Audit Findings
    findings_df = pd.DataFrame(audit_findings)
    print(f"--- Audit Findings Table ({len(findings_df)} anomalies detected) ---")
    if not findings_df.empty:
        print(findings_df.head(10).to_markdown(index=False))
        print(f"\n...and {len(findings_df) - 10} more. Exporting full log to 'nexus_audit_log.csv'.")
        findings_df.to_csv('nexus_audit_log.csv', index=False)
    else:
        print("No discrepancies found.")

if __name__ == "__main__":
    run_nexus_audit("dummy_clinical_data.csv")