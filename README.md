# 42 Python Modules

My solutions to the **Python Piscine** in the 42 Common Core. The first exercises use a garden to introduce functions, classes, and exceptions. Later modules explore data streams, creature battles, space missions, and spell decorators.

## Quick start

Use **Python 3.10 or newer**. The first two examples use only the standard library.

```bash
git clone https://github.com/c0r3br34k3r/42-Python-Modules.git
cd 42-Python-Modules
python3 -c "from Module_00.ex0.ft_hello_garden import ft_hello_garden; ft_hello_garden()"
```

You should see `Hello, Garden Community!` The first exercise defines a function, so the command imports and calls it.

For a command-line example, pass three player scores to [Score Analytics](Module_03/ex1/ft_score_analytics.py).

```bash
python3 Module_03/ex1/ft_score_analytics.py 10 25 40
```

```text
=== Player Score Analytics ===
Scores processed: [10, 25, 40]
Total players: 3
Total score: 75
Average score: 25.0
High score: 40
Low score: 10
Score range: 30
```

Try replacing `25` with `oops`. The script reports the invalid score and calculates the statistics using the other two.

## Module guide

| Module | Focus | Example |
| --- | --- | --- |
| [00](Module_00/) | Functions, input, loops, and recursion | Compare [iterative and recursive harvest counters](Module_00/ex5/) |
| [01](Module_01/) | Classes, encapsulation, and inheritance | Model [flowers, trees, and vegetables](Module_01/ex5/ft_plant_types.py) |
| [02](Module_02/) | Custom exceptions and cleanup with `finally` | Handle [plant and watering errors](Module_02/ex5/ft_garden_management.py) |
| [03](Module_03/) | Collections, command-line arguments, and generators | [Generate game events](Module_03/ex5/ft_data_stream.py) one at a time |
| [04](Module_04/) | File I/O, standard streams, and context managers | [Read and write archive files](Module_04/ex3/ft_vault_security.py) |
| [05](Module_05/) | Abstract classes, polymorphism, and protocols | Build a [processing pipeline](Module_05/ex2/nexus_pipeline.py) for JSON, CSV, and streams |
| [06](Module_06/) | Packages, relative imports, and circular dependencies | Import spells from the [alchemy package](Module_06/alchemy/) |
| [07](Module_07/) | Factory and Strategy patterns | Pair creatures with [battle strategies](Module_07/tournament.py) |
| [08](Module_08/) | Virtual environments, dependencies, and configuration | [Analyze and plot](Module_08/ex1/loading.py) 1,000 simulated readings |
| [09](Module_09/) | Pydantic models and cross-field validation | Check [mission and crew safety rules](Module_09/ex2/space_crew.py) |
| [10](Module_10/) | Higher-order functions, closures, and decorators | Add [timing and retries](Module_10/ex4/decorator_mastery.py) to spells |

## Running more exercises

Most modules group exercises in `ex0`, `ex1`, and so on. Modules 06 and 07 keep their demo scripts at the top of the module folder. Run these from the repository root.

```bash
python3 Module_06/ft_sacred_scroll.py
python3 Module_07/tournament.py
```

The tournament includes an intentional error case to show what happens when a creature cannot use a strategy.

**Module 04** uses paths relative to the current working directory. To run the [vault exercise](Module_04/ex3/ft_vault_security.py), place a text file named `classified_data.txt` in `Module_04/ex3/` and run `python3 ft_vault_security.py` from that folder. The script creates or overwrites `security_protocols.txt` there.

## Dependencies for Modules 08 and 09

From the repository root, create a virtual environment and install the packages for the exercises you want to run. The commands below use a macOS or Linux shell.

```bash
python3 -m venv .venv
source .venv/bin/activate

# Module 08, ex1 — NumPy, pandas, and Matplotlib
python -m pip install -r Module_08/ex1/requirements.txt
python Module_08/ex1/loading.py

# Module 08, ex2 — local configuration
python -m pip install python-dotenv
(cd Module_08/ex2 && cp -n .env.example .env && python oracle.py)

# Module 09 — Pydantic v2
python -m pip install "pydantic>=2,<3"
python Module_09/ex2/space_crew.py
```

The analysis saves `matrix_analysis.png` in the directory where you run it. The configuration example keeps any existing `.env` file. Keep local credentials out of version control.
