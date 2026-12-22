class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for i, n in enumerate(strs):
            output = f"{output}:/):{n}"
        return output
            

    def decode(self, s: str) -> List[str]:
        output = s.split(f":/):")
        output.pop(0)
        return(output)
