import torch
import torch.nn as nn

class TradingPolicy(nn.Module):
    """Deep RL policy network for trading decision making."""
    def __init__(self, state_dim=10, action_dim=3):
        super(TradingPolicy, self).__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, action_dim),
            nn.Softmax(dim=-1)
        )

    def forward(self, state):
        return self.net(state)

if __name__ == "__main__":
    policy = TradingPolicy()
    print("Trading Policy Network initialized.")
