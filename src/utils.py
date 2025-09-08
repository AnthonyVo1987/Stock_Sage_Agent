def format_report(data: dict) -> str:
    """Formats data into a markdown report."""
    report = ""
    for key, value in data.items():
        report += f"**{key.replace('_', ' ').title()}:** {value}\n"
    return report
