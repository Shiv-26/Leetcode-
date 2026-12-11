class Solution(object):
    def carFleet(self, target, position, speed):
        """
        :type target: int
        :type position: List[int]
        :type speed: List[int]
        :rtype: int
        """
        # Pair (position, speed) and sort descending by position (closest to target first)
        cars = sorted(zip(position, speed), reverse=True)
        
        fleets = 0
        slowest_time = 0.0  # Arrival time of the fleet currently leading behind/at target
        
        for pos, spd in cars:
            time_to_target = float(target - pos) / spd
            # If this car arrives later than the fleet ahead, it cannot catch up -> new fleet
            if time_to_target > slowest_time:
                fleets += 1
                slowest_time = time_to_target
                
        return fleets