
import streamlit as st
from datetime import datetime

from database import (
    initialize_database,
    get_agents,
    add_agent,
    update_agent,
    delete_agent,
    create_task,
    get_tasks,
    get_statistics
)

from agent_engine import run_agent


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AgentSphere | AI Agent Platform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# INITIALIZE DATABASE
# ==================================================

initialize_database()


# ==================================================
# CUSTOM THEME AND CSS
# ==================================================

st.markdown("""
<style>

/* MAIN APPLICATION */

.stApp {
    background: linear-gradient(
        135deg,
        #0b1020 0%,
        #111a32 50%,
        #17142c 100%
    );
    color: #f1f5f9;
}

/* MAIN CONTENT */

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #11182d,
        #17142d
    );
    border-right: 1px solid #293451;
}

[data-testid="stSidebar"] h1 {
    color: #a78bfa;
}

/* HEADINGS */

h1, h2, h3 {
    color: #f8fafc !important;
    font-weight: 700 !important;
}

p, label {
    color: #cbd5e1;
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #1b2945,
        #252044
    );
    border: 1px solid #39466b;
    border-radius: 16px;
    padding: 22px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.20);
}

[data-testid="stMetricLabel"] {
    color: #b8c5df !important;
}

[data-testid="stMetricValue"] {
    color: #a78bfa !important;
    font-size: 32px !important;
    font-weight: bold;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        90deg,
        #6366f1,
        #8b5cf6
    );
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: 600;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #4f46e5,
        #7c3aed
    );
    color: white;
    border: none;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background-color: #18233b;
    color: #ffffff;
    border-radius: 9px;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label {
    color: #dbeafe !important;
}

/* AGENT CARDS */

.agent-card {
    background: linear-gradient(
        135deg,
        #1c2944,
        #252044
    );
    border: 1px solid #3b4770;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 15px;
}

/* HERO SECTION */

.hero {
    background: linear-gradient(
        120deg,
        #312e81,
        #5b21b6,
        #4338ca
    );
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 25px;
    box-shadow: 0 8px 30px rgba(79,70,229,0.20);
}

.hero h1 {
    color: white !important;
    font-size: 34px;
}

.hero p {
    color: #e0e7ff;
    font-size: 16px;
}

/* DIVIDERS */

hr {
    border-color: #334155 !important;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background-color: #17223a;
    border: 1px solid #354363;
    border-radius: 12px;
}

/* TABS */

.stTabs [data-baseweb="tab"] {
    color: #c4b5fd;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #a78bfa !important;
}

/* CAPTIONS */

.stCaption {
    color: #94a3b8;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #94a3b8;
    padding: 20px;
    border-top: 1px solid #334155;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SESSION STATE
# ==================================================

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "last_agent" not in st.session_state:
    st.session_state.last_agent = None


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

with st.sidebar:

    st.markdown("# 🤖 AgentSphere")

    st.caption("AI Agent Management Platform")

    st.divider()

    st.markdown("### NAVIGATION")

    page = st.radio(
        "Select Module",
        [
            "Dashboard",
            "Agent Studio",
            "Task Center",
            "Task History",
            "About"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.success("● Application Online")

    st.success("● Database Connected")

    st.caption(
        f"Local Time: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
    )

    st.divider()

    st.markdown("### PLATFORM")

    st.write("Version: 1.0.0")

    st.write("Environment: Local")

    st.caption("Powered by Python & Streamlit")


# ==================================================
# LOAD APPLICATION DATA
# ==================================================

agents = get_agents()
tasks = get_tasks()
stats = get_statistics()


# ==================================================
# REUSABLE PAGE HEADER
# ==================================================

def page_header(title, subtitle):

    st.markdown(
        f"""
        <div class="hero">
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==================================================
# DASHBOARD
# ==================================================

if page == "Dashboard":

    page_header(
        "🚀 AgentSphere Dashboard",
        "Manage intelligent agents, automate workflows "
        "and monitor task execution from one place."
    )

    # METRICS

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Agents",
            stats["total_agents"],
            help="All registered agents"
        )

    with col2:
        st.metric(
            "Active Agents",
            stats["active_agents"],
            help="Currently active agents"
        )

    with col3:
        st.metric(
            "Total Tasks",
            stats["total_tasks"],
            help="All submitted tasks"
        )

    with col4:
        st.metric(
            "Completed Tasks",
            stats["completed_tasks"],
            help="Successfully processed tasks"
        )

    st.divider()

    # AGENTS

    st.subheader("🤖 Registered AI Agents")

    if agents:

        columns = st.columns(2)

        for index, agent in enumerate(agents):

            with columns[index % 2]:

                with st.container(border=True):

                    st.markdown(
                        f"### 🤖 {agent['name']}"
                    )

                    st.markdown(
                        f"**Role:** {agent['role']}"
                    )

                    st.write(
                        agent["description"] or
                        "No description available."
                    )

                    if agent["status"] == "Active":
                        st.success("Active")
                    else:
                        st.warning("Inactive")

                    st.caption(
                        f"Agent ID: {agent['id']}"
                    )

    else:

        st.info(
            "No agents found. Create your first agent "
            "in Agent Studio."
        )

    st.divider()

    # RECENT TASKS

    st.subheader("📋 Recent Activity")

    if tasks:

        for task in tasks[:5]:

            with st.expander(
                f"Task #{task['id']} | "
                f"{task['agent_name'] or 'Deleted Agent'}"
            ):

                st.write("**Instruction**")

                st.write(task["instruction"])

                st.write("**Execution Result**")

                st.code(
                    task["result"] or "No result available."
                )

                st.caption(
                    f"Date: {task['created_at']}"
                )

    else:

        st.info("No recent activity available.")


# ==================================================
# AGENT STUDIO
# ==================================================

elif page == "Agent Studio":

    page_header(
        "🤖 Agent Studio",
        "Create, configure, manage and monitor your agents."
    )

    tab1, tab2, tab3 = st.tabs([
        "➕ Create Agent",
        "⚙️ Manage Agents",
        "🗑️ Delete Agent"
    ])

    # CREATE AGENT

    with tab1:

        st.subheader("Create a New AI Agent")

        with st.form("create_agent_form"):

            name = st.text_input(
                "Agent Name",
                placeholder="Example: Marketing Agent"
            )

            role = st.selectbox(
                "Select Agent Role",
                [
                    "Research",
                    "Writer",
                    "Analyst",
                    "Developer",
                    "General"
                ]
            )

            description = st.text_area(
                "Agent Description",
                placeholder="Describe the responsibilities of this agent..."
            )

            submit = st.form_submit_button(
                "Create Agent",
                width="stretch"
            )

            if submit:

                if not name.strip():
                    st.error("Enter an agent name.")

                elif not description.strip():
                    st.error("Enter an agent description.")

                elif any(
                    a["name"].strip().lower() == name.strip().lower()
                    for a in agents
                ):
                    st.error("An agent with this name already exists.")

                else:

                    add_agent(
                        name.strip(),
                        role,
                        description.strip()
                    )

                    st.success(
                        f"{name} created successfully!"
                    )

                    st.rerun()

    # MANAGE AGENT

    with tab2:

        st.subheader("Manage Existing Agents")

        if agents:

            agent_options = {
                f"{a['name']} (ID: {a['id']})": a
                for a in agents
            }

            selected_name = st.selectbox(
                "Select an Agent",
                list(agent_options.keys())
            )

            selected_agent = agent_options[selected_name]

            roles = [
                "Research",
                "Writer",
                "Analyst",
                "Developer",
                "General"
            ]

            with st.form("update_agent_form"):

                new_name = st.text_input(
                    "Agent Name",
                    value=selected_agent["name"]
                )

                new_role = st.selectbox(
                    "Agent Role",
                    roles,
                    index=(
                        roles.index(selected_agent["role"])
                        if selected_agent["role"] in roles
                        else 0
                    )
                )

                new_description = st.text_area(
                    "Description",
                    value=selected_agent["description"] or ""
                )

                new_status = st.selectbox(
                    "Status",
                    ["Active", "Inactive"],
                    index=(
                        0 if selected_agent["status"] == "Active"
                        else 1
                    )
                )

                update_button = st.form_submit_button(
                    "Save Changes",
                    width="stretch"
                )

                if update_button:

                    if not new_name.strip():
                        st.error("Agent name cannot be empty.")

                    else:

                        update_agent(
                            selected_agent["id"],
                            new_name.strip(),
                            new_role,
                            new_description.strip(),
                            new_status
                        )

                        st.success("Agent updated successfully!")

                        st.rerun()

        else:

            st.info("No agents available.")


    # DELETE AGENT

    with tab3:

        st.subheader("Delete an Agent")

        if agents:

            delete_options = {
                f"{a['name']} (ID: {a['id']})": a["id"]
                for a in agents
            }

            selected_delete = st.selectbox(
                "Choose Agent",
                list(delete_options.keys()),
                key="delete_agent_selection"
            )

            confirm = st.checkbox(
                "I confirm that I want to delete this agent."
            )

            if st.button(
                "Delete Agent",
                type="primary"
            ):

                if confirm:

                    delete_agent(
                        delete_options[selected_delete]
                    )

                    st.success("Agent deleted successfully!")

                    st.rerun()

                else:

                    st.warning(
                        "Please confirm the deletion."
                    )

        else:

            st.info("No agents available for deletion.")


# ==================================================
# TASK CENTER
# ==================================================

elif page == "Task Center":

    page_header(
        "⚡ Task Center",
        "Assign instructions and execute tasks using your AI agents."
    )

    active_agents = [
        a for a in agents
        if a["status"] == "Active"
    ]

    if active_agents:

        agent_options = {
            f"{a['name']} | {a['role']}": a
            for a in active_agents
        }

        selected = st.selectbox(
            "Choose an Agent",
            list(agent_options.keys())
        )

        selected_agent = agent_options[selected]

        with st.container(border=True):

            st.subheader(
                f"🤖 {selected_agent['name']}"
            )

            st.write(
                f"Role: {selected_agent['role']}"
            )

            st.write(
                selected_agent["description"]
            )

        st.subheader("Task Instructions")

        instruction = st.text_area(
            "Enter your task",
            placeholder="Describe the task you want your agent to perform...",
            height=180
        )

        if st.button(
            "▶ Execute Task",
            type="primary",
            width="stretch"
        ):

            if not instruction.strip():

                st.error("Please enter your task.")

            else:

                try:

                    with st.spinner(
                        "Agent is processing your task..."
                    ):

                        result = run_agent(
                            selected_agent["role"],
                            instruction.strip()
                        )

                        create_task(
                            selected_agent["id"],
                            instruction.strip(),
                            result
                        )

                        st.session_state.last_result = result

                        st.session_state.last_agent = (
                            selected_agent["name"]
                        )

                    st.success("Task executed successfully!")

                except Exception as error:

                    st.error(
                        f"Task execution failed: {error}"
                    )

        if st.session_state.last_result:

            st.divider()

            st.subheader("📄 Execution Result")

            st.caption(
                f"Agent: {st.session_state.last_agent}"
            )

            st.code(
                st.session_state.last_result,
                language="text"
            )

            st.download_button(
                "⬇ Download Result",
                data=st.session_state.last_result,
                file_name="agentsphere_task_result.txt",
                mime="text/plain"
            )

    else:

        st.warning(
            "No active agents found. Activate an agent "
            "in Agent Studio before executing tasks."
        )


# ==================================================
# TASK HISTORY
# ==================================================

elif page == "Task History":

    page_header(
        "📚 Task History",
        "Review, search and track previously executed tasks."
    )

    if tasks:

        search = st.text_input(
            "🔍 Search Tasks",
            placeholder="Search by task instruction or agent name..."
        )

        filtered_tasks = [
            task for task in tasks
            if search.lower() in (
                (task["instruction"] or "") +
                (task["agent_name"] or "")
            ).lower()
        ]

        st.metric(
            "Total Matching Tasks",
            len(filtered_tasks)
        )

        for task in filtered_tasks:

            with st.expander(
                f"#{task['id']} | "
                f"{task['agent_name'] or 'Deleted Agent'} | "
                f"{task['status']}"
            ):

                st.markdown("**Task Instruction**")

                st.write(task["instruction"])

                st.markdown("**Execution Result**")

                st.code(
                    task["result"] or "No result available."
                )

                st.caption(
                    f"Created at: {task['created_at']}"
                )

                if task["result"]:

                    st.download_button(
                        "Download Task Result",
                        data=task["result"],
                        file_name=f"task_{task['id']}.txt",
                        mime="text/plain",
                        key=f"download_task_{task['id']}"
                    )

    else:

        st.info("No task history found.")


# ==================================================
# ABOUT
# ==================================================

elif page == "About":

    page_header(
        "ℹ️ About AgentSphere",
        "An intelligent platform for organizing agent-based workflows."
    )

    st.subheader("About the Project")

    st.write("""
    AgentSphere is a Python-based AI Agent Management
    and Automation Platform.

    It provides a centralized dashboard for managing
    specialized agents, assigning tasks, generating
    structured responses and tracking execution history.
    """)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Core Features")

        st.markdown("""
        - Agent creation and management
        - Specialized agent roles
        - Task execution
        - Execution result tracking
        - Task history
        - SQLite database integration
        - Result downloads
        """)

    with col2:

        st.subheader("Technology Stack")

        st.markdown("""
        - Python
        - Streamlit
        - SQLite
        - Modular Python architecture
        - HTML/CSS styling through Streamlit
        """)

    st.divider()

    st.info(
        "AgentSphere is currently running in local development mode. "
        "Its default agent engine generates structured, rule-based "
        "responses rather than calling an external AI model."
    )


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    <b>🤖 AgentSphere</b><br>
    AI Agent Management & Automation Platform<br>
    Built with Python and Streamlit
</div>
""", unsafe_allow_html=True)
