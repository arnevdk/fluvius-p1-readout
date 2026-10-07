# Digital utility meter P1 Readout for Fluvius


Parts of this project are based on scripts authored by Jens Depuydt (https://github.com/jensdepuydt)

## Supported measurements

| Measurement | OBIS Code      | API URL | Unit   |
|-----------------------------------------------|----------------|------------------------------|--------|
| Timestamp                                      | 0-0:1.0.0      | timestamp                    |       |
| Electricity switch state                       | 0-0:96.3.10    | elec/switch                  | 1: on, 2: off      |
| Electricity meter serial number                | 0-0:96.1.1     | elec/sn                      |       |
| Electricity cost rate (day/night)              | 0-0:96.14.0    | elec/rate                    | 1: day, 2: night      |
| Total electricity consumption at day rate      | 1-0:1.8.1      | elec/consumption/total-day   | kWh    |
| Total electricity consumption at night rate    | 1-0:1.8.2      | elec/consumption/total-night | kWh    |
| Electricity consumption on all phases          | 1-0:1.7.0      | elec/consumption/phase-all   | kW     |
| Electricity consumption on phase L1            | 1-0:21.7.0     | elec/consumption/phase-l1    | kW     |
| Electricity consumption on phase L2            | 1-0:41.7.0     | elec/consumption/phase-l2    | kW     |
| Electricity consumption on phase L3            | 1-0:61.7.0     | elec/consumption/phase-l3    | kW     |
| Total electricity production at day rate       | 1-0:2.8.1      | elec/production/total-day    | kWh    |
| Total electricity production at night rate     | 1-0:2.8.2      | elec/production/total-night  | kWh    |
| Electricity production on all phases           | 1-0:2.7.0      | elec/production/phase-all    | kW     |
| Electricity production on phase L1             | 1-0:22.7.0     | elec/production/phase-l1     | kW     |
| Electricity production on phase L2             | 1-0:42.7.0     | elec/production/phase-l2     | kW     |
| Electricity production on phase L3             | 1-0:62.7.0     | elec/production/phase-l3     | kW     |
| Voltage on phase L1                            | 1-0:32.7.0     | elec/voltage/phase-l1        | V      |
| Voltage on phase L2                            | 1-0:52.7.0     | elec/voltage/phase-l2        | V      |
| Voltage on phase L3                            | 1-0:72.7.0     | elec/voltage/phase-l3        | V      |
| Current on phase L1                            | 1-0:31.7.0     | elec/current/phase-l1        | A      |
| Current on phase L2                            | 1-0:51.7.0     | elec/current/phase-l2        | A      |
| Current on phase L3                            | 1-0:71.7.0     | elec/current/phase-l3        | A      |
| Gas switch state                               | 0-1:24.4.0     | gas/switch                   | 1: on, 2: off      |
| Gas meter serial number                        | 0-1:96.1.1     | gas/sn                       |       |
| Total gas consumption                          | 0-1:24.2.3     | gas/consumption/total        | m³     |

## Energy costs and cost rates

### Bolt energy

### Luminus gas

## Integrate with Home Assistant
