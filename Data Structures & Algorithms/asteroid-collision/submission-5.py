class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for asteroid in asteroids:
            if asteroid > 0:
                stack.append(asteroid)
            else:
                while stack and stack[-1] > 0 and stack[-1] < -asteroid:
                    stack.pop()
                    
                if stack and stack[-1] == -asteroid:
                    stack.pop()
                elif not stack or stack[-1] < 0:
                    stack.append(asteroid)
        return stack





















        





        # for asteroid in asteroids:
        #     colision = asteroid if asteroid < 0 else 0
            
        #     while stack and colision <= 0:
        #         incoming_asteroid = stack.pop()
        #         colision = incoming_asteroid + colision
        #         print(colision)

        #         if colision > 0:
        #             stack.append(incoming_asteroid)

        #     if colision != 0:
        #         if colision < 0:
        #             stack.append(colision)
        #     else:
        #         stack.append(asteroid)

        # return stack
            


        #     while stack and asteroid < 0:
        #         incoming_asteroid = stack.pop()
        #         asteroid = incoming_asteroid + asteroid
        #         if asteroid > 0:
        #             stack.append(incoming_asteroid)

        #     if asteroid != 0:
        #         stack.append(asteroid)
            
        #     print(stack)
        # return stack