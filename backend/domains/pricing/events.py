EVENTS=["pricing.created","pricing.updated","pricing.deleted"]
def emit(name,payload,bus=None):
    assert name in EVENTS, name
    if bus: bus.publish(name,payload)
    return {"event":name,"payload":payload}
