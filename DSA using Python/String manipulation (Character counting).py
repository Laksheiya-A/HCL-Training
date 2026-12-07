# String manipulation

# Given a string, compress it by replacing consecutive repeating characters with the character followed by its count (e.g., "aaabb" → "a3b2")

# Approach: Character counting

def compress_string(s):
    result = ""
    count = 1
    for i in range(len(s) - 1):
        if s[i] == s[i + 1]:
            count += 1
        else:
            result += s[i] + str(count)
            count = 1
    if s:
        result += s[-1] + str(count)
    return result

s = "aaabb"
print("Compressed String:", compress_string(s))
