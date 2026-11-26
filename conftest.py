
import pytest
import allure

from pathlib import Path
from core.browser import browser_page
from core.reporting import screenshot
from core.logger import log


@pytest.fixture
def page(request):
    with browser_page() as p:
        request.node._browser_page = p
        yield p


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if not report.failed:
        return

    location = "unknown"
    error_type = "UnknownError"

    if call.excinfo:
        error_type = call.excinfo.type.__name__
        entries = list(call.excinfo.traceback)

        root = Path(__file__).resolve().parent

        project_entries = []

        for entry in entries:
            path = Path(str(entry.path)).resolve()

            if (
                path.is_relative_to(root)
                and ".venv" not in path.parts
            ):
                project_entries.append(entry)

        if project_entries:
            entry = project_entries[-1]
        else:
            entry = entries[-1] if entries else None

        if entry is not None:
            location = (
                f"{Path(str(entry.path)).name}:"
                f"{entry.lineno + 1}"
            )

    message = f"{error_type} at {location}"

    report.longrepr = message

    log.error(
        "%s failed: %s",
        item.name,
        message
    )

    allure.attach(
        message,
        "Failure details",
        allure.attachment_type.TEXT
    )

    if hasattr(item, "_browser_page"):
        screenshot(item._browser_page)
    else:
        allure.attach(
            "Browser not initialized",
            "Screenshot unavailable",
            allure.attachment_type.TEXT
        )
