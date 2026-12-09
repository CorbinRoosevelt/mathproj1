# mathproj

## GitHub configuration

To set up your new GitHub repository, follow these steps:

* Under your repository name, click **Settings**.
* In the **Actions** section of the sidebar, click "General".
* Check the box **Allow GitHub Actions to create and approve pull requests**.
* Click the **Pages** section of the settings sidebar.
* In the **Source** dropdown menu, select "GitHub Actions".

After following the steps above, you can remove this section from the README file.


## Research handoff

The current mathematical research state, literature audit, explicit local Kummer-image calculations, open tasks, and retracted exploratory claims are recorded in [RESEARCH_HANDOFF_2026-12-09.md](RESEARCH_HANDOFF_2026-12-09.md). Start there when continuing the project.

The exploratory full-2-Selmer enumerator is [`local_2selmer_experiment.py`](local_2selmer_experiment.py); its assumptions and sample outputs are documented in the research handoff. It is not an independently verified proof certificate.


**Research status warning:** `local_2selmer_experiment.py` is quarantined pending correction of its Kummer-coordinate conventions. Do not rely on its former Selmer dimensions or the three sample rank-zero claims in older handoff sections. The controlling audit erratum is at the end of [RESEARCH_HANDOFF_2026-12-09.md](RESEARCH_HANDOFF_2026-12-09.md).
