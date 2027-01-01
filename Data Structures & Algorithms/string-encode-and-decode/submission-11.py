class Solution:

    def encode(self, strs: List[str]) -> str:
        enc_ls=[]
        for word in strs:
            enc_ls.append(str(len(word)))
            enc_ls.append("#")
            enc_ls.append(word)
        return "".join(enc_ls)
    def decode(self, s: str) -> List[str]:
        dec_list=[]
        i=0
        while i<len(s):
            j=i
            while s[j]!="#":
                j+=1
            length=int(s[i:j])
            i=j+1
            j=i+length
            dec_list.append(s[i:j])
            i=j
        return dec_list