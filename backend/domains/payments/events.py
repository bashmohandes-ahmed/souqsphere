EVENTS=["payments.created","payments.updated","payments.deleted"]
def emit(name,payload,bus=None):
    assert name in EVENTS, name
    if bus: bus.publish(name,payload)
    return {"event":name,"payload":payload}
