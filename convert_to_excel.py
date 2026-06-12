import json
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter

def convert_matches_to_excel(json_path="matches.txt", excel_path="campsite_matches.xlsx"):
    print("📖 Reading matches.txt...")
    # Load JSON
    with open(json_path, "r") as f:
        data = json.load(f)
        
    rows = []
    for site in data:
        # Extract main fields
        row = {
            "Campsite ID": site.get("campsite_id"),
            "Facility Name": site.get("facility_name"),
            "Site Name": site.get("campsite_site_name"),
            "Loop Name": site.get("campsite_loop_name"),
            "Campsite Type": site.get("campsite_type"),
            "Booking Date": site.get("booking_date"),
            "Nights": site.get("booking_nights"),
            "Recreation Area": site.get("recreation_area"),
            "Booking URL": site.get("booking_url"),
            "Campsite Use Type": site.get("campsite_use_type")
        }
        
        # Flatten campsite attributes
        attrs = site.get("campsite_attributes") or []
        amenities = {attr.get("attribute_name"): attr.get("attribute_value") for attr in attrs}
        
        # Pull key amenities into columns
        row["Campfire Allowed"] = amenities.get("Campfire Allowed", "Check Details")
        row["Pets Allowed"] = amenities.get("Pets Allowed", "Check Details")
        row["Max Num of People"] = amenities.get("Max Num of People", "Check Details")
        row["Max Num of Vehicles"] = amenities.get("Max Num of Vehicles", "Check Details")
        row["Shade"] = amenities.get("Shade", "Check Details")
        row["Proximity to Water"] = amenities.get("Proximity to Water", "Check Details")
        row["Water Hookup"] = amenities.get("Water Hookup", "Check Details")
        row["Electric Hookup"] = amenities.get("Electric Hookup", amenities.get("Electricity Hookup", "Check Details"))
        row["Driveway Surface"] = amenities.get("Driveway Surface", "Check Details")
        row["Driveway Length"] = amenities.get("Driveway Length", "Check Details")
        
        # Pull permitted equipment details
        permitted_equip = []
        for eq in (site.get("permitted_equipment") or []):
            name = eq.get("equipment_name", "")
            length = eq.get("max_length")
            if length is not None and length > 0:
                len_str = f"{int(length)}" if length == int(length) else f"{length}"
                permitted_equip.append(f"{name} ({len_str}ft)")
            else:
                permitted_equip.append(name)
        row["Permitted Equipment"] = ", ".join(permitted_equip) if permitted_equip else "None"
        
        rows.append(row)
        
    df = pd.DataFrame(rows)
    
    if df.empty:
        print("⚠️ No campsite matches found to write.")
        return
        
    # Convert date string to a proper Date type for Excel date-grouping filters
    df["Booking Date"] = pd.to_datetime(df["Booking Date"]).dt.date
    
    # Sort by Facility Name, then Site Name, then Date for easier browsing
    df = df.sort_values(by=["Facility Name", "Site Name", "Booking Date"])
        
    # Write to Excel
    print(f"💾 Writing raw data to {excel_path}...")
    df.to_excel(excel_path, index=False, sheet_name="Campsite Availability")
    
    # Open sheet with openpyxl to apply autofilter and styles
    wb = load_workbook(excel_path)
    ws = wb.active
    
    # 1. Enable Autofilter for all columns
    ws.auto_filter.ref = ws.dimensions
    
    # 2. Freeze the header row so it stays visible while scrolling
    ws.freeze_panes = "A2"
    
    # 3. Format header row (styled navy blue background, bold white text)
    header_fill = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid") # Elegant Navy Blue
    header_font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
    center_align = Alignment(horizontal="center", vertical="center")
    left_align = Alignment(horizontal="left", vertical="center")
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center_align
        
    # Set cell alignment and font for readability
    data_font = Font(name="Segoe UI", size=10)
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
        for cell in row:
            cell.font = data_font
            col_name = ws.cell(row=1, column=cell.column).value
            
            # Format and align dates specifically
            if col_name == "Booking Date":
                cell.number_format = "YYYY-MM-DD"
                cell.alignment = center_align
            # Center align numbers, URLs, and short statuses
            elif col_name in ["Campsite ID", "Site Name", "Nights", "Campfire Allowed", "Pets Allowed", "Max Num of People", "Max Num of Vehicles", "Water Hookup", "Electric Hookup"]:
                cell.alignment = center_align
            else:
                cell.alignment = left_align
                
    # 4. Auto-fit columns with safety margin for filter dropdown arrows
    for col in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            val = str(cell.value or '')
            if cell.row == 1:
                # Add buffer for dropdown arrow
                max_len = max(max_len, len(val) + 4)
            else:
                max_len = max(max_len, len(val))
        ws.column_dimensions[col_letter].width = max(max_len + 3, 11)
        
    wb.save(excel_path)
    print(f"✨ Excel file '{excel_path}' created successfully with autofilters, frozen headers, and formatting!")

if __name__ == "__main__":
    convert_matches_to_excel()
