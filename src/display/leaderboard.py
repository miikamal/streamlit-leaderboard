from typing import Dict

import streamlit as st
import pandas as pd

from src.config import SHOW_TOP_K_ONLY, ADMIN_USERNAME
from src.evaluation.evaluator import Evaluator
from src.submissions.submissions_manager import SubmissionManager, SingleParticipantSubmissions


class Leaderboard:
    def __init__(self, submissions_manager: SubmissionManager,
                 evaluator: Evaluator):
        self.submissions_manager = submissions_manager
        self.evaluator = evaluator

    @st.cache_data(show_spinner=False)
    def _get_sorted_leaderboard(_self, _participants_dict: Dict[str, SingleParticipantSubmissions],
                                username: str, submissions_hash: int) -> pd.DataFrame:
        for participant in _participants_dict.values():
            participant.update_results(_self.evaluator)
        metric_names = [metric.name() for metric in _self.evaluator.metrics()]
        leaderboard = pd.DataFrame([[pname, SingleParticipantSubmissions.get_datetime_from_path(best_result[0]),
                                     *[metric.value for metric in best_result[1]]] for pname, best_result in
                                    [(pname, p.get_best_result()) for pname, p in _participants_dict.items()]
                                    if best_result is not None],
                                   columns=['Competitor', 'Submission Time', *metric_names])
        leaderboard = leaderboard.sort_values(by=metric_names + ['Submission Time'],
                                              ascending=[False] * len(metric_names) + [True], ignore_index=True)
        leaderboard.index += 1
        if username != ADMIN_USERNAME:
            leaderboard = leaderboard.iloc[:SHOW_TOP_K_ONLY]
        return leaderboard

    def display_leaderboard(self, username: str, leaderboard_placeholder = None):
        # Calculate hash of all submissions to invalidate cache when submissions change
        submissions_hash = sum(p.submissions_hash() for p in self.submissions_manager.participants.values())
        leaderboard = self._get_sorted_leaderboard(self.submissions_manager.participants, username, submissions_hash)
        if leaderboard_placeholder is not None:
            leaderboard_placeholder.table(leaderboard)
        else:
            st.table(leaderboard)
