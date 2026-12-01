from flask import Flask, render_template, request, abort

app = Flask(__name__)

PROPERTIES = [
    {
        "id": 1,
        "title": "Signature Beachfront Villa",
        "location": "Palm Jumeirah, Frond N",
        "community": "Palm Jumeirah",
        "price_aed": 42_500_000,
        "price_formatted": "AED 42,500,000",
        "bedrooms": 6,
        "bathrooms": 7,
        "area_sqft": 10_400,
        "property_type": "Villa",
        "image": "images/villa_palm.jpg",
        "description": (
            "An architectural beachfront sanctuary on Palm Jumeirah featuring private beach "
            "access, an infinity-edge pool overlooking the Arabian Gulf, double-height living "
            "spaces, and a bespoke Italian show kitchen."
        ),
        "features": [
            "Private Beach Access",
            "Infinity Pool",
            "Smart Home Automation",
            "Private Cinema",
            "Maid's & Driver's Quarters",
        ],
        "agent": {
            "name": "Tariq Al Mansoori",
            "title": "Senior Luxury Property Advisor",
            "phone": "+971 50 482 1930",
            "email": "tariq.mansoori@dubaiprime.ae",
            "rera_brn": "BRN 48219",
            "languages": "English, Arabic",
        },
    },
    {
        "id": 2,
        "title": "Golf Course Estate Mansion",
        "location": "Emirates Hills, Sector E",
        "community": "Emirates Hills",
        "price_aed": 68_000_000,
        "price_formatted": "AED 68,000,000",
        "bedrooms": 7,
        "bathrooms": 9,
        "area_sqft": 16_200,
        "property_type": "Mansion",
        "image": "images/mansion_emirates_hills.jpg",
        "description": (
            "Overlooking the lush fairways of the Montgomerie Golf Course, this custom-built "
            "contemporary mansion offers grand entertaining salons, landscaped gardens, "
            "a temperature-controlled lap pool, and basement parking for six vehicles."
        ),
        "features": [
            "Golf Course Frontage",
            "6-Car Basement Garage",
            "Private Gym & Spa",
            "Landscaped Courtyard",
            "24/7 Gated Security",
        ],
        "agent": {
            "name": "Elena Rostova",
            "title": "Private Client Director",
            "phone": "+971 52 914 7721",
            "email": "elena.rostova@dubaiprime.ae",
            "rera_brn": "BRN 51042",
            "languages": "English, Russian, French",
        },
    },
    {
        "id": 3,
        "title": "Skyline Marina Penthouse",
        "location": "Dubai Marina, Marina Promenade",
        "community": "Dubai Marina",
        "price_aed": 18_900_000,
        "price_formatted": "AED 18,900,000",
        "bedrooms": 4,
        "bathrooms": 5,
        "area_sqft": 5_800,
        "property_type": "Penthouse",
        "image": "images/penthouse_marina.jpg",
        "description": (
            "Full-floor sky villa with panoramic 360-degree views of Dubai Marina and Ain Dubai. "
            "Includes a wrap-around terrace with a private plunge pool, floor-to-ceiling "
            "acoustic glazing, and direct private elevator access."
        ),
        "features": [
            "Private Plunge Pool",
            "360° Marina Views",
            "Private Elevator Lobby",
            "Concierge & Valet",
            "Floor-to-Ceiling Glass",
        ],
        "agent": {
            "name": "Omar Haddad",
            "title": "Waterfront Specialist",
            "phone": "+971 55 308 6412",
            "email": "omar.haddad@dubaiprime.ae",
            "rera_brn": "BRN 44903",
            "languages": "English, Arabic, French",
        },
    },
    {
        "id": 4,
        "title": "Burj View Modern Townhouse",
        "location": "Mohammed Bin Rashid City, District One",
        "community": "Downtown & MBR City",
        "price_aed": 11_400_000,
        "price_formatted": "AED 11,400,000",
        "bedrooms": 4,
        "bathrooms": 5,
        "area_sqft": 4_350,
        "property_type": "Townhouse",
        "image": "images/townhouse_downtown.jpg",
        "description": (
            "Minimalist contemporary townhouse minutes from Downtown Dubai and the Crystal Lagoon. "
            "Designed with sunlit open-plan interiors, a private courtyard pool, and direct "
            "views toward the Burj Khalifa skyline."
        ),
        "features": [
            "Burj Khalifa Skyline View",
            "Private Courtyard Pool",
            "Crystal Lagoon Access",
            "Solar Water Heating",
            "Covered 2-Car Garage",
        ],
        "agent": {
            "name": "Priya Nair",
            "title": "Downtown & MBR City Advisor",
            "phone": "+971 58 762 3905",
            "email": "priya.nair@dubaiprime.ae",
            "rera_brn": "BRN 53817",
            "languages": "English, Hindi, Malayalam",
        },
    },
]


@app.route("/")
def index():
    """Render the main Dubai real estate listings page with optional filters."""
    community = request.args.get("community", "").strip()
    property_type = request.args.get("type", "").strip()
    max_price = request.args.get("max_price", "").strip()

    filtered = PROPERTIES
    if community:
        filtered = [p for p in filtered if p["community"] == community]
    if property_type:
        filtered = [p for p in filtered if p["property_type"] == property_type]
    if max_price.isdigit():
        limit = int(max_price)
        filtered = [p for p in filtered if p["price_aed"] <= limit]

    communities = sorted({p["community"] for p in PROPERTIES})
    property_types = sorted({p["property_type"] for p in PROPERTIES})

    return render_template(
        "index.html",
        properties=filtered,
        communities=communities,
        property_types=property_types,
        selected_community=community,
        selected_type=property_type,
        selected_max_price=max_price,
    )


@app.route("/property/<int:property_id>")
def property_detail(property_id):
    """Render the detailed view for a single property and its listing agent."""
    prop = next((p for p in PROPERTIES if p["id"] == property_id), None)
    if prop is None:
        abort(404)
    return render_template("detail.html", property=prop)


if __name__ == "__main__":
    app.run(debug=True)
