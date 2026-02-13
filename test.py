import typer
from pathlib import Path

app = typer.Typer()


@app.command()
def find(path_in: list[str] = typer.Argument(".", help="The directory to search in"),
    name: str = typer.Option("*", "--name", "-n", help="Pattern to match (e.g., '*.txt')"),
    ftype: str = typer.Option(None, "--type", "-t", help="Filter by 'f' (file) or 'd' (directory)")
):
    #clena_path = path_in.replace('"', '').strip()
    clena_path = " ".join(path_in)
    search_root = Path(clena_path).resolve()
    if not search_root.exists():
        print(f"find: '{path}': No such file or directory")
        raise typer.Exit(1)
   
    
    for item in search_root.rglob(name):
        
        # Apply the --type filter if the user provided one
        if ftype == "f" and not item.is_file():
            continue
        if ftype == "d" and not item.is_dir():
            continue
        print(item)
    
    

    



if __name__ == "__main__":
    app()