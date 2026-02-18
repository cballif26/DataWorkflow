import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import textwrap
import os

def main():
    # Define file paths
    input_file = 'data/Grad Program Exit Survey Data 2024.xlsx'
    output_dir = 'outputs'
    output_csv = os.path.join(output_dir, 'ranked_data.csv')
    output_png = os.path.join(output_dir, 'program_rankings.png')

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    print(f"Reading data from {input_file}...")
    # Read the data, specific columns L through S (index 11 to 18)
    try:
        # Read with header=0 to get column names (Q35_1 etc)
        df = pd.read_excel(input_file, usecols="L:S")
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return

    # Extract program names from the first row of data (which contains the full text)
    # The structure is: header (row 0), metadata (row 1), metadata (row 2), data (row 3...) in Excel index.
    # Pandas read_excel(header=0) makes row 0 the header.
    # So df.iloc[0] is Excel row 1 ("Please place...").

    program_names = {}
    for col in df.columns:
        # Get the text from the first row
        question_text = str(df.iloc[0][col])
        # Parse " - Program Name"
        if " - " in question_text:
            program_name = question_text.split(" - ")[-1].strip()
        else:
            program_name = col
        program_names[col] = program_name

    # Remove the metadata rows (first 2 rows of the dataframe)
    df_clean = df.iloc[2:].copy()

    # Convert to numeric
    for col in df_clean.columns:
        df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')

    # Calculate total sample size (number of respondents who answered at least one question in this section)
    sample_size = df_clean.dropna(how='all').shape[0]
    print(f"Total sample size (N): {sample_size}")

    # Melt
    df_melted = df_clean.melt(var_name='Program Code', value_name='Student Rating')

    # Map names
    df_melted['Course or Program Name'] = df_melted['Program Code'].map(program_names)

    # Drop missing ratings
    df_melted = df_melted.dropna(subset=['Student Rating'])

    # Calculate mean rating per program
    rankings = df_melted.groupby('Course or Program Name')['Student Rating'].mean().reset_index()

    # Sort from highest to lowest mean rating
    rankings = rankings.sort_values(by='Student Rating', ascending=False)

    # Save to CSV
    rankings.to_csv(output_csv, index=False)
    print(f"Ranked data saved to {output_csv}")

    # Visualization
    plt.figure(figsize=(10, 8))

    # Wrap program names for the chart
    rankings['Wrapped Name'] = rankings['Course or Program Name'].apply(lambda x: textwrap.fill(x, 50))

    # Create horizontal bar chart
    # order=rankings['Wrapped Name'] ensures the plot follows the sorted order (highest to lowest)
    sns.barplot(x='Student Rating', y='Wrapped Name', data=rankings,
                order=rankings['Wrapped Name'], color='skyblue')

    plt.xlabel('Mean Rating')
    plt.ylabel('Course or Program Name')
    plt.title(f'Program Rankings by Mean Student Rating (N={sample_size})')

    plt.tight_layout()

    # Save chart
    plt.savefig(output_png)
    print(f"Chart saved to {output_png}")

if __name__ == "__main__":
    main()
