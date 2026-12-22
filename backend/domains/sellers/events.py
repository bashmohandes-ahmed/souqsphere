EVENTS=["sellers.created","sellers.updated","sellers.deleted"]
def emit(name,payload,bus=None):
    assert name in EVENTS, name
    if bus: bus.publish(name,payload)
    return {"event":name,"payload":payload}
