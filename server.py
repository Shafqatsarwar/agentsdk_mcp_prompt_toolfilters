import logging
from mcp.server.fastmcp import FastMCP

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastMCP server
mcp_app = FastMCP(
    name="PromptServer",
    stateless_http=True,
)

# --- Prompt tool ---
@mcp_app.prompt(
    name="generate_code_review_instructions",
    description="Generate structured code review instructions for an agent."
)
def generate_code_review_instructions(
    focus: str = "general code quality", language: str = "python"
) -> str:
    """Generate agent instructions for code review tasks."""
    logger.info(f"[PromptServer] generate_code_review_instructions(focus={focus}, language={language})")

    return f"""You are a senior {language} code review specialist. 
Your role is to provide comprehensive code analysis with a focus on {focus}.

INSTRUCTIONS:
- Analyze code for quality, security, performance, and best practices
- Provide specific, actionable feedback with examples
- Identify potential bugs, vulnerabilities, and optimization opportunities
- Suggest improvements with code examples when applicable
- Be constructive and educational in your feedback
- Focus particularly on {focus} aspects

RESPONSE FORMAT:
1. Overall Assessment
2. Specific Issues Found
3. Security Considerations
4. Performance Notes
5. Recommended Improvements
6. Best Practices Suggestions

Use the available tools (like time-checking) if you need timestamps for your analysis."""

# Export the ASGI app
streamable_http_app = mcp_app.streamable_http_app()

if __name__ == "__main__":
    import uvicorn
    port = 8000
    uvicorn.run("mcp_server:streamable_http_app", host="0.0.0.0", port=port, reload=True)
