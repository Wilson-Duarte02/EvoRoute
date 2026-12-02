import math
import random

from evoroute.core import city

from GA_Methods.selectionMethods import SelectionMethods as selection
from Genetic_Algorithms.abstractGA import AbstractGA

class SearchMethods():

    def a_star_search(self, start, goal):

        current_cost = 0
        heuristic_estimate = math.dist([start.x, start.y], [goal.x, goal.y])
        estimated_cost_function = current_cost + heuristic_estimate

        current_node = {
            "node_pose": start,
            "current_cost": current_cost,
            "euclidean_cost": heuristic_estimate,
            "cost_function": estimated_cost_function
        }

        frontiers = [current_node]
        explored = []

        while frontiers:

            if current_node["node_pose"] == goal:
                current_cost = current_node["current_cost"]
                return current_cost
            
            explored.append(current_node["node_pose"])
            
            cost_functions = []
            
            for index, node in enumerate(frontiers):
                cost_functions.append(node['cost_function'])
                sorted_cost_functions = sorted(cost_functions)
                min_cost_node = next(filter(lambda x: x["cost_function"] == sorted_cost_functions[0], frontiers), None)
                frontiers.pop(frontiers.index(min_cost_node))
            
            min_cost_node_pose = min_cost_node["node_pose"]
            min_cost_node_heuristic_cost = min_cost_node["euclidean_cost"]

            for actions in self.world.get_actions(min_cost_node_pose):

                neighbor_heuristic_cost = math.dist([actions.x, actions.y], [goal.x, goal.y])
                neighbor_cost_function = (current_cost + 1) + neighbor_heuristic_cost
                
                if actions == goal:
                    return current_cost + 1
                elif neighbor_heuristic_cost <= min_cost_node_heuristic_cost and actions not in explored:
                    
                    current_node.update({"node_pose": actions})
                    current_node.update({"current_cost": current_cost + 1})
                    current_node.update({"euclidean_cost": neighbor_heuristic_cost})
                    current_node.update({"cost_function": neighbor_cost_function})

                    frontiers.append(current_node)

                    current_cost += 1
                    break
                elif actions not in explored:
                    explored.append(actions)
                else:
                    continue