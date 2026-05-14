import pandas as pd
import numpy as np

def convert_to_omop_cdm(input_file):
    print(f"--- Nexus OMOP ETL Pipeline: Reading {input_file} ---\n")
    df = pd.read_csv(input_file)
    
    # ---------------------------------------------------------
    # 1. PERSON Table
    # ---------------------------------------------------------
    print("Generating PERSON table...")
    # Extract numeric ID from Subject_ID (e.g., 'SUBJ_0001' -> 1)
    person_ids = df['Subject_ID'].str.extract(r'(\d+)').astype(int)[0]
    
    person_df = pd.DataFrame({
        'person_id': person_ids,
        # OMOP Standard Gender Concepts: 8507 (Male), 8532 (Female)
        'gender_concept_id': np.where(df['Sex'] == 'M', 8507, 8532),
        # Calculate year of birth assuming current index year is 2025
        'year_of_birth': 2025 - df['Age'],
        'person_source_value': df['Subject_ID'],
        'gender_source_value': df['Sex']
    }).drop_duplicates(subset=['person_id'])

    # ---------------------------------------------------------
    # 2. VISIT_OCCURRENCE Table
    # ---------------------------------------------------------
    print("Generating VISIT_OCCURRENCE table...")
    visit_df = pd.DataFrame({
        'visit_occurrence_id': range(1, len(df) + 1),
        'person_id': person_ids,
        # OMOP Concept 9202: Outpatient Visit
        'visit_concept_id': 9202, 
        'visit_start_date': pd.to_datetime(df['ICF_Date']).dt.date,
        'visit_end_date': pd.to_datetime(df['ICF_Date']).dt.date,
        'visit_source_value': 'Baseline/ICF'
    })

    # ---------------------------------------------------------
    # 3. CONDITION_OCCURRENCE Table
    # ---------------------------------------------------------
    print("Generating CONDITION_OCCURRENCE table...")
    # Filter only rows that actually have an AE
    ae_df = df[df['AE_Onset_Date'].notna()].copy()
    
    condition_df = pd.DataFrame({
        'condition_occurrence_id': range(1, len(ae_df) + 1),
        'person_id': ae_df['Subject_ID'].str.extract(r'(\d+)').astype(int)[0],
        # 0 is the concept for "Unmapped/Unknown Condition" 
        # In a real scenario, this would map to specific MedDRA/SNOMED codes
        'condition_concept_id': 0, 
        'condition_start_date': pd.to_datetime(ae_df['AE_Onset_Date']).dt.date,
        'condition_source_value': 'Adverse Event'
    })

    # ---------------------------------------------------------
    # 4. MEASUREMENT Table (Vitals)
    # ---------------------------------------------------------
    print("Generating MEASUREMENT table (Heart Rate & Systolic BP)...")
    
    # Melt the dataframe to handle multiple measurements per subject cleanly
    hr_df = df[['Subject_ID', 'ICF_Date', 'Heart_Rate']].copy()
    hr_df['measurement_concept_id'] = 3027018 # OMOP Concept for Heart Rate
    hr_df.rename(columns={'Heart_Rate': 'value_as_number'}, inplace=True)

    bp_df = df[['Subject_ID', 'ICF_Date', 'Systolic_BP']].copy()
    bp_df['measurement_concept_id'] = 3004249 # OMOP Concept for Systolic BP
    bp_df.rename(columns={'Systolic_BP': 'value_as_number'}, inplace=True)

    # Combine measurements
    measurements_combined = pd.concat([hr_df, bp_df], ignore_index=True)
    
    measurement_df = pd.DataFrame({
        'measurement_id': range(1, len(measurements_combined) + 1),
        'person_id': measurements_combined['Subject_ID'].str.extract(r'(\d+)').astype(int)[0],
        'measurement_concept_id': measurements_combined['measurement_concept_id'],
        'measurement_date': pd.to_datetime(measurements_combined['ICF_Date']).dt.date,
        'value_as_number': measurements_combined['value_as_number']
    })

    # ---------------------------------------------------------
    # Export Tables
    # ---------------------------------------------------------
    person_df.to_csv("omop_PERSON.csv", index=False)
    visit_df.to_csv("omop_VISIT_OCCURRENCE.csv", index=False)
    condition_df.to_csv("omop_CONDITION_OCCURRENCE.csv", index=False)
    measurement_df.to_csv("omop_MEASUREMENT.csv", index=False)
    
    print("\n--- OMOP Transformation Complete ---")
    print("Generated: omop_PERSON.csv, omop_VISIT_OCCURRENCE.csv, omop_CONDITION_OCCURRENCE.csv, omop_MEASUREMENT.csv")

if __name__ == "__main__":
    # Ensure you are running this on a clean dataset, or the anomalies will map over.
    convert_to_omop_cdm("dummy_clinical_data.csv")