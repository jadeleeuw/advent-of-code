def is_valid_sub_barcode(sub_barcode: str, full_barcode: str) -> bool:
    for index, char in enumerate(full_barcode):
        normalized_index = index % len(sub_barcode)
        char_from_sub_barcode = sub_barcode[normalized_index]
        if char == '?':
            continue
        if char_from_sub_barcode == '?':
            sub_barcode = sub_barcode[:normalized_index] + char + sub_barcode[normalized_index+1:]
            continue
        if char != char_from_sub_barcode:
            return False

    return True

def find_sub_barcode(barcode: str) -> str:
    if is_valid_sub_barcode(barcode[0], barcode):
        return barcode[0]

    for barcode_length in range(2, len(barcode) + 1):
        for i in range(len(barcode) - barcode_length):
            sub_barcode = barcode[i:i+barcode_length]
            if is_valid_sub_barcode(sub_barcode, barcode):
                return sub_barcode
    return barcode

def part_1():
    with open('resources/04.txt') as file:
        total_length = 0
        for barcode in file:
            sub_barcode = find_sub_barcode(barcode.strip())
            total_length += len(sub_barcode)

    print(total_length)

def part_2():
    with open('resources/04.txt') as file:
        all_barcodes = [barcode.strip() for barcode in file]
        total_barcode = "".join(all_barcodes)
        sub_barcode = find_sub_barcode(total_barcode)
        print(sub_barcode)
        print(len(sub_barcode))

part_1()
part_2()