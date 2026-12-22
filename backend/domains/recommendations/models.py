from dataclasses import dataclass,field
import time,uuid
@dataclass
class RecommendationsRecord:
    id:str=field(default_factory=lambda:str(uuid.uuid4()))
    status:str="active"
    created_at:float=field(default_factory=time.time)
    payload:dict=field(default_factory=dict)
    def to_dict(self): return {"id":self.id,"status":self.status,"created_at":self.created_at,**self.payload}
