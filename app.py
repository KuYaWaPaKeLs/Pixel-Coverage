import cv2
import numpy as np
from PIL import Image

# ==============================================================================
# STAGE 2: THE BUSINESS LOGIC (10-TIER MODEL WITH WHOLE NUMBERS)
# ==============================================================================


def calculate_price_options(coverage_percentage):
    """
    Calculates both B&W and Color price options using the
    10-tier model, ensuring all prices are whole numbers.
    """
    # Define the base price
    BASE_PRICE = 1.00

    tier_name = "N/A"
    bw_tier_price = 0.00
    color_tier_price = 0.00

    # --- 10-Tier Granular Pricing Logic (with Whole Numbers) ---
    if 0 < coverage_percentage <= 5.0:
        tier_name = "Tier 1 (1-5%)"
        bw_tier_price = 1.00  # Rounded up from 0.50
        color_tier_price = 3.00
    elif 5.0 < coverage_percentage <= 10.0:
        tier_name = "Tier 2 (5-10%)"
        bw_tier_price = 2.00
        color_tier_price = 4.00
    elif 10.0 < coverage_percentage <= 20.0:
        tier_name = "Tier 3 (10-20%)"
        bw_tier_price = 2.00  # Rounded up from 1.50
        color_tier_price = 5.00
    elif 20.0 < coverage_percentage <= 30.0:
        tier_name = "Tier 4 (20-30%)"
        bw_tier_price = 3.00
        color_tier_price = 6.00
    elif 30.0 < coverage_percentage <= 40.0:
        tier_name = "Tier 5 (30-40%)"
        bw_tier_price = 3.00  # Rounded up from 2.50
        color_tier_price = 7.00
    elif 40.0 < coverage_percentage <= 50.0:
        tier_name = "Tier 6 (40-50%)"
        bw_tier_price = 4.00
        color_tier_price = 8.00
    elif 50.0 < coverage_percentage <= 60.0:
        tier_name = "Tier 7 (50-60%)"
        bw_tier_price = 4.00  # Rounded up from 3.50
        color_tier_price = 9.00
    elif 60.0 < coverage_percentage <= 70.0:
        tier_name = "Tier 8 (60-70%)"
        bw_tier_price = 5.00
        color_tier_price = 11.00
    elif 70.0 < coverage_percentage <= 85.0:
        tier_name = "Tier 9 (70-85%)"
        bw_tier_price = 5.00  # Rounded up from 4.50
        color_tier_price = 13.00
    elif coverage_percentage > 85.0:
        tier_name = "Tier 10 (85-100%)"
        bw_tier_price = 6.00
        color_tier_price = 14.00

    # Calculate the final price for both options (ensuring they are integers)
    final_bw_price = int(BASE_PRICE + bw_tier_price)
    final_color_price = int(BASE_PRICE + color_tier_price)

    return {
        "base_price": int(BASE_PRICE),
        "tier_name": tier_name,
        "bw_tier_price": int(bw_tier_price),
        "color_tier_price": int(color_tier_price),
        "final_bw_price": final_bw_price,
        "final_color_price": final_color_price
    }

# ==============================================================================
# STAGE 1: THE TECHNICAL PIPELINE (GETTING THE MEASUREMENTS)
# This part remains unchanged.
# ==============================================================================


def perform_technical_analysis(image_path):
    try:
        with Image.open(image_path) as img:
            open_cv_image = cv2.cvtColor(
                np.array(img.convert('RGB')), cv2.COLOR_RGB2BGR)

        b, g, r = cv2.split(open_cv_image)
        original_doc_type = "Color" if np.count_nonzero(g - r) > 0 else "B&W"

        gray_image = cv2.cvtColor(open_cv_image, cv2.COLOR_BGR2GRAY)
        _, thresholded_image = cv2.threshold(
            gray_image, 240, 255, cv2.THRESH_BINARY_INV)
        content_pixels = cv2.countNonZero(thresholded_image)
        total_pixels = thresholded_image.shape[0] * thresholded_image.shape[1]
        coverage_percentage = (content_pixels / total_pixels) * 100

        return {
            "success": True,
            "original_doc_type": original_doc_type,
            "coverage_percentage": coverage_percentage
        }

    except FileNotFoundError:
        print(f"ERROR: The file '{image_path}' was not found.")
        return {"success": False}
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return {"success": False}


# ==============================================================================
# MAIN FUNCTION TO RUN THE ENTIRE PROCESS
# The output formatting is updated to show whole numbers clearly.
# ==============================================================================
def analyze_and_present_prices(image_path):
    print("===================================================")
    print(f"Analyzing page: {image_path}")
    print("===================================================\n")

    tech_results = perform_technical_analysis(image_path)
    if not tech_results["success"]:
        return

    print("--- Technical Analysis Results ---")
    print(f"Original Document Type: {tech_results['original_doc_type']}")
    print(f"Pixel Coverage: {tech_results['coverage_percentage']:.2f}%\n")

    pricing = calculate_price_options(tech_results['coverage_percentage'])

    print("--- Pricing Tier Determined ---")
    print(f"Coverage Tier: {pricing['tier_name']}\n")

    # The ":.2f" format is kept to show "₱X.00" for consistency.
    print("--- B&W PRINTING OPTION ---")
    print(f"  Base Price:       PHP {pricing['base_price']:.2f}")
    print(f"+ Tier Price (B&W): PHP {pricing['bw_tier_price']:.2f}")
    print("---------------------------------")
    print(f"  FINAL B&W PRICE:  PHP {pricing['final_bw_price']:.2f}")
    print("---------------------------------\n")

    print("--- COLOR PRINTING OPTION ---")
    print(f"  Base Price:        PHP {pricing['base_price']:.2f}")
    print(f"+ Tier Price (Color):  PHP {pricing['color_tier_price']:.2f}")
    print("---------------------------------")
    print(f"  FINAL COLOR PRICE: PHP {pricing['final_color_price']:.2f}")
    print("---------------------------------")


# ==============================================================================
# --- --- --- --- --- --- SIMPLE TEST --- --- --- --- --- ---
# ==============================================================================
if __name__ == '__main__':
    #
    # --->>> CHANGE THE FILENAME HERE TO TEST DIFFERENT IMAGES <<<---
    #
    test_image_file = 'sample_1_small.jpg'

    analyze_and_present_prices(test_image_file)
