# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields,models,api
import requests
from datetime import datetime
class CustomWeather(models.Model):
    _name = 'custom.weather'
    _description = 'custom weather'

    city=fields.Char(string="City")
    temperature = fields.Char()
    description = fields.Char()
    last_update = fields.Datetime()

    @api.model
    def get_weather(self):
        print("ll")
        cityname="Kozhikode"
        # lat=11.258753
        # lon=75.780411
        # url = "https://api.openweathermap.org/data/2.5/weather?lat=11.258753&lon=75.780411&appid=6a14c63a4e0401281f0b9baa7a5bd94b"
        url="https://api.openweathermap.org/data/2.5/weather?q=feroke&appid=6a14c63a4e0401281f0b9baa7a5bd94b"

        print("url",url)

        res = requests.get(url)
        print(res)
        if res.status_code != 200:
            raise Exception(f"Weather API error: {res.text}")
        data = res.json()
        print(data)
        return data




