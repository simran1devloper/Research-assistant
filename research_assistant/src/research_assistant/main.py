#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from .crew import MarketResearchCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the AI Strategy Officer crew.
    """
    inputs = {
        "organization": "Cloud Services and data center",
        "domain": "Cloud Computing",
        "goal": "Initialization and setup of cloud services and data center infrastructure ",
        "current_year": str(datetime.now().year)
    }

    try:
        MarketResearchCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise RuntimeError(f"Error while running the crew: {e}")


def train():
    """
    Train the crew (optional, advanced usage).
    """
    if len(sys.argv) < 3:
        raise ValueError("Usage: python main.py train <iterations> <output_file>")

    inputs = {
        "organization": "Cloud Services and data center",
        "domain": "Cloud Computing",
        "goal": "Initialization and setup of cloud services and data center infrastructure ",
        "current_year": str(datetime.now().year)
    }

    try:
        MarketResearchCrew().crew().train(
            n_iterations=int(sys.argv[1]),
            filename=sys.argv[2],
            inputs=inputs
        )
    except Exception as e:
        raise RuntimeError(f"Error while training the crew: {e}")


def replay():
    """
    Replay the crew execution from a specific task ID.
    """
    if len(sys.argv) < 2:
        raise ValueError("Usage: python main.py replay <task_id>")

    try:
        MarketResearchCrew().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        raise RuntimeError(f"Error while replaying the crew: {e}")


def test():
    """
    Test the crew execution.
    """
    if len(sys.argv) < 3:
        raise ValueError("Usage: python main.py test <iterations> <eval_llm>")

    inputs = {
        "organization": "AI Product Company",
        "domain": "Edge AI",
        "goal": "Increase enterprise adoption by 30% in 12 months",
        "current_year": str(datetime.now().year)
    }

    try:
        MarketResearchCrew().crew().test(
            n_iterations=int(sys.argv[1]),
            eval_llm=sys.argv[2],
            inputs=inputs
        )
    except Exception as e:
        raise RuntimeError(f"Error while testing the crew: {e}")


if __name__ == "__main__":
    run()
