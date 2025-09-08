def calculate_irrigation_requirement(crop_kc, soil_moisture, rainfall_forecast, eto):
    """
    Calculate irrigation requirement (mm) using simplified FAO Penman-Monteith logic.

    Parameters:
    - crop_kc: Crop coefficient (Kc)
    - soil_moisture: Current soil moisture (%)
    - rainfall_forecast: Expected rainfall (mm)
    - eto: Reference evapotranspiration (mm)

    Returns:
    - irrigation_need: Amount of irrigation required (mm)
    """

    # Crop evapotranspiration
    et_crop = crop_kc * eto

    # Net irrigation requirement
    net_irrigation = et_crop - rainfall_forecast

    # Adjust for soil moisture deficit (assuming field capacity at 100%)
    soil_deficit = max(0, 100 - soil_moisture) / 100 * et_crop

    irrigation_need = max(0, net_irrigation + soil_deficit)

    return round(irrigation_need, 2)