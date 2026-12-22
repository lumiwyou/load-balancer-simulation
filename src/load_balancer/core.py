"""
src/load_balancer/core.py - Network Load Balancer Simulation Core

Prioritizs and assigns incoming requests to upstream servers using different algorithms.

Usage:
        from load_balancer import LoadBalancer

Author: Lumi Hyväri <lumi.hyvari@gmail.com>
Created: 
License: MIT
"""

from .config import Config
from .server import Server
from .network import Network

class LoadBalancer:
