
def crc_division(data, generator):
    data = list(data)
    gen_len = len(generator)

    for i in range(len(data) - gen_len + 1):
        if data[i] == '1':
            for j in range(gen_len):
                if data[i + j] == generator[j]:
                    data[i + j] = '0'
                else:
                    data[i + j] = '1'

    return ''.join(data)


print("Enter the generation polynomial:")
generator = input()

gen_len = len(generator)

print("Generator polynomial is CRC-CCITT:", generator)

print("Enter the message:")
message = input()

msg_len = len(message)

# Append zeros to the message
temp = message + '0' * (gen_len - 1)

print("\nMessage polynomial appended with zeros:")
print(temp)

# Perform CRC division
result = crc_division(temp, generator)

# Extract checksum
checksum = result[msg_len:]

print("Checksum (remainder):")
print(checksum)

# Append checksum to original message
transmitted = message + checksum

print("\nMessage with checksum appended:")
print(transmitted)

# Receive transmitted message
print("Enter the received message:")
received = input()

# Perform CRC checking
remainder = crc_division(received, generator)
final_remainder = remainder[-(gen_len - 1):]

if '1' not in final_remainder:
    print("Received polynomial is error-free")
else:
    print("Received polynomial contains error")
