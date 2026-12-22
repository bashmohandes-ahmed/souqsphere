EVENTS=["giftcards.created","giftcards.updated","giftcards.deleted"]
def emit(name,payload,bus=None):
    assert name in EVENTS, name
    if bus: bus.publish(name,payload)
    return {"event":name,"payload":payload}
