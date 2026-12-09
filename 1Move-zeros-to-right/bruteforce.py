def moves_zeros(nums):

    result = []
    for num in nums:
        if num != 0:
            result.append(num)

    zero_count = len(nums) - len(result)
    result.extend([0]*zero_count)

    for i in range(len(nums)):
        nums[i]=result[i]



if __name__ == "__main__":
    nums = [0,1,0,3,12]
    moves_zeros(nums)
    print(nums)


#Time complexity = O(n) for two phases (built the result, then copy it back).
#space complexity = O(n) for the seperate result array