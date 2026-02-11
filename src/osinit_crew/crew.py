from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

from osinit_crew.tools.dnscheck import DnsCheckTool
from osinit_crew.tools.portcheck import PortCheckTool
from osinit_crew.tools.subfinder import SubfinderTool
from osinit_crew.tools.whatweb import WhatwebTool


@CrewBase
class OsinitCrew():
    """OsinitCrew – Subdomain OSINT analysis crew."""

    agents: List[BaseAgent]
    tasks: List[Task]

    # ── Agents ────────────────────────────────────────────────────────────

    @agent
    def subdomain_enumerator(self) -> Agent:
        return Agent(
            config=self.agents_config['subdomain_enumerator'],
            tools=[SubfinderTool()],
            verbose=True,
        )

    @agent
    def domain_analyzer(self) -> Agent:
        return Agent(
            config=self.agents_config['domain_analyzer'],
            tools=[DnsCheckTool(), PortCheckTool()],
            verbose=True,
        )

    @agent
    def webinfo_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['webinfo_analyst'],
            tools=[WhatwebTool()],
            verbose=True,
        )

    # ── Tasks (executed sequentially in definition order) ─────────────────

    @task
    def enumerate_subdomains(self) -> Task:
        return Task(
            config=self.tasks_config['enumerate_subdomains'],
        )

    @task
    def check_domains(self) -> Task:
        return Task(
            config=self.tasks_config['check_domains'],
        )

    @task
    def triage_report(self) -> Task:
        return Task(
            config=self.tasks_config['triage_report'],
            output_file='report.md',
        )

    @task
    def webinfo_gathering(self) -> Task:
        return Task(
            config=self.tasks_config['webinfo_gathering'],
            output_file='webinfo_report.md',
        )

    # ── Crew ──────────────────────────────────────────────────────────────

    @crew
    def crew(self) -> Crew:
        """Creates the OsinitCrew crew."""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
