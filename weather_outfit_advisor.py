#!/usr/bin/env python3
"""Weather Outfit Advisor - outfit suggestion from temp, rain, wind, occasion."""
import sys

def advise(temp_c, rainy=False, windy=False, occasion="casual"):
    if not -20 <= temp_c <= 50: raise ValueError("Temperature looks wrong - enter -20 to 50 C.")
    if temp_c >= 30: base, extra = "Light cotton T-shirt and shorts / light kurta", "Stay hydrated, wear a cap and sunscreen."
    elif temp_c >= 20: base, extra = "T-shirt with light jeans or trousers", "A light layer is enough."
    elif temp_c >= 10: base, extra = "Full-sleeve shirt with a light jacket and jeans", "Carry a warm layer for the evening."
    elif temp_c >= 0: base, extra = "Sweater + jacket, woollen cap and warm trousers", "Wear warm socks and closed shoes."
    else: base, extra = "Thermal wear, heavy jacket, gloves, cap and scarf", "Limit time outdoors."
    if occasion == "formal": base = base.replace("T-shirt", "Formal shirt").replace("shorts", "formal trousers") + " (formal: add a blazer if you have one)"
    elif occasion == "school": base += " + school shoes and ID card"
    elif occasion == "sports": base = "Sports T-shirt, track pants and running shoes"
    rain_note = " Take an umbrella and raincoat; wear waterproof shoes." if rainy else ""
    wind_note = " Wear a windproof jacket." if windy else ""
    return f"{base}. {extra}{rain_note}{wind_note}"

def demo():
    cases = [(34, False, False, "casual"), (18, True, False, "school"),
             (5, False, True, "casual"), (28, False, False, "formal")]
    print("Weather Outfit Advisor")
    for temp, rain, wind, occ in cases:
        print(f"\n{temp}C, rain={rain}, wind={wind}, {occ}:")
        print("  ->", advise(temp, rain, wind, occ))

def main():
    if "--demo" in sys.argv: demo(); return
    try:
        temp = float(input("Temperature in Celsius: "))
        rainy = input("Is it raining? (y/n): ").strip().lower() == "y"
        windy = input("Is it windy? (y/n): ").strip().lower() == "y"
        occasion = input("Occasion (casual/formal/school/sports): ").strip().lower() or "casual"
        print("\nSuggestion:", advise(temp, rainy, windy, occasion))
    except ValueError as e: print("Error:", e)

if __name__ == "__main__":
    main()
