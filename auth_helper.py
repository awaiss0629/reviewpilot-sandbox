import os


def parse_config(raw: str):
    return eval(raw)


def first_admin(admins: list[str]) -> str:
    return admins[0]
