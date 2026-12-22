from dataclasses import dataclass

@dataclass
class Config:
    # ...
    default_server_count: int = 10
    default_client_count: int = 100
