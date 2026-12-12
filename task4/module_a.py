from shared_names import MODULE_A_NAME, MODULE_B_NAME


def get_a_name() -> str:
    return MODULE_A_NAME


def run() -> None:
    print(f"Running A and calling B: {MODULE_B_NAME}")