# ⛺ Campsite Finder

A Python-based campsite search utility that finds available campsites on **Recreation.gov** (using `camply`) and exports them to a styled, highly filterable Excel spreadsheet (`campsite_matches.xlsx`).

---

## 📋 Features

- **Automated Searching**: Leverages the power of `camply` to query availability for all campgrounds in a specific state.
- **Permitted Equipment Details**: Extracts details of allowed equipment (such as RVs, trailers, tents) along with their maximum lengths.
- **Elegant Excel Exports**: Generates a professional, navy-themed Excel spreadsheet with:
  - Frozen headers for easy scrolling.
  - Auto-adjusted column widths (with extra safety margins for dropdown filters).
  - Explicit column data types (e.g. Booking Dates formatted as Excel-grouped dates).
  - Centered text alignments for IDs, statuses, and boolean fields.
  - Built-in AutoFilters on all columns to easily filter by campground name, equipment size, pets/campfire rules, and booking date.

---

## 🛠️ Project Structure

- `fetch_availables.py`: Queries Recreation.gov for campground availability based on your parameters. Serializes raw results to `matches.txt`.
- `convert_to_excel.py`: Reads the raw matches data, processes amenities and equipment sizes, and outputs a formatted spreadsheet.
- `requirements.txt`: Lists all Python dependency packages.
- `.gitignore`: Configured to keep local data like `matches.txt` and `campsite_matches.xlsx` out of source control.

---

## 🚀 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <your-github-repo-url>
   cd "Campsite finder"
   ```

2. **Create and activate a virtual environment**:
   ```bash
   # Create a virtual environment
   python3 -m venv .venv

   # Activate on macOS/Linux:
   source .venv/bin/activate

   # Activate on Windows (cmd):
   .venv\Scripts\activate.bat
   # Activate on Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   ```

3. **Install the required packages**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 📖 How to Run

You can run this project in two ways: **directly on GitHub (via GitHub Actions)** or **locally on your machine**.

---

### Method A: Run on GitHub (No Local Setup Required)

If you host this project in a private or public GitHub repository, you can trigger searches directly from the GitHub website:

1. Navigate to your repository on **GitHub**.
2. Click on the **Actions** tab at the top.
3. Select the workflow **"⛺ Find & Export Campsites"** from the left sidebar.
4. Click the **Run workflow** dropdown button on the right.
5. Fill out the search parameters:
   - **State**: e.g., `WA`, `CA`, `CO`, etc.
   - **Start Date**: Use `YYYY-MM-DD` format (e.g., `2026-06-19`).
   - **End Date**: Use `YYYY-MM-DD` format (e.g., `2026-06-21`).
   - **Nights**: The number of consecutive nights to search.
6. Click the green **Run workflow** button.
7. Once the run completes, click on the run summary to see the **Artifacts** section at the bottom. Click `campsite-availability-...` to download your generated `campsite_matches.xlsx` spreadsheet!

---

### Method B: Run Locally

#### Step 1: Configure Your Search Parameters
You can configure the search parameters either by setting environment variables in your terminal, or by editing the default values directly in [fetch_availables.py].

* **Using Environment Variables** (recommended):
  ```bash
  export CAMPSITE_STATE="WA"
  export CAMPSITE_START_DATE="2026-06-19"
  export CAMPSITE_END_DATE="2026-06-21"
  export CAMPSITE_NIGHTS="1"
  ```
  *(On Windows PowerShell, use `$env:CAMPSITE_STATE="WA"`, etc.)*

* **Or, by modifying the defaults in [fetch_availables.py]**:
  ```python
  state = os.environ.get("CAMPSITE_STATE", "WA")
  start_date_str = os.environ.get("CAMPSITE_START_DATE", "2026-06-19")
  end_date_str = os.environ.get("CAMPSITE_END_DATE", "2026-06-21")
  nights = int(os.environ.get("CAMPSITE_NIGHTS", "1"))
  ```

#### Step 2: Fetch Campsite Availability
Run the script to fetch matches and save them to `matches.txt`:
```bash
python fetch_availables.py
```
*Note: This will perform an API search. Depending on the size of the state and search window, this may take a few moments.*

#### Step 3: Export & Format as Excel
Run the converter script to parse the raw data and produce the spreadsheet:
```bash
python convert_to_excel.py
```
This generates a file named `campsite_matches.xlsx` in the root directory.

---

## 📊 Using the Excel Output

Open `campsite_matches.xlsx` in Microsoft Excel, Google Sheets, or Apple Numbers to filter and browse your options:

1. **Sort by Date / Name**: Columns are pre-sorted by `Facility Name`, `Site Name`, and then `Booking Date`.
2. **Filter by Equipment**: Click the dropdown in the **Permitted Equipment** column to filter for campgrounds that allow RVs, trailers, or specific length limits.
3. **Filter by Amenities**: Check or uncheck filters on **Campfire Allowed**, **Pets Allowed**, **Water Hookup**, or **Electric Hookup** to quickly narrow down to preferred campsites.

