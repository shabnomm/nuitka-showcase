## Standalone vs Onefile

| Metric | Standalone | Onefile |
|---|---|---|
| Build time | 322.5s (first build) | 38.6s (cached deps) |
| Output size | 21.59 MB | 6.80 MB |
| Startup time (avg of 5 runs) | 68.1 ms | 898.6 ms |

Note: onefile decompresses payload to temp dir on every run — this explains the startup gap.
Compression ratio (Nuitka reported): 30.69%
Windows Runtime DLL warning appeared for onefile build — target machines may need VC++ Runtime installed.