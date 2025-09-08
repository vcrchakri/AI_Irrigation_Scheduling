from flask import Blueprint, render_template, request
from backend.utils import calculate_irrigation_requirement
from backend import mysql

routes = Blueprint('routes', __name__)

@routes.route('/', methods=['GET', 'POST'])
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT id, name FROM crops")
    crops = cur.fetchall()

    cur.execute("SELECT id, name FROM soils")
    soils = cur.fetchall()

    if request.method == 'POST':
        crop_id = request.form.get('crop')
        soil_id = request.form.get('soil')
        soil_moisture = float(request.form.get('soil_moisture'))
        rainfall_forecast = float(request.form.get('rainfall_forecast'))
        eto = float(request.form.get('eto'))

        # Fetch crop Kc
        cur.execute("SELECT kc FROM crops WHERE id=%s", (crop_id,))
        crop_kc = cur.fetchone()[0]

        irrigation_need = calculate_irrigation_requirement(crop_kc, soil_moisture, rainfall_forecast, eto)

        # Save schedule to DB
        cur.execute("""
            INSERT INTO irrigation_schedules (crop_id, soil_id, soil_moisture, rainfall_forecast, eto, irrigation_need)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (crop_id, soil_id, soil_moisture, rainfall_forecast, eto, irrigation_need))
        mysql.connection.commit()

        return render_template('result.html', irrigation_need=irrigation_need)

    return render_template('index.html', crops=crops, soils=soils)