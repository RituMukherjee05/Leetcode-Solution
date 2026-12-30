class Solution(object):
    def isValid(self, string):
        """
        :type s: str
        :rtype: bool
        """
        s=[]
        for char in string:
            if char=='(' or char=='{' or char=='[':
                s.append(char)
            else:   
                if not s:
                    return False
                top = s.pop()
                if char==')' and top!='(':
                    return False
                elif char==']' and top!='[':
                    return False
                elif char=='}' and top!='{':
                    return False
        return len(s)==0