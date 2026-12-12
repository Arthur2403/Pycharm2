from shared_names import MODULE_A_NAME, MODULE_B_NAME


def get_b_name() -> str:
    return MODULE_B_NAME


def run() -> None:
    print(f"Running B and calling A: {MODULE_A_NAME}")