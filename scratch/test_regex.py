import re

key = "SCREEN_ENERGY_MULTIPLIER"
new_value = 571.43
content = """
SCREEN_HIGH_FREQ_PERCENTILE = 98  # More selective for peaks
SCREEN_ENERGY_MULTIPLIER = 400    # Reduced from 2000

# Print Detector
PRINT_MAX_HIST_MULTIPLIER = 40    # Reduced from 150
"""

pattern = rf"^({key}\s*=\s*)([\d.]+)"
new_content = re.sub(pattern, rf"\1{new_value}", content, flags=re.MULTILINE)
print(new_content)
