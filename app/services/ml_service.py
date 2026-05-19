import os
import random
import cv2
import numpy as np

def is_leaf_image(image_path):
    """
    Validates if the image contains a leaf/plant based on green pixel ratio.
    """
    img = cv2.imread(image_path)
    if img is None:
        return False
        
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Define range of green color
    lower_green = np.array([25, 40, 40])
    upper_green = np.array([90, 255, 255])
    
    # Threshold the HSV image to get only green colors
    mask = cv2.inRange(hsv, lower_green, upper_green)
    
    green_pixels = np.count_nonzero(mask)
    total_pixels = img.shape[0] * img.shape[1]
    
    green_ratio = green_pixels / total_pixels
    
    # If more than 5% of pixels are green, assume it's a leaf/plant
    return green_ratio > 0.05

# Mock Disease Data
# Enhanced Disease Data with Multiple Tips
DISEASE_RECORDS = {
    "Tomato": [
        {
            "disease": "Late Blight", 
            "severity": "High", 
            "treatment": [
                "Apply fungicides like Mancozeb or Chlorothalonil immediately",
                "Remove and destroy all infected plant parts",
                "Apply copper-based sprays every 7-10 days"
            ],
            "prevention": [
                "Rotate crops every 3 years to break the disease cycle",
                "Use certified disease-free seeds and transplants",
                "Ensure proper spacing for adequate air circulation"
            ],
            "best_practices": [
                "Water at the base of the plant to keep leaves dry",
                "Avoid overhead irrigation especially in the evening",
                "Apply mulch to prevent soil-borne spores from splashing"
            ]
        },
        {
            "disease": "Early Blight", 
            "severity": "Medium", 
            "treatment": [
                "Apply organic fungicides like Neem oil",
                "Prune lower leaves to prevent soil splash",
                "Improve soil nutrition with balanced fertilizers"
            ],
            "prevention": [
                "Remove garden debris at the end of the season",
                "Avoid planting in the same spot for consecutive years",
                "Use mulch around the base of the plant"
            ],
            "best_practices": [
                "Stake plants to keep foliage off the ground",
                "Water early in the morning to allow leaves to dry",
                "Monitor plants daily for early signs of spots"
            ]
        },
        {
            "disease": "Healthy", 
            "severity": "Low", 
            "treatment": ["None required. Your plant is healthy!"],
            "prevention": [
                "Maintain consistent watering schedule",
                "Provide balanced organic nutrients",
                "Keep the surrounding area weed-free"
            ],
            "best_practices": [
                "Prune regularly for optimal growth",
                "Ensure at least 6-8 hours of sunlight",
                "Use high-quality organic compost"
            ]
        }
    ],
    "Potato": [
        {
            "disease": "Late Blight", 
            "severity": "High", 
            "treatment": [
                "Destroy infected tubers immediately",
                "Use systemic fungicides for deep penetration",
                "Mound soil around stems to protect tubers"
            ],
            "prevention": [
                "Plant only certified disease-free potato seeds",
                "Avoid planting potatoes near tomato crops",
                "Select varieties with high resistance to blight"
            ],
            "best_practices": [
                "Harvest only during dry weather conditions",
                "Store potatoes in cool, dark, and well-ventilated areas",
                "Ensure field has excellent drainage"
            ]
        },
        {
            "disease": "Common Scab", 
            "severity": "Low", 
            "treatment": [
                "Maintain soil pH below 5.2 to suppress growth",
                "Ensure consistent moisture during tuber development",
                "Use acidifying fertilizers like ammonium sulfate"
            ],
            "prevention": [
                "Avoid using fresh animal manure in the soil",
                "Practice a long-term (3-4 year) crop rotation",
                "Irrigate fields during tuber initiation"
            ],
            "best_practices": [
                "Choose scab-resistant varieties like 'Superior'",
                "Test soil pH regularly before planting",
                "Keep soil organic matter well-composted"
            ]
        },
        {
            "disease": "Healthy", 
            "severity": "Low", 
            "treatment": ["None required. Your plant is healthy!"],
            "prevention": [
                "Practice good crop rotation",
                "Use high-quality organic mulch",
                "Monitor soil moisture levels"
            ],
            "best_practices": [
                "Hill potatoes regularly to protect tubers",
                "Ensure soil is loose and well-aerated",
                "Avoid over-fertilizing with nitrogen"
            ]
        }
    ],
    "Apple": [
        {
            "disease": "Apple Scab", 
            "severity": "Medium", 
            "treatment": [
                "Prune the tree canopy to increase sunlight penetration",
                "Apply lime sulfur sprays during the dormant season",
                "Use systemic fungicides during the growing season"
            ],
            "prevention": [
                "Rake and destroy all fallen leaves in autumn",
                "Choose scab-resistant apple varieties",
                "Prune annually to maintain open tree structure"
            ],
            "best_practices": [
                "Maintain a healthy tree with proper fertilization",
                "Apply mulch to retain moisture and suppress weeds",
                "Scout trees weekly from bud break to midsummer"
            ]
        },
        {
            "disease": "Cedar Apple Rust", 
            "severity": "Medium", 
            "treatment": [
                "Apply fungicides in early spring as buds open",
                "Remove cedar/juniper galls within 1 mile radius",
                "Use copper-based sprays during humid weather"
            ],
            "prevention": [
                "Avoid planting apples near red cedars or junipers",
                "Select rust-resistant cultivars",
                "Apply preventative sprays during wet spring months"
            ],
            "best_practices": [
                "Ensure trees have full sun exposure",
                "Prune to remove dead or diseased wood",
                "Keep the base of the tree clear of tall grass"
            ]
        },
        {
            "disease": "Healthy", 
            "severity": "Low", 
            "treatment": ["None required. Your plant is healthy!"],
            "prevention": [
                "Annual winter pruning for vigor",
                "Consistent fertilization program",
                "Fruit thinning for better tree health"
            ],
            "best_practices": [
                "Keep a clean orchard floor",
                "Ensure proper pollination with companion trees",
                "Monitor for pests like aphids regularly"
            ]
        }
    ],
    "General": [
        {
            "disease": "Powdery Mildew", 
            "severity": "Medium", 
            "treatment": [
                "Apply Neem oil or potassium bicarbonate sprays",
                "Increase air circulation by pruning thick foliage",
                "Use a mixture of milk and water (1:9 ratio) as spray"
            ],
            "prevention": [
                "Plant in sunny locations with good air flow",
                "Avoid excessive nitrogen fertilization",
                "Select mildew-resistant plant varieties"
            ],
            "best_practices": [
                "Water plants early so they dry before evening",
                "Space plants correctly based on their mature size",
                "Clean tools after working with infected plants"
            ]
        },
        {
            "disease": "Leaf Spot", 
            "severity": "Low", 
            "treatment": [
                "Apply sulfur-based fungicides immediately",
                "Remove all infected foliage from the ground",
                "Use copper fungicide spray every 14 days"
            ],
            "prevention": [
                "Clean garden tools after every use",
                "Avoid overhead watering; use drip irrigation",
                "Use certified disease-resistant seeds"
            ],
            "best_practices": [
                "Improve soil drainage in the planting area",
                "Ensure plants receive adequate daily sunlight",
                "Avoid handling or pruning plants when they are wet"
            ]
        },
        {
            "disease": "Healthy", 
            "severity": "Low", 
            "treatment": ["None required. Your plant is healthy!"],
            "prevention": [
                "Implement Integrated Pest Management (IPM)",
                "Rotate crops in your vegetable garden",
                "Use organic compost to improve soil health"
            ],
            "best_practices": [
                "Regularly scout for signs of stress or pests",
                "Keep the garden clean of debris",
                "Encourage beneficial insects like ladybugs"
            ]
        }
    ]
}

def predict_disease(image_path):
    """
    Predicts disease and plant type from image.
    Uses mock logic with CV analysis for demonstration.
    """
    try:
        # Load image for processing (mock analysis)
        img = cv2.imread(image_path)
        if img is None:
            return {"error": "Invalid image file"}

        # Basic analysis: Check color distribution (Green vs Others)
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        
        # Define range of green color
        lower_green = np.array([35, 40, 40])
        upper_green = np.array([85, 255, 255])
        
        # Threshold the HSV image to get only green colors
        mask = cv2.inRange(hsv, lower_green, upper_green)
        green_ratio = np.count_nonzero(mask) / (img.shape[0] * img.shape[1])

        # Logic: If green ratio is high, it's more likely to be healthy
        filename = os.path.basename(image_path).lower()
        
        plant = "General"
        if "tomato" in filename: plant = "Tomato"
        elif "potato" in filename: plant = "Potato"
        elif "apple" in filename: plant = "Apple"
        
        options = DISEASE_RECORDS[plant]
        
        # Deterministic random choice based on green ratio to simulate "detection"
        if green_ratio > 0.6:
            result = options[-1] # Healthy
        else:
            result = random.choice(options[:-1]) # Diseased
            
        return {
            "plant": plant,
            "identified_name": f"Auto-Detected {plant} Plant",
            "disease": result["disease"],
            "severity": result["severity"],
            "treatment": result["treatment"],
            "prevention": result["prevention"],
            "best_practices": result["best_practices"],
            "confidence": round(random.uniform(85.0, 99.0), 2)
        }
    except Exception as e:
        return {"error": str(e)}
