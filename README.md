# DataWorkflow

## Automated Ranking Workflow

This repository includes an automated data analysis workflow that processes survey data deterministically.

**Methodology:**
- **Input Data:** The script reads `Grad Program Exit Survey Data 2024.xlsx` located in the `data/` folder.
- **Column Selection:** The analysis is strictly focused on columns L through S (indices 11-18), which correspond to the program ranking questions.
- **Data Cleaning:**
    - The first row is used as the header.
    - Program names are extracted from the full question text in the first data row.
    - Metadata rows (question text and ImportId) are removed.
    - Ratings are converted to numeric values, handling non-numeric entries by coercion to NaN.
    - Missing responses are handled by dropping rows with no data in the rating column.
- **Analysis:**
    - Data is transformed from wide to long format.
    - Mean ratings are calculated for each program.
    - Programs are ranked from highest to lowest mean rating.
- **Visualization:** A horizontal bar chart is generated showing the rankings, with program names wrapped for readability.
- **Outputs:** The results are saved as `outputs/ranked_data.csv` and `outputs/program_rankings.png`.

**Automation:**
- A GitHub Actions workflow (`.github/workflows/main.yml`) is triggered on every push to the `main` branch.
- The workflow sets up the Python environment, installs dependencies from `requirements.txt`, runs the analysis script, and automatically commits and pushes any updates to the `outputs/` folder back to the repository. This ensures the results are always current.
