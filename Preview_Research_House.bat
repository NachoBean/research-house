@echo off
title Research House Preview
echo Research House will open at http://127.0.0.1:4173
echo Keep this window open while you browse. Press Ctrl+C here to stop.
start "" http://127.0.0.1:4173/index.html
py -m http.server 4173 --bind 127.0.0.1 --directory "%~dp0public-site\dist"
