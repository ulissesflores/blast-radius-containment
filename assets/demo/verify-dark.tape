# Records the replication check. Run from the repository root: vhs assets/demo/verify-dark.tape
Output assets/demo/verify-dark.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 440
Set Padding 20
Set Theme "GitHub Dark"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "set +m" Enter
Type "clear" Enter
Show
Type "python3 -m pytest -q" Sleep 500ms Enter
Sleep 4s
Type "shasum -a 256 blast_radius.py run_all.py" Sleep 500ms Enter
Sleep 2s
Type "grep -E 'chain_hash|blast_radius.py|run_all.py' output/hash-chain.md | cut -c1-96" Sleep 500ms Enter
Sleep 4s
