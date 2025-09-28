class EepromProject:
    def __init__(self, data):
        self.data = data
        self.header = data[:9]
        self.header_sum = 0
        self.region1 = self.get_region(0)
        self.region2 = self.get_region(2)

    def check_header_checksum(self, header, header_sum):
        for item in header: 
            if isinstance(item, int):
                header_sum += item
            elif isinstance(item, str):
                header += ord(item)
        if header_sum % 256 == 0:
            print("Header checksum is correct")
        else:
            print("Header checksum is inccorect")

    def get_region(self, region_index):
        start = self.header[region_index]
        if start == 0:
            return []
        region = []
        i = start
        while i < len(self.data):
            length = self.data[i]
            entry = self.data[i + 1:i + 1 + length]
            region.extend([length] + entry)
            i = i + 1 + length
            if isinstance(self.data[i], int):
                region.append(self.data[i])
                break
        return region

    def check_region_checksum(self, region):
        region_sum = 0
        for item in region:
            if isinstance(item, int):
                region_sum += item
            elif isinstance(item, str):
                region_sum += ord(item)
        if region_sum % 256 == 0:
            print("Region checksum is correct")
        else:
            print("Region checksum is incorrect")

with open("data1.txt.txt", "r") as f:
    alldata = f.read()

blocks = alldata.strip().split("\n\n")

def parse_block(block):
    result = []
    for line in block.strip().splitlines():
        for item in line.strip().split():
            try:
                result.append(int(item))
            except ValueError:
               result.append(item)
    return result

parsed_data_1 = parse_block(blocks[0])
parsed_data_2 = parse_block(blocks[1])
parsed_data_3 = parse_block(blocks[2])
parsed_data_4 = parse_block(blocks[3])

print(parsed_data_1)
eeprom_1 = EepromProject(parsed_data_1)
eeprom_1.check_header_checksum(eeprom_1.header, eeprom_1.header_sum)
eeprom_2 = EepromProject(parsed_data_2)
eeprom_2.check_region_checksum(eeprom_2.region2)


