# 1. Hulpie AI Buddie for whom and why social/wellbeing organisations should acquire it

Hulpie is a Claude AI Agent tool which acts as the first point of contacts for victims of domestic abuse.
It is an agent installed at the site's first landing page in order to retrieve basic information about:

- The nearest location to get help about domestic violence (need a dummy database to demo this)
- Determines the level of urgency, to determine the most appropriate course of action for the visitor (1: is your life now at risk? if yes, call 112, 2: otherwise: it asks for postcode , check database for nearest helppoint, provide reply to the visitor's site)

## Hulpie's Stack

- Clause API
- Claude Python SDK
- MCP connected to internal's database (dummy for the moment) to Claude Host
- Claude Host (Tested first via terminal, no website in first MVP)

## Goals to achieve for first MVP

Use cases:

- User is prompted by Hulpie: Do you need info about the nearest safety point or are you in inmediate danger?
- User receives an appropriate answer depending on the level of emergency noted in point 1 above.

## Extended version goals

As an addon to the AI agent, Hulpie could also write to the database under table "Call requests Hulpie Chat" in order to help internal staff to follow-up with victims.

- User can request, as optional, to be called by a member of staff, user can leave phone number, postcode and name.
- User can receive advice to get out of the situation such as moving out to family or friends, if pets are also in the house will also be advised to take them with her/him due to the danger that this represents for them as well.
