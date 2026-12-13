import pandas as pd
import os
import logging
from datetime import datetime

logging.basicConfig(
    filename="cleaning.log",
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

print(os.getcwd())
print(os.listdir())
filename = input("Enter CSV filename: ")
try:
    df = pd.read_csv(filename,sep="\t")


    required_columns = ["Name", "Age", "City", "Email"]

    if not all(column in df.columns for column in required_columns):
         raise ValueError("CSV is missing required columns!")



    output_file = input("Enter output filenaeme:").strip()
    if not output_file.endswith(".xlsx"):
            output_file += ".xlsx"
    logging.info("CSV file loaded successfully")

    print(df.columns.tolist())
    before = len(df)

    print(df.isna().sum())

    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
    # Count and remove duplicates
    duplicates_count = df.duplicated().sum()
    df = df.drop_duplicates()

    #Count and remove missing emails
    missing_email_count = df["Email"].isna().sum()
   

    df = df.dropna(subset=["Email"])

    logging.info("Duplicate and missing Email rows removed")

    #Reset index
    df = df.reset_index(drop=True)


    #Count final rows
    after = len(df)

    if before > 0:
         removed_percentage = ((before - after) / before) * 100
    else:
         removed_percentage = 0
    
    print("\n -------CLEANING REPORT -------")
 

    
    if os.path.exists(output_file):
         print("File already exists!")
    else:
         df.to_excel(output_file, index = False)
         print("Excel file saved successfully!")
         print("File loaded and cleaned successfully!")
    
    logging.info("Cleaned Excel file saved successfully!")


    print(f"Original rows: {before}")
    print(f"Duplicate rows removed: {duplicates_count}")
    print(f"Missing emails removed: {missing_email_count}")
    print(f"Final rows: {after}")
    print(f"Rows removed: {removed_percentage:.2f}%")
    print("Processed on:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
except pd.errors.EmptyDataError:
    logging.warning("CSV file is empty")
    print("File is empty")

except ValueError as e:
     print("Invalid CSV:", e)
except FileNotFoundError as e:
    logging.error("CSV file not found")
    print("ERROR DETIALS:", e)



finally:
    print("Program finished.")



