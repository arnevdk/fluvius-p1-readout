#!/usr/bin/python3

# This script will read data from serial connected to the digital meter P1 port

# Created by Jens Depuydt
# https://www.jensd.be
# https://github.com/jensdepuydt

import serial
import sys
import crcmod.predefined
import re
import pandas as pd
from p1_readout.obis_codes import OBIS_CODES

def check_crc(p1telegram):
    # check CRC16 checksum of telegram and return False if not matching
    # split telegram in contents and CRC16 checksum (format:contents!crc)
    for match in re.compile(b'\r\n(?=!)').finditer(p1telegram):
        p1contents = p1telegram[:match.end() + 1]
        # CRC is in hex, so we need to make sure the format is correct
        givencrc = hex(int(p1telegram[match.end() + 1:].decode('ascii').strip(), 16))
    # calculate checksum of the contents
    calccrc = hex(crcmod.predefined.mkPredefinedCrcFun('crc16')(p1contents))
    # check if given and calculated match
    if givencrc != calccrc:
        return False
    return True


def parse_telegram_line(p1line):
    # parse a single line of the telegram and try to get relevant data from it
    unit = ""
    timestamp = ""
    # get OBIS code from line (format:OBIS(value)
    obis = p1line.split("(")[0]
    # check if OBIS code is something we know and parse it
    if obis in OBIS_CODES:
        # get values from line.
        # format:OBIS(value), gas: OBIS(timestamp)(value)
        values = re.findall(r'\(.*?\)', p1line)
        value = values[0][1:-1]
        # timestamp requires removal of last char
        if obis == "0-0:1.0.0" or len(values) > 1:
            value = value[:-1]
        # report of connected gas-meter...
        if len(values) > 1:
            timestamp = value
            value = values[1][1:-1]
        # serial numbers need different parsing: (hex to ascii)
        if "96.1.1" in obis:
            value = bytearray.fromhex(value).decode()
        else:
            # separate value and unit (format:value*unit)
            lvalue = value.split("*")
            value = float(lvalue[0])
            if len(lvalue) > 1:
                unit = lvalue[1]
        # return result in tuple: description,value,unit,timestamp
        return (OBIS_CODES[obis], value, unit)
    else:
        return ()


def read_p1(ser):
    p1telegram = bytearray()

    while True:
        p1line = ser.readline()
        # Keep reading until telegram start token is read
        if "/" in p1line.decode('ascii'):
            p1telegram = bytearray()
        # Start updating the telegram contents
        p1telegram.extend(p1line)
        # Stop reading when the telegram stop token is read
        if "!" in p1line.decode('ascii'):
            break

    if check_crc(p1telegram):
        # parse telegram contents, line by line
        output = []
        for line in p1telegram.split(b'\r\n'):
            r = parse_telegram_line(line.decode('ascii'))
            if r:
                output.append(r)
    else:
        output=read_p1(ser)

    # Format data as dataframe
    df = pd.DataFrame(output, columns=["measurement", "value", "unit"])
    df = df.set_index(df.measurement)
    return df


        
if __name__ == '__main__':
    serialport = '/dev/ttyUSB0'
    with  serial.Serial(serialport, 115200, xonxoff=1) as ser:
        df = read_p1(ser)
        print(df)

