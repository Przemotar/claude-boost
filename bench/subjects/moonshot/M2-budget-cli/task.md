Subject: "ledgerline", a command-line tool that turns bank CSV exports into a monthly budget.
You export CSV files from your bank, run `ledgerline import`, and it categorises transactions with user-written regex
rules (`rules.toml`), then prints a monthly report by category and flags spending over a per-category limit. Python,
local only, about 600 users, one maintainer.
