class ReportAccessor:
    def __init__(self, config):
        self._report = config

    def __getattr__(self, item):
        return self._report.get(item)
