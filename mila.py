from flask import Flask, url_for, render_template

from utils import get_planet_list_names, get_planet_info_by_name

app = Flask(__name__)


@app.route('/')
def index():
    planets = get_planet_list_names()
    return render_template('index.html', planets=planets)

@app.route('/planet/<planet_name>')
def planet_info(planet_name):
    planet_info = get_planet_info_by_name(planet_name)

    name = planet_info[1]
    distance_from_sun = planet_info[2]
    diameter = planet_info[3]
    mass = planet_info[4]
    atmosphere_composition = planet_info[5]
    unique_features = planet_info[6]
    geological_activity = planet_info[7]
    satellites = planet_info[8]
    climate_and_weather = planet_info[9]

    return render_template(
        'planet_info.html',
        name=name,
        distance_from_sun=distance_from_sun,
        diameter=diameter,
        mass=mass,
        atmosphere_composition=atmosphere_composition,
        unique_features=unique_features,
        geological_activity=geological_activity,
        satellites=satellites,
        climate_and_weather=climate_and_weather
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port='8080', debug=True)