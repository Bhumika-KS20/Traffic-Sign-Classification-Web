"""
GTSRB (German Traffic Sign Recognition Benchmark) Label Mapping
Contains accurate class metadata, categories, descriptions, and driver guidelines for 43 traffic sign classes.
"""

GTSRB_LABELS = {
    0: {
        "name": "Speed limit (20km/h)",
        "category": "Speed Limit",
        "category_type": "prohibitory",
        "color": "#EF4444",
        "description": "Restricts maximum vehicle speed to 20 kilometers per hour.",
        "advice": "Extremely low speed zone. Drive with high caution, typically in pedestrian areas, residential courts, or school zones."
    },
    1: {
        "name": "Speed limit (30km/h)",
        "category": "Speed Limit",
        "category_type": "prohibitory",
        "color": "#EF4444",
        "description": "Restricts maximum vehicle speed to 30 kilometers per hour.",
        "advice": "Urban residential zone or safety corridor. Maintain low speed and watch closely for pedestrians and cyclists."
    },
    2: {
        "name": "Speed limit (50km/h)",
        "category": "Speed Limit",
        "category_type": "prohibitory",
        "color": "#EF4444",
        "description": "Standard urban speed limit of 50 kilometers per hour.",
        "advice": "Standard speed limit in built-up areas. Stay under 50 km/h unless otherwise posted."
    },
    3: {
        "name": "Speed limit (60km/h)",
        "category": "Speed Limit",
        "category_type": "prohibitory",
        "color": "#EF4444",
        "description": "Restricts maximum vehicle speed to 60 kilometers per hour.",
        "advice": "Transitional speed zone between urban thoroughfares and open roads. Adjust speed accordingly."
    },
    4: {
        "name": "Speed limit (70km/h)",
        "category": "Speed Limit",
        "category_type": "prohibitory",
        "color": "#EF4444",
        "description": "Restricts maximum vehicle speed to 70 kilometers per hour.",
        "advice": "Common limit on suburban arterials and rural connectors. Prepare for potential intersections."
    },
    5: {
        "name": "Speed limit (80km/h)",
        "category": "Speed Limit",
        "category_type": "prohibitory",
        "color": "#EF4444",
        "description": "Restricts maximum vehicle speed to 80 kilometers per hour.",
        "advice": "Standard speed limit for single-carriageway rural roads outside built-up areas."
    },
    6: {
        "name": "End of speed limit (80km/h)",
        "category": "Restriction End",
        "category_type": "indication",
        "color": "#64748B",
        "description": "Marks the end of the 80 km/h speed restriction.",
        "advice": "The 80 km/h limit no longer applies. Default road class speed rules apply."
    },
    7: {
        "name": "Speed limit (100km/h)",
        "category": "Speed Limit",
        "category_type": "prohibitory",
        "color": "#EF4444",
        "description": "Restricts maximum vehicle speed to 100 kilometers per hour.",
        "advice": "Expressway or high-speed dual carriageway. Maintain safe following distance."
    },
    8: {
        "name": "Speed limit (120km/h)",
        "category": "Speed Limit",
        "category_type": "prohibitory",
        "color": "#EF4444",
        "description": "Restricts maximum vehicle speed to 120 kilometers per hour.",
        "advice": "Autobahn or motorway maximum speed corridor. Ensure lane discipline and radar vigilance."
    },
    9: {
        "name": "No passing",
        "category": "Prohibitory",
        "category_type": "prohibitory",
        "color": "#DC2626",
        "description": "Overtaking motor vehicles other than two-wheeled mopeds is strictly prohibited.",
        "advice": "Do not attempt to pass forward vehicles until an 'End of No Passing' sign is passed."
    },
    10: {
        "name": "No passing for vehicles over 3.5 metric tons",
        "category": "Prohibitory",
        "category_type": "prohibitory",
        "color": "#DC2626",
        "description": "Prohibits heavy goods vehicles over 3.5t gross weight from overtaking.",
        "advice": "Applies primarily to trucks and heavy commercial transport. Passenger cars may pass with care."
    },
    11: {
        "name": "Right-of-way at the next intersection",
        "category": "Priority",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Grants right-of-way priority at the upcoming intersection only.",
        "advice": "You have priority at the next junction, but remain alert for cross traffic failing to yield."
    },
    12: {
        "name": "Priority road",
        "category": "Priority",
        "category_type": "priority",
        "color": "#F59E0B",
        "description": "Indicates that traffic on this road has right-of-way at all subsequent intersections.",
        "advice": "You are traveling on a priority road. Side-street traffic must yield to you."
    },
    13: {
        "name": "Yield",
        "category": "Priority",
        "category_type": "priority",
        "color": "#EA580C",
        "description": "Mandates giving way to traffic on the main or intersecting road.",
        "advice": "Slow down and give right-of-way to all vehicles on the intersecting road. Stop if necessary."
    },
    14: {
        "name": "Stop",
        "category": "Priority",
        "category_type": "prohibitory",
        "color": "#B91C1C",
        "description": "Mandatory requirement to come to a full stop and yield to all traffic.",
        "advice": "Come to a complete standstill behind the stop line. Proceed only when the road is completely clear."
    },
    15: {
        "name": "No vehicles",
        "category": "Prohibitory",
        "category_type": "prohibitory",
        "color": "#DC2626",
        "description": "Prohibits entry for all types of vehicular traffic in both directions.",
        "advice": "Do not enter. Road closed to all motorized and non-motorized vehicles."
    },
    16: {
        "name": "Vehicles over 3.5 metric tons prohibited",
        "category": "Prohibitory",
        "category_type": "prohibitory",
        "color": "#DC2626",
        "description": "Bars heavy goods vehicles exceeding 3.5 tonnes maximum gross weight.",
        "advice": "Commercial trucks must take alternative routes. Light passenger vehicles are permitted."
    },
    17: {
        "name": "No entry",
        "category": "Prohibitory",
        "category_type": "prohibitory",
        "color": "#B91C1C",
        "description": "Strict prohibition against entering one-way streets or restricted carriageways.",
        "advice": "DO NOT ENTER. High risk of head-on collision. Turn around immediately if safe."
    },
    18: {
        "name": "General caution",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Warns of unspecified hazards or unusual road conditions ahead.",
        "advice": "Reduce speed, increase vigilance, and prepare for unexpected obstacles or road features."
    },
    19: {
        "name": "Dangerous curve to the left",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Warns of a sharp or hazardous bend in the road to the left.",
        "advice": "Brake prior to entering the bend. Stay well within your lane boundaries."
    },
    20: {
        "name": "Dangerous curve to the right",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Warns of a sharp or hazardous bend in the road to the right.",
        "advice": "Decelerate before the curve. Keep right and avoid crossing the center median line."
    },
    21: {
        "name": "Double curve",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Warns of two consecutive dangerous bends, the first usually to the left.",
        "advice": "Reduce speed continuously. Be prepared for rapid directional steering changes."
    },
    22: {
        "name": "Bumpy road",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Warns of uneven road surfaces, potholes, or ridges ahead.",
        "advice": "Ease off the accelerator to maintain vehicle traction and prevent suspension damage."
    },
    23: {
        "name": "Slippery road",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Warns that the road surface may become exceptionally slippery when wet or icy.",
        "advice": "Avoid sudden braking, acceleration, or harsh steering inputs. Maintain high safety buffer."
    },
    24: {
        "name": "Road narrows on the right",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Warns that the carriageway ahead narrows specifically from the right side.",
        "advice": "Merge smoothly to the left if needed. Watch for merging vehicles from your right."
    },
    25: {
        "name": "Road work",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Construction, maintenance, or repair operations active on or near the roadway.",
        "advice": "Slow down significantly, watch for site personnel and machinery, and obey temporary detour signs."
    },
    26: {
        "name": "Traffic signals",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Warns of upcoming traffic lights, often on high-speed or blind approaches.",
        "advice": "Prepare to stop if signal turns amber or red. Avoid sudden hard braking."
    },
    27: {
        "name": "Pedestrians",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "High likelihood of pedestrians crossing or walking along the roadside.",
        "advice": "Lower speed and scan sidewalks and crosswalks. Yield right-of-way to foot traffic."
    },
    28: {
        "name": "Children crossing",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Frequent presence of children near schools, playgrounds, or residential zones.",
        "advice": "Drive at extra-low speed. Be prepared for children unexpectedly stepping onto the roadway."
    },
    29: {
        "name": "Bicycles crossing",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Warns of a cycle lane crossing or frequent bicycle traffic ahead.",
        "advice": "Check blind spots and mirrors. Give ample lateral clearance when passing cyclists."
    },
    30: {
        "name": "Beware of ice/snow",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "Warns of localized black ice, frost, or snow hazards.",
        "advice": "Test braking grip gently if safe. Drive with smooth control inputs and low speeds."
    },
    31: {
        "name": "Wild animals crossing",
        "category": "Warning",
        "category_type": "warning",
        "color": "#D97706",
        "description": "High risk of wildlife (deer, boars, livestock) crossing the carriageway.",
        "advice": "Use high beams at night when safe. If an animal appears, brake firmly without swerving into oncoming traffic."
    },
    32: {
        "name": "End of all speed and passing limits",
        "category": "Restriction End",
        "category_type": "indication",
        "color": "#64748B",
        "description": "Cancels all previous speed limits and passing prohibitions.",
        "advice": "National or default road speed rules resume. On unrestricted Autobahn sections, advisory speed applies."
    },
    33: {
        "name": "Turn right ahead",
        "category": "Mandatory",
        "category_type": "mandatory",
        "color": "#2563EB",
        "description": "Mandates that traffic must turn right at the upcoming junction.",
        "advice": "Indicate right and prepare to execute a right-hand turn at the next intersection."
    },
    34: {
        "name": "Turn left ahead",
        "category": "Mandatory",
        "category_type": "mandatory",
        "color": "#2563EB",
        "description": "Mandates that traffic must turn left at the upcoming junction.",
        "advice": "Indicate left, check oncoming traffic, and execute a left turn at the next intersection."
    },
    35: {
        "name": "Ahead only",
        "category": "Mandatory",
        "category_type": "mandatory",
        "color": "#2563EB",
        "description": "Mandates proceeding straight ahead. Turns to left or right are prohibited.",
        "advice": "Maintain your lane straight ahead. Do not turn left or right into side roads."
    },
    36: {
        "name": "Go straight or right",
        "category": "Mandatory",
        "category_type": "mandatory",
        "color": "#2563EB",
        "description": "Traffic must either proceed straight ahead or turn right.",
        "advice": "Left turns are prohibited at this junction. Select straight or right lane."
    },
    37: {
        "name": "Go straight or left",
        "category": "Mandatory",
        "category_type": "mandatory",
        "color": "#2563EB",
        "description": "Traffic must either proceed straight ahead or turn left.",
        "advice": "Right turns are prohibited at this junction. Select straight or left lane."
    },
    38: {
        "name": "Keep right",
        "category": "Mandatory",
        "category_type": "mandatory",
        "color": "#2563EB",
        "description": "Mandates passing an obstacle, traffic island, or bollard on the right side.",
        "advice": "Steer to the right side of the traffic splitter or barrier."
    },
    39: {
        "name": "Keep left",
        "category": "Mandatory",
        "category_type": "mandatory",
        "color": "#2563EB",
        "description": "Mandates passing an obstacle, traffic island, or bollard on the left side.",
        "advice": "Steer to the left side of the divider or obstacle."
    },
    40: {
        "name": "Roundabout mandatory",
        "category": "Mandatory",
        "category_type": "mandatory",
        "color": "#2563EB",
        "description": "Indicates entry into a circular traffic junction (roundabout).",
        "advice": "Yield to vehicles already inside the roundabout (coming from the left in right-hand driving countries)."
    },
    41: {
        "name": "End of no passing",
        "category": "Restriction End",
        "category_type": "indication",
        "color": "#64748B",
        "description": "Marks the end of the prohibition on overtaking for passenger vehicles.",
        "advice": "Overtaking motor vehicles is once again permitted when safe to do so."
    },
    42: {
        "name": "End of no passing by vehicles over 3.5 metric tons",
        "category": "Restriction End",
        "category_type": "indication",
        "color": "#64748B",
        "description": "Cancels overtaking prohibition specifically for heavy goods vehicles over 3.5t.",
        "advice": "Heavy vehicles may resume passing under general road regulations."
    }
}

def get_label_info(class_id):
    """Retrieve metadata dictionary for a given class ID (0-42)."""
    return GTSRB_LABELS.get(int(class_id), {
        "name": f"Unknown Sign Class #{class_id}",
        "category": "Unclassified",
        "category_type": "unknown",
        "color": "#64748B",
        "description": "Class identifier not recognized in GTSRB specification.",
        "advice": "Exercise caution and observe standard road rules."
    })
