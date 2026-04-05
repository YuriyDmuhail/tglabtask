from dotenv import load_dotenv



load_dotenv()

pytest_plugins = [
    "fixtures.core",
    "fixtures.drivers",
]

def pytest_addoption(parser):
    parser.addoption(
        "--env",
        choices=["dev1", "dev2", "preprod", "prod"],
        default="prod",
        help="Environment to run tests against: dev, staging, prod",
    )
    parser.addoption(
        "--ui",
        action="store_true",
        default=False,
        help="Run tests with visible browser UI (disable headless).",
    )