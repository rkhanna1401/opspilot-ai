from enum import Enum


class GithubAction(str, Enum):
    GET_PR = "get_pr"
    GET_WORKFLOW = "get_workflow"
    GET_COMMITS = "get_commits"
    GET_RELEASE = "get_release"
