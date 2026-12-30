# Holiday shutdowns

A list of organisations that switched off or restricted online services over the 2026 holidays as a security precaution.

- **The list:** [2026.csv](2026.csv)
- **Screenshots:** [screenshots](screenshots) has a picture of the notices, in case they disappear after the holidays. Files are named after the organisation.
- **Searchable table:** [adriankrebs.ch/blog/holiday-shutdowns](https://www.adriankrebs.ch/blog/holiday-shutdowns/)

## Add an organisation

[Open an issue](https://github.com/AdrianKrebs/holiday-shutdowns/issues/new?title=Add:+&body=Link+to+the+notice:+) with a link to the notice. That is enough.

Or [edit 2026.csv](https://github.com/AdrianKrebs/holiday-shutdowns/edit/main/2026.csv) and open a pull request with a new line at the end. Corrections are welcome too.

## What belongs on the list

- Services that were offline or restricted between Christmas and New Year.
- The organisation did it on purpose, as a security precaution. Outages caused by an attack or by normal maintenance don't count. Neither do permanent changes or fixes for a specific problem.
- There is a public notice or a news report to link to.

Please only read public pages. Don't test or scan anyone's services.

## Columns

| Column | What goes in |
| --- | --- |
| `organisation` | Name, in English if there is a common one |
| `country` | Country name in English |
| `category` | Company, Education, Finance, Government, Health, Local government, Nonprofit or Research |
| `affected` | What was switched off, in a few words |
| `status` | `Offline` if the whole website or all online services were switched off, `Partly offline` if only some were, `Restricted` if everything stayed up for some people, for example through a VPN |
| `from`, `until` | Dates like `2026-12-24`. Leave empty if not known |
| `reason` | Short quote from the notice, translated into English if needed |
| `mentions_ai` | `yes` if the reason given mentions AI, otherwise `no` |
| `source` | `notice` for the organisation's own page, `news` for a news report |
| `link` | Link to the notice or report |
| `screenshot` | File name in the `screenshots` folder. Leave empty if there is none |

## Who maintains this

[Adrian Krebs](https://www.adriankrebs.ch), co-founder of [Kadoa](https://www.kadoa.com), where we turn websites into structured data.
