# Nuitka showcase

Example code and build measurements for my Real Python tutorial, [Nuitka: Compile Python Into a Standalone Executable](https://realpython.com/nuitka/).

## Files

| File | Purpose |
| :-- | :-- |
| `wordcount.py` | Command-line tool that prints the most common words in a text file |
| `sample.txt` | Input for `wordcount.py` |
| `cpu_benchmark.py` | CPU-bound loop for timing |
| `results.md` | Standalone and onefile measurements |

## Run it

```bash
python wordcount.py sample.txt --top 5
```

Compile it with Nuitka:

```bash
python -m pip install nuitka
python -m nuitka --mode=standalone wordcount.py
python -m nuitka --mode=onefile wordcount.py
```

## Results

| Metric | Standalone | Onefile |
| :-- | --: | --: |
| Build time | 322.5 s (first build) | 38.6 s (cached dependencies) |
| Output size | 21.59 MB | 6.80 MB |
| Startup time, average of 5 runs | 68.1 ms | 898.6 ms |

The build times are not a like-for-like comparison, because the onefile build reused cached work. Onefile starts more slowly because it unpacks itself on every run.

On Windows, the target machine may need the Visual C++ Runtime.
