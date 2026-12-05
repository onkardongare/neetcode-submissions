class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        carry = 1
        index = -1
        while abs(index) <= len(digits):
            add = digits[index] + carry
            if add > 9:
                digits[index] = add % 10
            else:
                digits[index] = add
                return digits
            index -= 1

        digits.insert(0, 1)
            
        return digits
