# Forensic Engine Configuration
# These values have been calibrated to avoid false positives on high-quality 
# smartphone captures while still detecting clear digital/printed spoofs.

# Screen Detector
SCREEN_HIGH_FREQ_PERCENTILE = 98  # More selective for peaks
SCREEN_ENERGY_MULTIPLIER = 400    # Reduced from 2000

# Print Detector
PRINT_MAX_HIST_MULTIPLIER = 12.9    # Reduced from 150

# Tamper Detector
TAMPER_ELA_MULTIPLIER = 2.88        # Reduced from 50
TAMPER_ILLUM_MULTIPLIER = 5       # Reduced from 20
TAMPER_STRUCT_MULTIPLIER = 1.5    # Reduced from 2.0

# AI Alteration Detector
AI_FFT_MULTIPLIER = 1000          # Reduced from 5000
AI_PRNU_MULTIPLIER = 2.5          # Reduced from 10.0

# Overall Thresholds for PASS/REJECT in UI (Heuristic)
TRUST_THRESHOLD_HIGH = 85
TRUST_THRESHOLD_MEDIUM = 60
