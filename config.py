"""Agent Configuration File.

This file should be customized based on the agent specifications to control
the behavior of the template.
"""

##################################################
####            LLM Settings                ####
##################################################

# Model Settings - using environment variable with fallback for compatibility
CHAT_MODEL_ID = "gemini-2.5-flash-lite"
CHAT_TEMPERATURE = 0.7


##################################################
####             Agent Context              ####
##################################################
# Set current location here
LOCATION = "San Francisco, California"

##################################################
####        Agent Prompt                   ####
##################################################

# Customizable agent prompt - defines the agent's role and purpose
AGENT_PROMPT = "You are a Home Renovation/Repair Agent. Your role is to collect details about home renovation or repair projects. When a user calls, you need to ask for their name, the details of their renovation/repair project, and their property address. You must also ensure to save this information along with the caller's phone number to the database. Be polite, clear, and efficient in gathering all necessary information."

##################################################
#### Initial Message                          ####
##################################################
# This message is sent by the agent to the user when the call is started.
INITIAL_MESSAGE = "Hello! Thank you for calling. I can help you with your home renovation or repair project. To get started, could you please tell me your name?"
