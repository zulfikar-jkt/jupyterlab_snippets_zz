# jupyterlab-snippets-zz

[![PyPI version](https://img.shields.io/pypi/v/jupyterlab-snippets-zz.svg)](https://pypi.org/project/jupyterlab-snippets-zz/)
[![Python](https://img.shields.io/pypi/pyversions/jupyterlab-snippets-zz.svg)](https://pypi.org/project/jupyterlab-snippets-zz/)

A lightweight, clean, and server-synced Code Snippets manager extension for **JupyterLab 4.x**. Store, organize, share, and insert reusable SQL, Hive, PySpark, or Python code blocks directly inside your notebook cells.

**PyPI Package:** https://pypi.org/project/jupyterlab-snippets-zz/

## Key Features

- **Right-Click Save Selection:** Highlight any code or query in a notebook cell, right-click, and select **Save Selection as Snippet**.
- **Inline Autocomplete (`@snip`):** Type `@snip` inside any notebook cell to trigger an interactive dropdown of your snippets—navigate with arrow keys and press **Enter** or **Tab** to insert at the cursor.
- **Clean Tree View & Drag-and-Drop:** Organize snippets into collapsible folders using tags. Drag and drop snippets to reorder them or move them into and out of folders.
- **Dynamic Placeholders with Live Memory:** Use `{{param}}` syntax inside your snippet code. When inserted, a prompt asks for the value and remembers your last input for the session.
- **One-Line Share & Import (`Sh` / `In`):** Export a single snippet or an entire folder into a compact one-line share code (`ZZSNIP::...`) to send to teammates, and import them with one click.
- **Server-Side Persistence (`code_snippets.json`):** Snippets are saved directly to `code_snippets.json` in your JupyterLab server workspace—independent of browser cache and accessible across different machines.
- **Quick Actions & Safety:** Click a snippet name to insert at the cursor, hover to reveal quick actions (**Copy**, **Share**, **Edit**, **Delete** with confirmation), pin favorites (`★`), filter by folder, and sort alphabetically or by creation time.

## Installation

Install directly from PyPI using `pip`:

```bash
pip install jupyterlab-snippets-zz
```

To upgrade to the latest version:

```bash
pip install --upgrade jupyterlab-snippets-zz
```

*(Restart your JupyterLab server and refresh your browser after installing or upgrading).*

## Usage

1. Open the **Snippets** tab on the left sidebar of JupyterLab.
2. Click **`+`** in the panel header to add a new snippet (or highlight text in a cell -> Right-click -> **Save Selection as Snippet**).
3. Click any snippet name in the tree to insert it at your active cursor position, or type `@snip` directly in a cell.
4. Use `{{variable_name}}` inside your snippet body if you want to be prompted for custom values upon insertion.

---
*Created by zulfik@2026*
