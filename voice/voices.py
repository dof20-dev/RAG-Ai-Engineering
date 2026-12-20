AGENT_VOICES = {
    "mentor": "eugene",
    "default": "eugene",
}


def voice_for(agent_name):
    return AGENT_VOICES.get(agent_name, AGENT_VOICES["default"])