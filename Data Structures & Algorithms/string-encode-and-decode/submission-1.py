class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for i in strs:
            length = len(i)
            encoded_string += str(length) + "!"
            encoded_string += i
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        while s:
            length = ""
            while s[0] != "!":
                length += s[0]
                s = s[1:]
            
            length = int(length)
            s = s[1:]
            decoded_strs.append(s[:length])
            s = s[length:]

        return decoded_strs