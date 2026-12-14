# v0.4.0
# { "Depends": "py-genlayer:kzybg95x1gn21dw72m7hyg0maaap04n4nx55j9yt6fkdqxtz6bz0" }

import genlayer as gl
from genlayer.types import *


class AgentWorkReviewer(gl.contract.Contract):
    name: str
    total_reviews: u256
    pass_count: u256
    revise_count: u256
    last_task: str
    last_score: u256
    last_grade: str
    last_feedback: str

    def __init__(self, name: str):
        self.name = name
        self.total_reviews = u256(0)
        self.pass_count = u256(0)
        self.revise_count = u256(0)
        self.last_task = ""
        self.last_score = u256(0)
        self.last_grade = "NONE"
        self.last_feedback = "No agent work has been reviewed yet."

    @gl.public.view
    def get_summary(self) -> str:
        return (
            self.name + " | total=" + str(self.total_reviews)
            + " pass=" + str(self.pass_count)
            + " revise=" + str(self.revise_count)
            + " last_grade=" + self.last_grade
            + " last_score=" + str(self.last_score)
        )

    @gl.public.view
    def get_last_review(self) -> str:
        return self.last_grade + " | " + str(self.last_score) + " | " + self.last_task + " | " + self.last_feedback

    @gl.public.write
    def review_work(self, task: str, output: str, criteria: str) -> str:
        if len(task) < 10 or len(output) < 10 or len(criteria) < 10:
            raise gl.vm.UserError("Task, output and criteria must each be at least 10 characters")

        def leader_fn():
            prompt = f"""
You are a strict reviewer of work produced by an AI agent.
Score the OUTPUT against the CRITERIA for the TASK.
Do not reward claims that are not present in the output.

TASK:
{task}

CRITERIA:
{criteria}

OUTPUT:
{output}

Reply in exactly this format, with no extra lines:
SCORE|GRADE|one short feedback sentence
where SCORE is an integer from 0 to 100 and GRADE is PASS if the
output meets the criteria, otherwise REVISE.
"""
            return gl.nondet.exec_prompt(prompt).strip()

        result = gl.eq_principle.prompt_comparative(
            leader_fn,
            "The GRADE must be identical and the SCORE values must be within 15 points. Feedback may be worded differently but must identify the same main strength or gap.",
        )
        parts = result.split("|", 2)
        score = 0
        grade = "REVISE"
        feedback = "Validator output could not be classified."
        if len(parts) == 3:
            try:
                score = int(parts[0].strip())
            except ValueError:
                score = 0
            grade = parts[1].strip().upper()
            feedback = parts[2].strip()
        if score < 0:
            score = 0
        if score > 100:
            score = 100
        if grade not in ("PASS", "REVISE"):
            grade = "REVISE"

        self.total_reviews += u256(1)
        if grade == "PASS":
            self.pass_count += u256(1)
        else:
            self.revise_count += u256(1)
        self.last_task = task
        self.last_score = u256(score)
        self.last_grade = grade
        self.last_feedback = feedback
        return str(score) + "|" + grade + "|" + feedback
