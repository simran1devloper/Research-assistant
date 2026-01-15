from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from .tools.custom_tool import web_search
from .tools.custom_tool import rag_search

@CrewBase
class MarketResearchCrew():
    """MarketResearchCrew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    agents_config='config/agents.yaml'
    tasks_config='config/tasks.yaml'

    @agent
    def market_research_agent(self)->Agent:
       return Agent(
           config=self.agents_config['market_research_agent'],
           tools=[web_search, rag_search],
    )
    
    @agent
    def insight_synthesis_agent(self)->Agent:
       return Agent(
           config=self.agents_config['insight_synthesis_agent']
    )

    @agent
    def strategy_update_agent(self)->Agent:
       return Agent(
           config=self.agents_config['strategy_update_agent']
    )

    @agent
    def goal_optimization_agent(self)->Agent:
       return Agent(
           config=self.agents_config['goal_optimization_agent']
    )

    @agent
    def requirement_analyst_agent(self)->Agent:
       return Agent(
           config=self.agents_config['requirement_analyst_agent']
    )

    @agent
    def requirement_analyst_agent(self)->Agent:
       return Agent(
           config=self.agents_config['requirement_analyst_agent']
    )

    @agent
    def task_breakdown_agent(self)->Agent:
       return Agent(
           config=self.agents_config['task_breakdown_agent']
    )

    @agent
    def tech_architect_agent(self)->Agent:
       return Agent(
           config=self.agents_config['tech_architect_agent']
    )
    
    @agent
    def timeline_risk_agent(self)->Agent:
       return Agent(
           config=self.agents_config['timeline_risk_agent']
    )

    @agent
    def executive_review_agent(self)->Agent:
       return Agent(
           config=self.agents_config['executive_review_agent']
    )
    
    #==========task===============

    # ======================
    # TASKS (UNIQUE OUTPUT FILES)
    # ======================

    @task
    def market_research_task(self) -> Task:
        return Task(
            config=self.tasks_config["market_research_task"],
            output_file="outputs/01_market_research.md"
        )

    @task
    def insight_synthesis_task(self) -> Task:
        return Task(
            config=self.tasks_config["insight_synthesis_task"],
            output_file="outputs/02_insight_synthesis.md"
        )

    @task
    def strategy_update_task(self) -> Task:
        return Task(
            config=self.tasks_config["strategy_update_task"],
            output_file="outputs/03_strategy_update.md"
        )

    @task
    def goal_optimization_task(self) -> Task:
        return Task(
            config=self.tasks_config["goal_optimization_task"],
            output_file="outputs/04_goal_optimization.md"
        )

    @task
    def requirements_task(self) -> Task:
        return Task(
            config=self.tasks_config["requirements_task"],
            output_file="outputs/05_requirements.md"
        )

    @task
    def task_breakdown_task(self) -> Task:
        return Task(
            config=self.tasks_config["task_breakdown_task"],
            output_file="outputs/06_task_breakdown.md"
        )

    @task
    def architecture_task(self) -> Task:
        return Task(
            config=self.tasks_config["architecture_task"],
            output_file="outputs/07_architecture.md"
        )

    @task
    def timeline_risk_task(self) -> Task:
        return Task(
            config=self.tasks_config["timeline_risk_task"],
            output_file="outputs/08_timeline_risk.md"
        )

    @task
    def executive_review_task(self) -> Task:
        return Task(
            config=self.tasks_config["executive_review_task"],
            output_file="outputs/09_executive_review.md"
        )
    
    @crew
    def crew(self) -> Crew:
        """Creates the MarketResearchCrew crew"""
        

        return Crew(
            agents=self.agents, 
            tasks=self.tasks, 
            process=Process.sequential,
            verbose=True,
            
        )
    

