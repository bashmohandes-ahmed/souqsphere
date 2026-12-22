def validate_recommendations(payload:dict)->list[str]:
    errors=[]
    if not isinstance(payload,dict): return ["payload must be an object"]
    if "email" in payload and "@" not in str(payload["email"]): errors.append("invalid email")
    if payload.get("quantity",1)<0: errors.append("quantity must be >= 0")
    return errors
