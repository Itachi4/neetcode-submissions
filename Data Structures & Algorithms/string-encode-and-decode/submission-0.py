class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""

        # Store each string with its length and a delimiter
        for word in strs:
            encoded += str(len(word))
            encoded += ","
            encoded += word

        return encoded

    def decode(self, s: str) -> List[str]:
        strs = []
        i = 0

        # Continue until the entire encoded string is processed
        while i < len(s):
            j = i

            # Find the comma marking the end of the length
            while s[j] != ",":
                j += 1

            # Extract the length and convert it into an integer
            length = int(s[i:j])

            # Extract exactly 'length' characters after the comma
            word = s[j + 1 : j + 1 + length]

            # Add the decoded word to the output list
            strs.append(word)

            # Move to the beginning of the next length
            i = j + 1 + length

        return strs