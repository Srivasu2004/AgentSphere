
from datetime import datetime


def run_agent(role, instruction):

    instruction = instruction.strip()

    if not instruction:
        return "Please provide an instruction."

    role = role.lower()

    timestamp = datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )

    if role == "research":

        result = f"""
RESEARCH AGENT REPORT

Date: {timestamp}

Task:
{instruction}

Research workflow:

1. Define the research objective.
2. Identify the important topics.
3. Divide the task into smaller questions.
4. Identify reliable information sources.
5. Compare and organize findings.
6. Prepare a final research report.

Expected output:
A structured research document containing
an introduction, key findings, analysis,
and conclusion.

Note:
This local agent creates a research plan.
It does not independently browse the internet.
"""

    elif role == "writer":

        result = f"""
WRITING AGENT REPORT

Date: {timestamp}

Topic:
{instruction}

Suggested document structure:

1. Title
2. Introduction
3. Main Content
4. Important Points
5. Examples
6. Conclusion

Writing guidelines:

- Use clear and professional language.
- Maintain a logical structure.
- Avoid unnecessary repetition.
- Include relevant examples.

Output:
A structured writing draft based on your task.
"""

    elif role == "analyst":

        result = f"""
DATA ANALYST AGENT REPORT

Date: {timestamp}

Analysis request:
{instruction}

Analysis workflow:

1. Understand the business problem.
2. Identify required data.
3. Check data quality.
4. Identify relevant KPIs.
5. Analyze trends and patterns.
6. Prepare actionable recommendations.

Suggested KPIs:

- Total records
- Growth percentage
- Average performance
- Category-wise comparison
- Trends over time

Output:
A proposed data analysis plan.
Actual numerical analysis requires input data.
"""

    elif role == "developer":

        result = f"""
DEVELOPER AGENT REPORT

Date: {timestamp}

Development task:
{instruction}

Development workflow:

1. Understand requirements.
2. Design the application architecture.
3. Identify required modules.
4. Select suitable technologies.
5. Implement the functionality.
6. Test the application.
7. Fix errors and optimize performance.
8. Prepare documentation.

Suggested project components:

- Application interface
- Business logic
- Database layer
- Authentication
- Testing
- Documentation

Output:
A structured software development plan.
"""

    else:

        result = f"""
GENERAL ASSISTANT AGENT

Date: {timestamp}

User instruction:
{instruction}

Execution summary:

1. Understand the requested task.
2. Identify the expected output.
3. Divide the work into steps.
4. Prepare a structured response.
5. Review the result.

Output:
Task processed by the local AgentSphere engine.
"""

    return result.strip()
