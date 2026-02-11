#!/usr/bin/env python
import sys
import warnings

from osinit_crew.crew import OsinitCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    if len(sys.argv) >= 2:
        domain = sys.argv[1]
    else:
        domain = input("Enter target domain (e.g. example.com): ").strip()
        if not domain:
            print("Error: no domain provided.")
            sys.exit(1)

    inputs = {"domain": domain}

    try:
        OsinitCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {"domain": "example.com"}
    try:
        OsinitCrew().crew().train(
            n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs
        )
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")


def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        OsinitCrew().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")


def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {"domain": "example.com"}
    try:
        OsinitCrew().crew().test(
            n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs
        )
    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")
