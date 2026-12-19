from typing import Callable
from IPython import display
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import seaborn as sns
import gym
import torch
import numpy as np


def test_agent(env: gym.Env, policy, episodes: int = 10) -> None:
    plt.figure(figsize=(8, 8))
    for episode in range(episodes):
        state = env.reset()
        done = False
        img = plt.imshow(env.render(mode='human'))
        while not done:
            p = policy(state)
            if isinstance(p, np.ndarray):
                action = np.random.choice(4, p=p)
            else:
                action = p
            next_state, _, done, _ = env.step(action)
            img.set_data(env.render(mode='human'))
            # plt.axis('off')
            display.display(plt.gcf())
            display.clear_output(wait=True)
            state = next_state
        print(f'state {state} and action {action}')
        
        
def result(env,action_values):
    state = env.reset()
    img = plt.imshow(env.render(mode='human'))
    while True:
        next_state,reward,done,_ = env.step(np.argmax(action_values[state[0]][state[1]]))
        state = next_state
        img.set_data(env.render(mode='human'))
        plt.axis('off')
        display.display(plt.gcf())
        display.clear_output(wait=True)
        if done == True:
#             print(f'state {state}')
            break
#         print(f'state {state}')

from typing import Callable
from IPython import display
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import seaborn as sns
import gym
import torch
import numpy as np


def test_agent(env: gym.Env, policy, episodes: int = 10) -> None:
    plt.figure(figsize=(8, 8))
    for episode in range(episodes):
        state = env.reset()
        done = False
        img = plt.imshow(env.render(mode='human'))
        while not done:
            p = policy(state)
            
            if isinstance(p, np.ndarray):
                action = np.random.choice(4, p=p)
                
            else:
                action = p
            next_state, _, done, _ = env.step(action)
            img.set_data(env.render(mode='human'))
            # plt.axis('off')
            display.display(plt.gcf())
            display.clear_output(wait=True)
            state = next_state
#             print(f'policy(state)  : {p}')
        print(f'state {state} and action {action}')
    
def result(env,action_values):
    state = env.reset()
    img = plt.imshow(env.render(mode='human'))
    while True:
        next_state,reward,done,_ = env.step(np.argmax(action_values[state[0]][state[1]]))
        state = next_state
        img.set_data(env.render(mode='human'))
        plt.axis('off')
        display.display(plt.gcf())
        display.clear_output(wait=True)
        if done == True:
#             print(f'state {state}')
            break
#         print(f'state {state}')
