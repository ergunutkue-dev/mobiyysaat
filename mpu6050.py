import machine

class MPU6050:
    def __init__(self, i2c, addr=0x68):
        self.i2c = i2c
        self.addr = addr
        self.i2c.start()
        self.i2c.writeto(self.addr, bytearray([0x6B, 0]))
        self.i2c.stop()

    def get_raw_values(self):
        self.i2c.start()
        raw_ints = self.i2c.readfrom_mem(self.addr, 0x3B, 14)
        self.i2c.stop()
        
        vals = {}
        vals["AcX"] = self.bytes_toint(raw_ints[0], raw_ints[1])
        vals["AcY"] = self.bytes_toint(raw_ints[2], raw_ints[3])
        vals["AcZ"] = self.bytes_toint(raw_ints[4], raw_ints[5])
        return vals

    def get_values(self):
        return self.get_raw_values()

    def bytes_toint(self, firstbyte, secondbyte):
        if not firstbyte & 0x80:
            return firstbyte << 8 | secondbyte
        return - (((firstbyte ^ 255) << 8) | (secondbyte ^ 255) + 1)
