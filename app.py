from flask import Flask, request, abort
from p1_readout.p1 import read_p1
from p1_readout.bolt_prices import get_prices
import serial
from p1_readout.obis_codes import OBIS_CODES
import json

app = Flask(__name__)

def read_p1_value(value, serialport='/dev/ttyUSB0'):
    with  serial.Serial(serialport, 115200, xonxoff=1) as ser:
        df = read_p1(ser)
        return df.loc[value]


def _find_next_id():
    return max(country["id"] for country in countries) + 1

@app.route("/price/<path:rate>")
def get_price(rate):
    if rate not in ['elec/single', 'elec/day', 'elec/night', 'elec/night-excl']:
        abort(404)
    prices = get_prices()
    response = dict(rate= rate, price= prices[rate])
    return json.dumps(response)

@app.route("/<path:measurement>")
def get_measurement(measurement):
    if measurement not in OBIS_CODES.values():
        abort(404)
    data = read_p1_value(measurement)
    return data[['value', 'unit']].to_json()
