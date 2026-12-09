def move_zeros(nums):
    insert_pos = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[insert_pos],nums[i] = nums[i],nums[insert_pos]
            insert_pos +=1 

if __name__ == "__main__":
    nums = [0,1,2,0,12]
    move_zeros(nums)
    print(nums)