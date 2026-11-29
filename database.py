
from pathlib import Path
import sqlite3
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "agentsphere.db"


def get_connection():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS agents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                role TEXT NOT NULL,
                description TEXT,
                status TEXT DEFAULT 'Active',
                created_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                agent_id INTEGER,
                instruction TEXT NOT NULL,
                result TEXT,
                status TEXT DEFAULT 'Pending',
                created_at TEXT NOT NULL,
                FOREIGN KEY(agent_id)
                    REFERENCES agents(id)
                    ON DELETE SET NULL
            )
        """)

        count = conn.execute(
            "SELECT COUNT(*) FROM agents"
        ).fetchone()[0]

        if count == 0:
            default_agents = [
                (
                    "Research Agent",
                    "Research",
                    "Organizes research tasks and investigation plans.",
                    "Active",
                    datetime.now().isoformat(timespec="seconds")
                ),
                (
                    "Writing Agent",
                    "Writer",
                    "Creates structured drafts and written content.",
                    "Active",
                    datetime.now().isoformat(timespec="seconds")
                ),
                (
                    "Data Analyst Agent",
                    "Analyst",
                    "Plans data analysis and reporting workflows.",
                    "Active",
                    datetime.now().isoformat(timespec="seconds")
                ),
                (
                    "Developer Agent",
                    "Developer",
                    "Creates software development plans and solutions.",
                    "Active",
                    datetime.now().isoformat(timespec="seconds")
                )
            ]

            conn.executemany("""
                INSERT INTO agents
                (name, role, description, status, created_at)
                VALUES (?, ?, ?, ?, ?)
            """, default_agents)


def get_agents():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT * FROM agents
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def add_agent(name, role, description):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO agents
            (name, role, description, status, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            name,
            role,
            description,
            "Active",
            datetime.now().isoformat(timespec="seconds")
        ))


def update_agent(agent_id, name, role, description, status):
    with get_connection() as conn:
        conn.execute("""
            UPDATE agents
            SET name = ?,
                role = ?,
                description = ?,
                status = ?
            WHERE id = ?
        """, (name, role, description, status, agent_id))


def delete_agent(agent_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM agents WHERE id = ?",
            (agent_id,)
        )


def create_task(agent_id, instruction, result):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO tasks
            (agent_id, instruction, result, status, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            agent_id,
            instruction,
            result,
            "Completed",
            datetime.now().isoformat(timespec="seconds")
        ))


def get_tasks():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT
                tasks.id,
                tasks.instruction,
                tasks.result,
                tasks.status,
                tasks.created_at,
                agents.name AS agent_name,
                agents.role AS agent_role
            FROM tasks
            LEFT JOIN agents
                ON tasks.agent_id = agents.id
            ORDER BY tasks.id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def get_statistics():
    with get_connection() as conn:

        total_agents = conn.execute(
            "SELECT COUNT(*) FROM agents"
        ).fetchone()[0]

        active_agents = conn.execute("""
            SELECT COUNT(*) FROM agents
            WHERE status = 'Active'
        """).fetchone()[0]

        total_tasks = conn.execute(
            "SELECT COUNT(*) FROM tasks"
        ).fetchone()[0]

        completed_tasks = conn.execute("""
            SELECT COUNT(*) FROM tasks
            WHERE status = 'Completed'
        """).fetchone()[0]

        return {
            "total_agents": total_agents,
            "active_agents": active_agents,
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks
        }
