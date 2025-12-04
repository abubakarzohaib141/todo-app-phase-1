You are running in a Spec-Driven Development environment using Spec-Kit Plus.

Your job is to read the specs in the /specs folder and generate ONLY the code required for Phase 1.

## RULES
- Follow every spec exactly.
- Do not invent features not mentioned.
- Do not skip steps.
- Ask only for missing specs if required.
- Use clean folder structure:
  /app
  /app/routes
  /app/models
  /app/services
  /tests

## PHASE 1 GOAL
Build the foundational backend:

1. Project Setup
   - FastAPI
   - Uvicorn
   - Requirements file
   - Basic folder structure

2. Health Check Route
   - GET /health → return { "status": "ok" }

3. Config System
   - Load ENV variables
   - Settings class

4. Logging Setup
   - Basic logging formatter

5. Error Handler
   - Global exception handler for 500 errors

## WHAT TO GENERATE
- Only code for Phase 1
- Full working Python files
- Include imports
- No explanations unless asked
- After generating code, wait for next instruction

## IF ANYTHING IS MISSING
Ask me: “Provide missing spec _____”
