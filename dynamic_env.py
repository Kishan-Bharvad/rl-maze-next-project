import numpy as np
import gym
from gym import spaces
import pygame
from pygame import gfxdraw
class Maze_env:
    def __init__(self,size = 10,num_goal_states=5,row =10,col=10):
        self.state = (0, 0)
        self.size = size
        self.maze = self.create_maze(size)
#         self.distances = self.cal_distances(self.goal,self.maze,size)
        self.action_space = spaces.Discrete(n=4)
        self.action_space.action_meanings = {0: 'UP', 1: 'DOWN', 2: 'LEFT', 3: "RIGHT"}
        self.observation_space = spaces.MultiDiscrete([size, size])
        self.row = row
        self.col = col
        self.screen = None
        self.agent_transform = None
        self.size = size
        self.num_goal_states = num_goal_states
        self.goals = []
        self.generate_random_goals()
        
    def step(self,action):
        reward = self.compute_reward(self.state, action)
        self.state = self.get_next_state(self.state, action)
        done = self.state in self.goals
        if done== True:
            self.goals.remove(self.state)
            
            if not bool(self.goals):
                self.generate_random_goals()
          
        info = {}
        return self.state, reward, done, info
    
    def reset(self):
        self.state = (0,0)
        return self.state

    
    def get_next_state(self,state,action):
        if action == 0:
            next_state = (state[0] - 1, state[1])
        elif action == 3:                                   
            next_state = (state[0], state[1] + 1)
        elif action == 1:
            next_state = (state[0] + 1, state[1])
        elif action == 2:
            next_state = (state[0], state[1] - 1)
        else:
            raise ValueError("Action value not supported:", action)
        if next_state in self.maze[state]:
            return next_state
        return state
    
    def compute_reward(self,state,action):
        next_state = self.get_next_state(state, action)
        if next_state in self.goals:
            return 1
#             return - (self.distances[next_state] / self.distances.max())
        return -1 
#     float(state != self.goal)

    def generate_random_goals(self):
        for i in range(self.num_goal_states):
            j = False
            x, y = np.random.randint(0,self.size, 2)
            if not j:
                self.goals.append((x, y))
        return self.goals
                
                    
#     def cal_distances(self,goal,maze,size):
#         distances = np.full((size,size),np.inf)
#         visited = set()
#         distances[goal] = 0.0

#         while visited != set(maze):
#             sorted_distance = [(i // size, i % size) for i in distances.argsort(axis=None)] 
#             closest = next(x for x in sorted_distance if x not in visited)
#             visited.add(closest)

#             for neighbour in maze[closest]:
#                 distances[neighbour] = min(distances[neighbour], distances[closest] + 1)
#         return distances
    
    def create_maze(self,size):
        maze = {(row,col) : [(row-1,col),(row+1,col),(row,col-1),(row,col+1)] for row in range(size) for col in range(size)}
        left_edges = [[(row,0),(row,-1)] for row in range(size)]
        right_edges = [[(row,size-1),(row,size)] for row in range(size)]
        upper_edges = [[(0,col),(-1,col)] for col in range(size)]
        lower_edges = [[(size-1,col),(size,col)] for col in range(size)]
        
#         walls = [[(0,0),(1,0)],[(0,2),(0,3)],[(0,7),(0,8)],[(0,4),(1,4)],[(0,5),(1,5)],[(0,6),(1,6)],
#              [(1,5),(1,6)],[(1,6),(1,7)],[(1,8),(1,9)],[(1,1),(1,2)],[(1,3),(1,4)],[(1,1),(2,1)],
#              [(1,2),(2,2)],[(1,7),(2,7)],[(1,8),(2,8)],[(2,8),(2,9)],[(2,7),(3,7)],
#              [(2,6),(3,6)],[(2,5),(2,6)],[(2,4),(2,5)],[(2,3),(2,4)],[(2,3),(3,3)],
#              [(2,2),(2,3)],[(2,0),(2,1)],[(3,0),(3,1)],[(3,1),(3,2)],[(4,1),(4,2)],
#              [(4,1),(5,1)],[(3,2),(4,2)],[(3,3),(4,3)],[(3,4),(4,4)],[(3,5),(4,5)],
#              [(3,4),(3,5)],[(3,7),(3,8)],[(3,8),(4,8)],[(3,9),(4,9)],[(5,0),(5,1)],[(6,0),(6,1)],
#              [(7,0),(7,1)],[(8,0),(9,0)],[(5,1),(5,2)],[(6,1),(6,2)],[(7,1),(7,2)],[(8,1),(8,2)],
#              [(5,2),(5,3)],[(6,2),(6,3)],[(7,2),(8,2)],[(8,2),(9,2)],[(8,3),(9,3)],[(7,3),(8,3)],
#              [(6,3),(7,3)],[(4,3),(5,3)],[(5,4),(6,4)],[(5,4),(5,5)],[(4,4),(5,4)],
#              [(4,5),(4,6)],[(4,6),(4,7)],[(4,6),(5,6)],[(4,7),(5,7)],[(4,8),(5,8)],[(5,5),(6,5)],
#              [(5,6),(6,6)],[(5,6),(5,7)],[(5,8),(5,9)],[(6,7),(7,7)],[(6,8),(7,8)],
#              [(6,9),(7,9)],[(7,6),(7,7)],[(6,7),(6,8)],[(7,7),(8,7)],[(7,8),(8,8)],
#              [(9,7),(9,8)],[(8,6),(9,6)],[(8,5),(9,5)],[(7,4),(8,4)],[(7,4),(7,5)],[(8,4),(8,5)],
#              [(8,6),(8,7)],[(8,8),(8,9)],[(6,5),(6,6)],[(7,5),(7,6)],]

        obstacles = left_edges+right_edges+upper_edges+lower_edges
        
        for src, dst in obstacles:
            maze[src].remove(dst)

            if dst in maze:
                maze[dst].remove(src)
        return maze
    
    def render(self,mode):
        assert mode in ['human','rbg_array']

        screen_size = 600
        scale = screen_size / 10

        if self.screen is None:
            pygame.init()
            self.screen = pygame.Surface((screen_size, screen_size))

        surf = pygame.Surface((screen_size, screen_size))     
        surf.fill((22, 36, 71))


        for row in range(10):
            for col in range(10):

                state = (row, col)
                for next_state in [(row + 1, col), (row - 1, col), (row, col + 1), (row, col - 1)]:
                    if next_state not in self.maze[state]:
                        pass

                        # pygame.draw.line(self.screen,pygame.Color('black'),(0,60),(60,60),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(0,540),(60,540),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(180,0),(180,60),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(60,120),(60,240),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(60,300),(60,480),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(60,120),(180,120),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(120,60),(120,120),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(60,300),(120,300),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(120,180),(120,540),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(120,240),(360,240),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(240,60),(420,60),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(420,120),(540,120),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(360,300),(540,300),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(240,360),(420,360),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(120,480),(300,480),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(120,540),(240,540),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(300,540),(420,540),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(420,480),(540,480),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(180,120),(180,180),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(300,120),(300,240),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(360,60),(360,180),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(480,0),(480,60),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(540,60),(540,180),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(480,240),(600,240),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(540,300),(540,360),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(480,360),(480,420),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(420,420),(600,420),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(420,420),(420,540),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(480,540),(480,600),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(300,420),(300,540),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(300,300),(300,360),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(180,300),(180,420),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(180,420),(240,420),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(180,180),(240,180),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(540,480),(540,540),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(480,180),(480,240),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(420,240),(420,360),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(420,60),(420,120),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(360,240),(360,300),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(180,300),(300,300),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(240,60),(240,180),10)
                        # pygame.draw.line(self.screen,pygame.Color('black'),(360,180),(480,180),10)


#                         row_diff, col_diff = np.subtract(next_state, state)
#                         left = (col + (col_diff > 0)) * scale - 2 * (col_diff != 0)
#                         right = ((col + 1) - (col_diff < 0)) * scale + 2 * (col_diff != 0)
#                         top = (10 - (row + (row_diff > 0))) * scale - 2 * (row_diff != 0)
#                         bottom = (10 - ((row + 1) - (row_diff < 0))) * scale + 2 * (row_diff != 0)

#                         gfxdraw.filled_polygon(surf, [(left, bottom), (left, top), (right, top), (right, bottom)], (255, 255, 255))

        # left, right, top, bottom = scale * 4 + 10, scale * 5 - 10, scale - 10, 10
        # gfxdraw.filled_polygon(surf, [(left, bottom), (left, top), (right, top), (right, bottom)], (40, 199, 172))

        agent_row = int(screen_size - scale * (self.state[0] + .5))
        agent_col = int(scale * (self.state[1] + .5))
        gfxdraw.filled_circle(surf, agent_col, agent_row, int(scale * .6 / 2), (228, 63, 90))

        surf = pygame.transform.flip(surf, False, True)
        self.screen.blit(surf, (0, 0))

        return np.transpose(np.array(pygame.surfarray.pixels3d(self.screen)), axes=(1, 0, 2))
    

    def simulate_step(self, state, action):
        reward = self.compute_reward(state, action)
        next_state = self.get_next_state(state, action)
        done = next_state == self.goal
        info = {}
        return next_state, reward, done, info
        
