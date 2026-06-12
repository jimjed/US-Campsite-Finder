import os
from datetime import datetime
import logging
from typing import List
from camply.providers import RecreationDotGov
from camply.containers import AvailableCampsite, SearchWindow
from camply.search import SearchRecreationDotGov

logging.basicConfig(format="%(asctime)s [%(levelname)8s]: %(message)s",
                    level=logging.INFO)

# Configuration: Reads from environment variables (e.g. for GitHub Actions) with fallbacks for local running
state = os.environ.get("CAMPSITE_STATE", "WA")
start_date_str = os.environ.get("CAMPSITE_START_DATE", "2026-06-19")
end_date_str = os.environ.get("CAMPSITE_END_DATE", "2026-06-21")
try:
    nights = int(os.environ.get("CAMPSITE_NIGHTS", "1"))
except ValueError:
    nights = 1

print(f"🌲 State (e.g.: WA): {state}")
print(f"📅 Start Date (YYYY-MM-DD): {start_date_str}")
print(f"📅 End Date (YYYY-MM-DD): {end_date_str}")
print(f"🌙 Minimum Consecutive Nights (default=1): {nights}")

# Parse dates
try:
    start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
    end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
except ValueError as e:
    logging.error(f"Error parsing dates. Please use YYYY-MM-DD format. Details: {e}")
    raise

provider = RecreationDotGov()

# Search for campgrounds matching the state code
print(f"🔍 Searching for campgrounds in state {state}...")
campgrounds = provider.find_campgrounds(state=state)

campground_id_list = []
for campground in campgrounds: 
    campground_id_list.append(campground.facility_id)

if not campground_id_list:
    print(f"⚠️ No campgrounds found for state: {state}")
    # Create empty matches file so convert step does not crash
    with open("matches.txt", "w") as file:
        file.write("[]")
else:
    # Note that the search window is inclusive of the start and end date
    interested_dates = SearchWindow(start_date=start_date, end_date=end_date)

    camping_finder = SearchRecreationDotGov(search_window=interested_dates,
                                            campgrounds=campground_id_list,  
                                            weekends_only=False,
                                            nights=nights)

    matches: List[AvailableCampsite] = camping_finder.get_matching_campsites(log=True, verbose=True,
                                                                             continuous=False)
    # Write the raw matches output to a JSON file
    with open("matches.txt", "w") as file:
        file.write("[" + ",".join(m.json() for m in matches) + "]")